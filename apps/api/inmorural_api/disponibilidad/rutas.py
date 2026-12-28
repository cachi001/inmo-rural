"""E05_01 a E05_08: reservar, liberar, cerrar, importes privados y volver a ofrecer.

Toda escritura toma primero la oferta y compara su versión: dos pedidos a la vez no se pisan.
El importe de una venta es privado del encargado: solo sale por E05_06 y E05_07.
"""

from datetime import UTC, datetime, timedelta
from typing import Annotated, Any
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.disponibilidad import consultas
from inmorural_api.disponibilidad.modelos import (
    Cerrar,
    Cierre,
    DetallePrivado,
    Historial,
    ImportePrivado,
    Motivo,
    Reoferta,
    Reserva,
    Reservar,
    Venta,
)
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.ofertas import consultas as ofertas
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA, Oferta


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E05"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]

# Un reloj adelantado unos minutos no invalida la fecha; una fecha futura, sí.
TOLERANCIA_DEL_RELOJ = timedelta(minutes=5)
CARGA_INICIAL = "Cargado al registrar la venta."
CERRADA = {"venta": "vendida", "alquiler": "alquilada"}

# El contenido que pasa a la oferta nueva. El precio queda pendiente y el permiso no se copia.
CONTENIDO = (
    "titulo, zona, descripcion, ofrecida_m2, terreno_m2, cubierta_m2, financiacion, destacados,"
    " pendientes, uso_actual, acceso, agua, mejoras"
)


def _tomar(conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int) -> Row[Any]:
    actual = conexion.execute(
        text(
            "SELECT version, visibilidad, disponibilidad, operacion, inmueble_id FROM oferta"
            " WHERE agencia_id = :agencia AND id = :oferta FOR UPDATE"
        ),
        {"agencia": acceso.agencia, "oferta": oferta},
    ).one_or_none()
    if actual is None:
        raise HTTPException(404)
    if actual.version != esperada:
        raise Conflicto(actual.version)
    return actual


def _pasar_a(
    conexion: Connection, acceso: Acceso, oferta: UUID, disponibilidad: str, version: int
) -> None:
    """La visibilidad no cambia: lo oculto sigue oculto."""
    conexion.execute(
        text(
            "UPDATE oferta SET disponibilidad = :disponibilidad, version = :version,"
            " version_comercial = version_comercial + 1 WHERE agencia_id = :agencia AND id = :id"
        ),
        {
            "agencia": acceso.agencia,
            "id": oferta,
            "disponibilidad": disponibilidad,
            "version": version,
        },
    )


# E05_01 ---------------------------------------------------------------------------------


@router.get(
    "/ofertas/{ofertaId}/operaciones", operation_id="E05_01", response_model_exclude_none=True
)
def historial_comercial(
    ofertaId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E05_01"))],
    lectura: Lectura,
) -> Historial:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_historial(conexion, acceso.agencia, ofertaId)


# E05_02 ---------------------------------------------------------------------------------


def _reservar(conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int) -> Hecho:
    actual = _tomar(conexion, acceso, oferta, esperada)
    if (actual.visibilidad, actual.disponibilidad) != ("publicada", "disponible"):
        raise ReglaIncumplida(["no_se_puede_reservar"])
    reserva = uuid4()
    conexion.execute(
        text(
            "INSERT INTO reserva (agencia_id, id, oferta_id, responsable_id, estado)"
            " VALUES (:agencia, :id, :oferta, :responsable, 'activa')"
        ),
        {
            "agencia": acceso.agencia,
            "id": reserva,
            "oferta": oferta,
            "responsable": acceso.membresia,
        },
    )
    _pasar_a(conexion, acceso, oferta, "reservada", esperada + 1)
    return Hecho(reserva, esperada + 1)


def _responder_reserva(conexion: Connection, acceso: Acceso, hecho: Hecho) -> Reserva:
    leida = consultas.leer_reserva(conexion, acceso.agencia, hecho.recurso_id)
    # Si la oferta siguió cambiando, no se presenta otro estado como el resultado del pedido.
    if leida.version_oferta != hecho.version:
        raise Conflicto(leida.version_oferta)
    return leida


@router.post(
    "/ofertas/{ofertaId}/reservas", operation_id="E05_02", response_model_exclude_none=True
)
def reservar(
    ofertaId: UUID,
    pedido: Reservar,
    acceso: Annotated[Acceso, Depends(exigir("E05_02"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Reserva:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E05_02", 200, "oferta_reservada", "reserva"),
        firma("E05_02", pedido, ofertaId, version),
        lambda conexion: _reservar(conexion, acceso, ofertaId, version),
        lambda conexion, hecho: _responder_reserva(conexion, acceso, hecho),
    )


# E05_03 ---------------------------------------------------------------------------------


def _terminar_reserva(
    conexion: Connection, acceso: Acceso, reserva: UUID, estado: str, motivo: str | None
) -> None:
    conexion.execute(
        text(
            "UPDATE reserva SET estado = :estado, final_en = now(), final_por = :actor,"
            " motivo = :motivo WHERE agencia_id = :agencia AND id = :id"
        ),
        {
            "agencia": acceso.agencia,
            "id": reserva,
            "estado": estado,
            "actor": acceso.membresia,
            "motivo": motivo,
        },
    )


def _liberar(
    conexion: Connection,
    acceso: Acceso,
    oferta: UUID,
    reserva: UUID,
    esperada: int,
    pedido: Motivo,
) -> Hecho:
    _tomar(conexion, acceso, oferta, esperada)
    estado = conexion.scalar(
        text(
            "SELECT estado FROM reserva"
            " WHERE agencia_id = :agencia AND oferta_id = :oferta AND id = :reserva"
        ),
        {"agencia": acceso.agencia, "oferta": oferta, "reserva": reserva},
    )
    if estado is None:
        raise HTTPException(404)
    if estado != "activa":
        raise ReglaIncumplida(["reserva_terminada"])
    _terminar_reserva(conexion, acceso, reserva, "liberada", pedido.motivo)
    _pasar_a(conexion, acceso, oferta, "disponible", esperada + 1)
    return Hecho(reserva, esperada + 1)


@router.post(
    "/ofertas/{ofertaId}/reservas/{reservaId}/liberacion",
    operation_id="E05_03",
    response_model_exclude_none=True,
)
def liberar(
    ofertaId: UUID,
    reservaId: UUID,
    pedido: Motivo,
    acceso: Annotated[Acceso, Depends(exigir("E05_03"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Reserva:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E05_03", 200, "reserva_liberada", "reserva"),
        firma("E05_03", pedido, ofertaId, reservaId, version),
        lambda conexion: _liberar(conexion, acceso, ofertaId, reservaId, version, pedido),
        lambda conexion, hecho: _responder_reserva(conexion, acceso, hecho),
    )


# E05_04 y E05_05 ------------------------------------------------------------------------


def _anotar_importe(
    conexion: Connection, acceso: Acceso, cierre: UUID, importe: str, motivo: str
) -> None:
    """Agrega una versión. Quien llama ya tiene tomado el cierre."""
    conexion.execute(
        text(
            "INSERT INTO importe_cierre (agencia_id, id, cierre_id, numero, importe, moneda,"
            " actor_id, motivo) SELECT :agencia, :id, :cierre, coalesce(max(numero), 0) + 1,"
            " CAST(:importe AS numeric(18,2)), 'USD', :actor, :motivo FROM importe_cierre"
            " WHERE agencia_id = :agencia AND cierre_id = :cierre"
        ),
        {
            "agencia": acceso.agencia,
            "id": uuid4(),
            "cierre": cierre,
            "importe": importe,
            "actor": acceso.membresia,
            "motivo": motivo,
        },
    )


def _cerrar(
    conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int, pedido: Cerrar
) -> Hecho:
    actual = _tomar(conexion, acceso, oferta, esperada)
    estado = (actual.visibilidad, actual.disponibilidad)
    # Sin reserva, solo lo publicado y disponible.
    if estado not in (
        ("publicada", "disponible"),
        ("publicada", "reservada"),
        ("oculta", "reservada"),
    ):
        raise ReglaIncumplida(["no_se_puede_cerrar"])
    if pedido.tipo != actual.operacion:
        raise ReglaIncumplida(["tipo"])
    if pedido.fecha > datetime.now(UTC) + TOLERANCIA_DEL_RELOJ:
        raise ReglaIncumplida(["fecha"])
    reserva: UUID | None = None
    if actual.disponibilidad == "reservada":
        reserva = conexion.execute(
            text(
                "SELECT id FROM reserva WHERE agencia_id = :agencia AND oferta_id = :oferta"
                " AND estado = 'activa'"
            ),
            {"agencia": acceso.agencia, "oferta": oferta},
        ).scalar_one()
        _terminar_reserva(conexion, acceso, reserva, "consumida", None)
    cierre = uuid4()
    conexion.execute(
        text(
            "INSERT INTO cierre (agencia_id, id, oferta_id, reserva_id, tipo, fecha, actor_id)"
            " VALUES (:agencia, :id, :oferta, :reserva, :tipo, :fecha, :actor)"
        ),
        {
            "agencia": acceso.agencia,
            "id": cierre,
            "oferta": oferta,
            "reserva": reserva,
            "tipo": pedido.tipo,
            "fecha": pedido.fecha,
            "actor": acceso.membresia,
        },
    )
    if isinstance(pedido, Venta) and pedido.importe_usd is not None:
        _anotar_importe(conexion, acceso, cierre, pedido.importe_usd, CARGA_INICIAL)
    _pasar_a(conexion, acceso, oferta, CERRADA[pedido.tipo], esperada + 1)
    return Hecho(cierre, esperada + 1)


@router.post("/ofertas/{ofertaId}/cierres", operation_id="E05_04", response_model_exclude_none=True)
def cerrar(
    ofertaId: UUID,
    pedido: Cerrar,
    acceso: Annotated[Acceso, Depends(exigir("E05_04"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Cierre:
    def responder(conexion: Connection, hecho: Hecho) -> Cierre:
        leido = consultas.leer_cierre(conexion, acceso.agencia, hecho.recurso_id)
        if leido.version_oferta != hecho.version:
            raise Conflicto(leido.version_oferta)
        return leido

    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E05_04", 200, "oferta_cerrada", "cierre"),
        firma("E05_04", pedido, ofertaId, version),
        lambda conexion: _cerrar(conexion, acceso, ofertaId, version, pedido),
        responder,
    )


@router.get("/cierres/{cierreId}", operation_id="E05_05", response_model_exclude_none=True)
def leer_cierre(
    cierreId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E05_05"))],
    lectura: Lectura,
) -> Cierre:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_cierre(conexion, acceso.agencia, cierreId)


# E05_06 y E05_07 ------------------------------------------------------------------------


@router.get("/cierres/{cierreId}/importes", operation_id="E05_06", response_model_exclude_none=True)
def leer_importes(
    cierreId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E05_06"))],
    lectura: Lectura,
) -> DetallePrivado:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_importes(conexion, acceso.agencia, cierreId)


def _corregir(
    conexion: Connection, acceso: Acceso, cierre: UUID, esperada: int, pedido: ImportePrivado
) -> Hecho:
    de_cierre = {"agencia": acceso.agencia, "cierre": cierre}
    actual = conexion.execute(
        text(
            "SELECT version, tipo FROM cierre"
            " WHERE agencia_id = :agencia AND id = :cierre FOR UPDATE"
        ),
        de_cierre,
    ).one_or_none()
    if actual is None:
        raise HTTPException(404)
    if actual.tipo != "venta":
        raise ReglaIncumplida(["solo_ventas"])
    if actual.version != esperada:
        raise Conflicto(actual.version)
    _anotar_importe(conexion, acceso, cierre, pedido.importe_usd, pedido.motivo)
    conexion.execute(
        text("UPDATE cierre SET version = :version WHERE agencia_id = :agencia AND id = :cierre"),
        {**de_cierre, "version": esperada + 1},
    )
    return Hecho(cierre, esperada + 1)


@router.post(
    "/cierres/{cierreId}/importes", operation_id="E05_07", response_model_exclude_none=True
)
def corregir_importe(
    cierreId: UUID,
    pedido: ImportePrivado,
    acceso: Annotated[Acceso, Depends(exigir("E05_07"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> DetallePrivado:
    def responder(conexion: Connection, hecho: Hecho) -> DetallePrivado:
        leido = consultas.leer_importes(conexion, acceso.agencia, hecho.recurso_id)
        if leido.version != hecho.version:
            raise Conflicto(leido.version)
        return leido

    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E05_07", 200, "importe_corregido", "cierre"),
        firma("E05_07", pedido, cierreId, version),
        lambda conexion: _corregir(conexion, acceso, cierreId, version, pedido),
        responder,
    )


# E05_08 ---------------------------------------------------------------------------------


def _reofertar(
    conexion: Connection, acceso: Acceso, origen: UUID, esperada: int, pedido: Reoferta
) -> Hecho:
    actual = _tomar(conexion, acceso, origen, esperada)
    if actual.visibilidad != "retirada" and actual.disponibilidad not in CERRADA.values():
        raise ReglaIncumplida(["oferta_abierta"])
    valores = {"agencia": acceso.agencia, "origen": origen, **pedido.model_dump()}
    usada = conexion.scalar(
        text("SELECT 1 FROM oferta WHERE agencia_id = :agencia AND referencia = :referencia"),
        valores,
    )
    if usada is not None:
        raise Conflicto(campos=["referencia"])
    nueva: UUID | None = conexion.scalar(
        text(
            "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
            " disponibilidad, origen_id) VALUES (:agencia, :id, :inmueble, :referencia,"
            " :operacion, 'borrador', 'disponible', :origen) ON CONFLICT DO NOTHING RETURNING id"
        ),
        {**valores, "id": uuid4(), "inmueble": actual.inmueble_id},
    )
    # El inmueble ya tiene otra oferta abierta, o alguien usó la referencia en este momento.
    if nueva is None:
        raise Conflicto()
    # Parte de lo último aprobado o, si nunca se aprobó nada, de la última revisión.
    conexion.execute(
        text(
            f"INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id,"  # noqa: S608
            f" precio_tipo, {CONTENIDO}) SELECT agencia_id, :id, :nueva, 1, 'borrador', :autor,"
            f" 'pendiente', {CONTENIDO} FROM revision WHERE agencia_id = :agencia"
            " AND oferta_id = :origen ORDER BY (estado = 'aprobada') DESC, numero DESC LIMIT 1"
        ),
        {
            "agencia": acceso.agencia,
            "origen": origen,
            "id": uuid4(),
            "nueva": nueva,
            "autor": acceso.membresia,
        },
    )
    return Hecho(nueva, 1)


@router.post(
    "/ofertas/{ofertaId}/reofertas", operation_id="E05_08", response_model_exclude_none=True
)
def reofertar(
    ofertaId: UUID,
    pedido: Reoferta,
    acceso: Annotated[Acceso, Depends(exigir("E05_08"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Oferta:
    # Repetir devuelve la oferta creada como está, igual que al abrirla (E02_04).
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E05_08", 200, "oferta_reabierta", "oferta"),
        firma("E05_08", pedido, ofertaId, version),
        lambda conexion: _reofertar(conexion, acceso, ofertaId, version, pedido),
        lambda conexion, hecho: ofertas.leer_oferta(conexion, acceso.agencia, hecho.recurso_id),
    )
