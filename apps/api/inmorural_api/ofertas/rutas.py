"""E02_01 a E02_06, E02_08, E02_09 y ET_01."""

import json
from typing import Annotated, Any
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Query, Response
from sqlalchemy import Connection, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.errores import Conflicto
from inmorural_api.fotos import asociar
from inmorural_api.ofertas import consultas
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import (
    VERSION_MAXIMA,
    AltaBien,
    Bien,
    CrearOferta,
    Disponibilidad,
    Edicion,
    Monto,
    Oferta,
    PaginaBien,
    PaginaOferta,
    Resultado,
    Revision,
    Slug,
    Tipo,
    Visibilidad,
)
from inmorural_api.ubicacion.consultas import copiar_de_la_anterior


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E02"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]
# El carácter cero no entra en la base: se rechaza antes de consultar.
SIN_CERO = r"^[^\x00]*$"
Cursor = Annotated[str | None, Query(min_length=1, max_length=150, pattern=SIN_CERO)]
Limite = Annotated[int, Query(ge=1, le=100)]


def _pagina[T](filas: list[T], limite: int, clave: str) -> tuple[list[T], str | None]:
    """Se pidió una fila de más: si llegó, hay otra página."""
    if len(filas) <= limite:
        return filas, None
    return filas[:limite], getattr(filas[limite - 1], clave)


@router.get("/inmuebles", operation_id="E02_01", response_model_exclude_none=True)
def consultar_inmuebles(
    acceso: Annotated[Acceso, Depends(exigir("E02_01"))],
    lectura: Lectura,
    cursor: Cursor = None,
    limite: Limite = 25,
    tipo: Tipo | None = None,
    codigo: Annotated[str | None, Query(min_length=1, max_length=80, pattern=SIN_CERO)] = None,
) -> PaginaBien:
    filtros = ["agencia_id = :agencia"]
    valores: dict[str, Any] = {"agencia": acceso.agencia, "cuantas": limite + 1}
    for columna, valor in (("tipo", tipo), ("codigo", codigo)):
        if valor is not None:
            filtros.append(f"{columna} = :{columna}")
            valores[columna] = valor
    if cursor is not None:
        filtros.append("codigo > :cursor")
        valores["cursor"] = cursor
    consulta = text(
        f"SELECT {consultas.COLUMNAS_DE_BIEN} FROM inmueble"  # noqa: S608
        f" WHERE {' AND '.join(filtros)} ORDER BY codigo LIMIT :cuantas"
    )
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        filas = [consultas.bien(f) for f in conexion.execute(consulta, valores).mappings()]
    items, siguiente = _pagina(filas, limite, "codigo")
    return PaginaBien(items=items, siguiente=siguiente)


def _insertar_inmueble(conexion: Connection, agencia: UUID, alta: AltaBien) -> Hecho:
    if alta.conjunto_id is not None:
        conjunto = consultas.leer_bien(conexion, agencia, alta.conjunto_id)
        if alta.tipo != "lote" or conjunto.tipo != "loteo":
            raise HTTPException(422)
    identificador: UUID | None = conexion.scalar(
        text(
            "INSERT INTO inmueble (agencia_id, id, tipo, codigo, conjunto_id, numero_lote, fuente)"
            " VALUES (:agencia, :id, :tipo, :codigo, :conjunto_id, :numero_lote, :fuente)"
            " ON CONFLICT DO NOTHING RETURNING id"
        ),
        {"agencia": agencia, "id": uuid4(), **alta.model_dump()},
    )
    if identificador is None:
        raise Conflicto()
    return Hecho(identificador)


@router.post("/inmuebles", operation_id="E02_02", status_code=201, response_model_exclude_none=True)
def cargar_inmueble(
    alta: AltaBien,
    acceso: Annotated[Acceso, Depends(exigir("E02_02"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
) -> Bien:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E02_02", 201, "inmueble_cargado", "inmueble"),
        firma("E02_02", alta),
        lambda conexion: _insertar_inmueble(conexion, acceso.agencia, alta),
        lambda conexion, hecho: consultas.leer_bien(conexion, acceso.agencia, hecho.recurso_id),
    )


@router.get("/inmuebles/{inmuebleId}", operation_id="E02_03", response_model_exclude_none=True)
def leer_inmueble(
    inmuebleId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E02_03"))],
    lectura: Lectura,
) -> Bien:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_bien(conexion, acceso.agencia, inmuebleId)


def _abrir_oferta(conexion: Connection, agencia: UUID, pedido: CrearOferta) -> Hecho:
    # Un loteo agrupa lotes: no se ofrece.
    if consultas.leer_bien(conexion, agencia, pedido.inmueble_id).tipo == "loteo":
        raise HTTPException(422)
    identificador: UUID | None = conexion.scalar(
        text(
            "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
            " disponibilidad) VALUES (:agencia, :id, :inmueble_id, :referencia, :operacion,"
            " 'borrador', 'disponible') ON CONFLICT DO NOTHING RETURNING id"
        ),
        {"agencia": agencia, "id": uuid4(), **pedido.model_dump()},
    )
    if identificador is None:
        raise Conflicto()
    return Hecho(identificador, 1)


@router.post("/ofertas", operation_id="E02_04", status_code=201, response_model_exclude_none=True)
def abrir_oferta(
    pedido: CrearOferta,
    acceso: Annotated[Acceso, Depends(exigir("E02_04"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
) -> Oferta:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E02_04", 201, "oferta_abierta", "oferta"),
        firma("E02_04", pedido),
        lambda conexion: _abrir_oferta(conexion, acceso.agencia, pedido),
        lambda conexion, hecho: consultas.leer_oferta(conexion, acceso.agencia, hecho.recurso_id),
    )


@router.get("/ofertas", operation_id="E02_05", response_model_exclude_none=True)
def buscar_ofertas(
    acceso: Annotated[Acceso, Depends(exigir("E02_05"))],
    lectura: Lectura,
    cursor: Cursor = None,
    limite: Limite = 25,
    referencia: Slug | None = None,
    inmueble_id: UUID | None = None,
    visibilidad: Visibilidad | None = None,
    disponibilidad: Disponibilidad | None = None,
) -> PaginaOferta:
    consulta = consultas.OFERTAS
    valores: dict[str, Any] = {"agencia": acceso.agencia, "cuantas": limite + 1}
    for columna, valor in (
        ("referencia", referencia),
        ("inmueble_id", inmueble_id),
        ("visibilidad", visibilidad),
        ("disponibilidad", disponibilidad),
    ):
        if valor is not None:
            consulta += f" AND o.{columna} = :{columna}"
            valores[columna] = valor
    if cursor is not None:
        consulta += " AND o.referencia > :cursor"
        valores["cursor"] = cursor
    consulta += " ORDER BY o.referencia LIMIT :cuantas"
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        filas = [consultas.oferta(f) for f in conexion.execute(text(consulta), valores).mappings()]
    items, siguiente = _pagina(filas, limite, "referencia")
    return PaginaOferta(items=items, siguiente=siguiente)


@router.get("/ofertas/{ofertaId}", operation_id="E02_06", response_model_exclude_none=True)
def leer_oferta(
    ofertaId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E02_06"))],
    lectura: Lectura,
) -> Oferta:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_oferta(conexion, acceso.agencia, ofertaId)


CONTENIDO = (
    "autor_id, titulo, zona, descripcion, precio_tipo, importe, moneda, base, ofrecida_m2,"
    " terreno_m2, cubierta_m2, financiacion, destacados, pendientes, uso_actual, acceso, agua,"
    " mejoras"
)
VALORES = (
    ":autor_id, :titulo, :zona, :descripcion, :precio_tipo, :importe, :moneda, :base,"
    " :ofrecida_m2, :terreno_m2, :cubierta_m2, :financiacion, CAST(:destacados AS jsonb),"
    " CAST(:pendientes AS jsonb), :uso_actual, :acceso, :agua, :mejoras"
)


def _columnas(edicion: Edicion, autor: UUID) -> dict[str, Any]:
    datos = edicion.model_dump(exclude={"precio", "fotos", "destacados", "pendientes"})
    precio = edicion.precio
    monto = precio if isinstance(precio, Monto) else None
    return {
        **datos,
        "autor_id": autor,
        "precio_tipo": precio.modo,
        "importe": monto.importe if monto else None,
        "moneda": monto.moneda if monto else None,
        "base": monto.base if monto else None,
        "destacados": None if edicion.destacados is None else json.dumps(edicion.destacados),
        "pendientes": json.dumps(edicion.pendientes),
    }


def _guardar(
    conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int, edicion: Edicion
) -> Hecho:
    de_oferta = {"agencia": acceso.agencia, "oferta": oferta}
    # La fila queda tomada: otra edición de la misma oferta espera y después ve la versión nueva.
    actual = conexion.execute(
        text(
            "SELECT version, visibilidad, disponibilidad FROM oferta"
            " WHERE agencia_id = :agencia AND id = :oferta FOR UPDATE"
        ),
        de_oferta,
    ).one_or_none()
    if actual is None:
        raise HTTPException(404)
    if actual.version != esperada:
        raise Conflicto(actual.version)
    if actual.visibilidad == "retirada" or actual.disponibilidad in ("vendida", "alquilada"):
        raise HTTPException(422)
    abierta = conexion.execute(
        text(
            "SELECT id, estado FROM revision WHERE agencia_id = :agencia AND oferta_id = :oferta"
            " AND estado IN ('borrador', 'en_revision')"
        ),
        de_oferta,
    ).one_or_none()
    # Una revisión enviada queda congelada hasta que se resuelva.
    if abierta is not None and abierta.estado == "en_revision":
        raise Conflicto(actual.version)
    if edicion.fotos:
        asociar.validar(conexion, acceso.agencia, oferta, edicion.fotos)
    valores = {**de_oferta, **_columnas(edicion, acceso.membresia)}
    if abierta is None:
        identificador = uuid4()
        conexion.execute(
            text(
                f"INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, {CONTENIDO})"  # noqa: S608
                f" SELECT :agencia, :id, :oferta, coalesce(max(numero), 0) + 1, 'borrador',"
                f" {VALORES} FROM revision WHERE agencia_id = :agencia AND oferta_id = :oferta"
            ),
            {**valores, "id": identificador},
        )
        copiar_de_la_anterior(conexion, acceso.agencia, identificador)
        # Sin la lista, la revisión nueva sigue con las fotos de la anterior.
        if edicion.fotos is None:
            asociar.copiar_de_la_anterior(conexion, acceso.agencia, identificador)
    else:
        identificador = abierta.id
        conexion.execute(
            text(
                f"UPDATE revision SET ({CONTENIDO}) = ({VALORES})"  # noqa: S608
                " WHERE agencia_id = :agencia AND id = :id"
            ),
            {**valores, "id": identificador},
        )
    # Con la lista, la revisión queda con esas fotos y en ese orden. Sin ella, no cambian.
    if edicion.fotos is not None:
        asociar.reemplazar(conexion, acceso.agencia, identificador, edicion.fotos)
    conexion.execute(
        text(
            "UPDATE oferta SET version = version + 1 WHERE agencia_id = :agencia AND id = :oferta"
        ),
        de_oferta,
    )
    return Hecho(identificador, esperada + 1)


@router.put("/ofertas/{ofertaId}/borrador", operation_id="E02_08", response_model_exclude_none=True)
def guardar_borrador(
    ofertaId: UUID,
    edicion: Edicion,
    acceso: Annotated[Acceso, Depends(exigir("E02_08"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Revision:
    def responder(conexion: Connection, hecho: Hecho) -> Revision:
        revision = consultas.leer_revision(conexion, acceso.agencia, ofertaId, hecho.recurso_id)
        # Si la oferta siguió cambiando, no se presenta otro contenido como el que se guardó.
        if revision.version_oferta != hecho.version:
            raise Conflicto(revision.version_oferta)
        return revision

    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E02_08", 200, "borrador_guardado", "revision"),
        firma("E02_08", edicion, ofertaId, version),
        lambda conexion: _guardar(conexion, acceso, ofertaId, version, edicion),
        responder,
    )


@router.get(
    "/ofertas/{ofertaId}/revisiones/{revisionId}",
    operation_id="E02_09",
    response_model_exclude_none=True,
)
def consultar_revision(
    ofertaId: UUID,
    revisionId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E02_09"))],
    lectura: Lectura,
) -> Revision:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_revision(conexion, acceso.agencia, ofertaId, revisionId)


@router.get("/comandos/{clave}", operation_id="ET_01", response_model_exclude_none=True)
def conciliar(
    clave: UUID,
    acceso: Annotated[Acceso, Depends(exigir("ET_01"))],
    lectura: Lectura,
) -> Resultado:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        fila = (
            conexion.execute(
                text(
                    "SELECT estado, operacion, recurso_id, codigo, version_resultado FROM comando"
                    " WHERE agencia_id = :agencia AND persona_id = :persona AND clave = :clave"
                ),
                {"agencia": acceso.agencia, "persona": acceso.persona, "clave": clave},
            )
            .mappings()
            .one_or_none()
        )
    if fila is None:
        raise HTTPException(404)
    return Resultado.model_validate(dict(fila))
