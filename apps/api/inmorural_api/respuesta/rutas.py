"""E04_04, E04_05 y E04_06: preparar una respuesta, recuperarla y copiarla o cancelarla.

Solo quien la preparó la ve y la usa. La vigencia se calcula al leer, sin escribir: vence a los
30 minutos o cuando cambia lo publicado (versión comercial, revisión pública, visibilidad,
disponibilidad, agencia o permiso de la ubicación exacta). Así las operaciones que suben
`version_comercial` la invalidan sin tocar este módulo (decisiones 1, 2 y 4 de C-09).
Nunca se registra el texto ni el enlace.
"""

from typing import Annotated, Any, cast
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA
from inmorural_api.respuesta import texto
from inmorural_api.respuesta.modelos import (
    EstadoDePreparacion,
    Habilitacion,
    Preparacion,
    Preparar,
    Salida,
)
from inmorural_api.revision import faltantes
from inmorural_api.revision.rutas import _datos, sitio
from inmorural_api.ubicacion.consultas import sin_permiso


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E04"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]

VIGENCIA = "30 minutes"

# Lo publicado de la oferta, para decidir si se puede preparar y armar el texto.
OFERTA = text(
    "SELECT o.referencia, o.operacion, o.visibilidad, o.disponibilidad, o.version_comercial,"  # noqa: S608
    " o.revision_publica_id, i.tipo, a.slug AS agencia_slug, r.titulo, r.zona, r.precio_tipo,"
    " r.importe, r.moneda, r.base, r.ofrecida_m2, r.cubierta_m2, r.pendientes,"
    f" {sin_permiso('r.agencia_id', 'r.id')} AS sin_permiso_exacto"
    " FROM oferta o JOIN inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id"
    " JOIN agencia a ON a.id = o.agencia_id"
    " LEFT JOIN revision r ON r.agencia_id = o.agencia_id AND r.oferta_id = o.id"
    " AND r.id = o.revision_publica_id"
    " WHERE o.agencia_id = :agencia AND o.id = :oferta FOR SHARE OF o"
)

# La preparación propia y lo que hace falta para revalidarla. `vigente` compara con lo que la
# oferta tiene publicado ahora; el texto sale de la revisión guardada en la preparación.
PREPARACION = f"""
SELECT p.id, p.version, p.estado, p.vence_en, p.version_oferta, o.referencia, o.operacion,
  i.tipo, a.slug AS agencia_slug, r.titulo, r.zona, r.precio_tipo, r.importe, r.moneda, r.base,
  r.ofrecida_m2, r.cubierta_m2, r.pendientes,
  p.vence_en > now() AND o.visibilidad = 'publicada' AND o.disponibilidad = 'disponible'
    AND o.version_comercial = p.version_oferta AND o.revision_publica_id = p.revision_id
    AND a.estado = 'activa' AND NOT {sin_permiso("p.agencia_id", "p.revision_id")} AS vigente
FROM preparacion p
JOIN oferta o ON o.agencia_id = p.agencia_id AND o.id = p.oferta_id
JOIN inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
JOIN agencia a ON a.id = p.agencia_id
JOIN revision r ON r.agencia_id = p.agencia_id AND r.id = p.revision_id
WHERE p.agencia_id = :agencia AND p.id = :id AND p.actor_id = :actor
"""  # noqa: S608


def _url(fila: Row[Any]) -> str:
    return f"{sitio()}/{fila.agencia_slug}/{fila.referencia}"


def _texto(fila: Row[Any]) -> str:
    publicado = texto.Publicado(
        titulo=fila.titulo,
        referencia=fila.referencia,
        zona=fila.zona,
        operacion=fila.operacion,
        tipo=fila.tipo,
        precio_tipo=fila.precio_tipo,
        importe=fila.importe,
        moneda=fila.moneda,
        base=fila.base,
        ofrecida_m2=fila.ofrecida_m2,
        cubierta_m2=fila.cubierta_m2,
    )
    return texto.armar(publicado, _url(fila))


def _leer(conexion: Connection, acceso: Acceso, preparacion: UUID, bloquear: bool) -> Row[Any]:
    """La preparación de quien pide. De otra persona o de otra agencia: 404."""
    consulta = PREPARACION + (" FOR UPDATE OF p" if bloquear else "")
    fila = conexion.execute(
        text(consulta),
        {"agencia": acceso.agencia, "id": preparacion, "actor": acceso.membresia},
    ).one_or_none()
    if fila is None:
        raise HTTPException(404)
    return fila


def _estado(fila: Row[Any]) -> EstadoDePreparacion:
    """Una preparada o habilitada que perdió vigencia se lee caducada, sin escribirla."""
    if fila.estado in ("preparada", "habilitada") and not fila.vigente:
        return "caducada"
    return cast(EstadoDePreparacion, fila.estado)


def _proyectar(fila: Row[Any]) -> Preparacion:
    estado = _estado(fila)
    con_contenido = estado in ("preparada", "habilitada")
    return Preparacion(
        id=fila.id,
        version=fila.version,
        estado=estado,
        vence_en=fila.vence_en,
        version_oferta=fila.version_oferta,
        texto=_texto(fila) if con_contenido else None,
        url=_url(fila) if con_contenido else None,
    )


# E04_04 ---------------------------------------------------------------------------------


def _preparar(conexion: Connection, acceso: Acceso, pedido: Preparar) -> Hecho:
    oferta = conexion.execute(
        OFERTA, {"agencia": acceso.agencia, "oferta": pedido.oferta_id}
    ).one_or_none()
    if oferta is None:
        raise HTTPException(404)
    elegible = (
        oferta.visibilidad == "publicada"
        and oferta.disponibilidad == "disponible"
        and oferta.titulo is not None
        and not oferta.sin_permiso_exacto
    )
    if elegible:
        calculado = faltantes.total(_datos(oferta))
        elegible = calculado is None or calculado <= faltantes.TOPE
    if not elegible:
        raise ReglaIncumplida(["oferta_no_elegible"])
    if oferta.version_comercial != pedido.version_oferta:
        raise Conflicto(oferta.version_comercial)
    preparacion = uuid4()
    conexion.execute(
        text(
            "INSERT INTO preparacion (agencia_id, id, oferta_id, revision_id, version_oferta,"
            " actor_id, vence_en, estado) VALUES (:agencia, :id, :oferta, :revision, :version,"
            " :actor, now() + CAST(:vigencia AS interval), 'preparada')"
        ),
        {
            "agencia": acceso.agencia,
            "id": preparacion,
            "oferta": pedido.oferta_id,
            "revision": oferta.revision_publica_id,
            "version": pedido.version_oferta,
            "actor": acceso.membresia,
            "vigencia": VIGENCIA,
        },
    )
    return Hecho(preparacion, 1)


@router.post(
    "/preparaciones",
    operation_id="E04_04",
    status_code=201,
    response_model_exclude_none=True,
)
def preparar(
    pedido: Preparar,
    acceso: Annotated[Acceso, Depends(exigir("E04_04"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
) -> Preparacion:
    def responder(conexion: Connection, hecho: Hecho) -> Preparacion:
        leida = _proyectar(_leer(conexion, acceso, hecho.recurso_id, bloquear=False))
        # Repetir la clave solo devuelve una preparada vigente; si no, 409 sin contenido.
        if leida.estado != "preparada":
            raise Conflicto()
        return leida

    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E04_04", 201, "respuesta_preparada", "preparacion"),
        firma("E04_04", pedido),
        lambda conexion: _preparar(conexion, acceso, pedido),
        responder,
    )


# E04_05 ---------------------------------------------------------------------------------


@router.get(
    "/preparaciones/{preparacionId}", operation_id="E04_05", response_model_exclude_none=True
)
def recuperar(
    preparacionId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E04_05"))],
    lectura: Lectura,
) -> Preparacion:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return _proyectar(_leer(conexion, acceso, preparacionId, bloquear=False))


# E04_06 ---------------------------------------------------------------------------------


def _salir(
    conexion: Connection, acceso: Acceso, preparacion: UUID, esperada: int, pedido: Salida
) -> Hecho:
    fila = _leer(conexion, acceso, preparacion, bloquear=True)
    if fila.version != esperada:
        raise Conflicto(fila.version)
    estado = _estado(fila)
    if pedido.accion == "copiar" and estado not in ("preparada", "habilitada"):
        raise Conflicto()
    if pedido.accion == "cancelar" and estado == "cancelada":
        raise Conflicto()
    nueva = esperada + 1
    conexion.execute(
        text(
            "UPDATE preparacion SET estado = :estado, version = :version"
            " WHERE agencia_id = :agencia AND id = :id"
        ),
        {
            "agencia": acceso.agencia,
            "id": preparacion,
            "estado": "habilitada" if pedido.accion == "copiar" else "cancelada",
            "version": nueva,
        },
    )
    return Hecho(preparacion, nueva)


@router.post(
    "/preparaciones/{preparacionId}/salida",
    operation_id="E04_06",
    response_model_exclude_none=True,
)
def salida(
    preparacionId: UUID,
    pedido: Salida,
    acceso: Annotated[Acceso, Depends(exigir("E04_06"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Habilitacion:
    def responder(conexion: Connection, hecho: Hecho) -> Habilitacion:
        # Se relee también al repetir la clave: una habilitada que caducó no entrega nada.
        leida = _proyectar(_leer(conexion, acceso, preparacionId, bloquear=False))
        if pedido.accion == "cancelar":
            if leida.estado != "cancelada":
                raise Conflicto()
            return Habilitacion(preparacion_id=leida.id, estado="cancelada", version=leida.version)
        if leida.estado != "habilitada":
            raise Conflicto()
        return Habilitacion(
            preparacion_id=leida.id,
            estado="habilitada",
            version=leida.version,
            texto=leida.texto,
            enlace=leida.url,
        )

    tipo = "respuesta_habilitada" if pedido.accion == "copiar" else "respuesta_cancelada"
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E04_06", 200, tipo, "preparacion"),
        firma("E04_06", pedido, preparacionId, version),
        lambda conexion: _salir(conexion, acceso, preparacionId, version, pedido),
        responder,
    )
