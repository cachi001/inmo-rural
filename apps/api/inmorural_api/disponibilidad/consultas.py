"""Lecturas de reservas, cierres e importes. Cada una filtra por agencia, además de la base."""

from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import Connection, text

from inmorural_api.disponibilidad.modelos import (
    Cierre,
    DetallePrivado,
    Historial,
    Reserva,
    ValorHistorico,
)

RESERVAS = (
    "SELECT r.id, r.oferta_id, r.estado, r.responsable_id, r.creado_en, r.final_en,"
    " o.version AS version_oferta FROM reserva r"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " WHERE r.agencia_id = :agencia"
)
# Un alquiler no lleva importe: nunca está pendiente.
CIERRES = (
    "SELECT c.id, c.oferta_id, c.reserva_id, c.tipo, c.fecha, c.actor_id, c.version,"
    " o.version AS version_oferta, c.tipo = 'venta' AND NOT EXISTS (SELECT 1 FROM importe_cierre m"
    " WHERE m.agencia_id = c.agencia_id AND m.cierre_id = c.id) AS importe_pendiente"
    " FROM cierre c JOIN oferta o ON o.agencia_id = c.agencia_id AND o.id = c.oferta_id"
    " WHERE c.agencia_id = :agencia"
)


def leer_reserva(conexion: Connection, agencia: UUID, reserva: UUID) -> Reserva:
    fila = (
        conexion.execute(text(RESERVAS + " AND r.id = :id"), {"agencia": agencia, "id": reserva})
        .mappings()
        .one_or_none()
    )
    if fila is None:
        raise HTTPException(404)
    return Reserva.model_validate(dict(fila))


def leer_cierre(conexion: Connection, agencia: UUID, cierre: UUID) -> Cierre:
    fila = (
        conexion.execute(text(CIERRES + " AND c.id = :id"), {"agencia": agencia, "id": cierre})
        .mappings()
        .one_or_none()
    )
    if fila is None:
        raise HTTPException(404)
    return Cierre.model_validate(dict(fila))


def leer_historial(conexion: Connection, agencia: UUID, oferta: UUID) -> Historial:
    """Las reservas, de la más nueva a la más vieja, y el cierre si lo hay."""
    valores = {"agencia": agencia, "oferta": oferta}
    # Una sola lectura de la versión: vale para todo lo que se informa.
    version = conexion.scalar(
        text("SELECT version FROM oferta WHERE agencia_id = :agencia AND id = :oferta"), valores
    )
    if version is None:
        raise HTTPException(404)
    reservas = conexion.execute(
        text(RESERVAS + " AND r.oferta_id = :oferta ORDER BY r.creado_en DESC, r.id"), valores
    ).mappings()
    cierre = (
        conexion.execute(text(CIERRES + " AND c.oferta_id = :oferta"), valores)
        .mappings()
        .one_or_none()
    )
    return Historial(
        oferta_id=oferta,
        version=version,
        reservas=[Reserva.model_validate({**r, "version_oferta": version}) for r in reservas],
        cierre=None
        if cierre is None
        else Cierre.model_validate({**cierre, "version_oferta": version}),
    )


def leer_importes(conexion: Connection, agencia: UUID, cierre: UUID) -> DetallePrivado:
    """Solo para el encargado. Un alquiler no tiene este detalle."""
    valores = {"agencia": agencia, "cierre": cierre}
    version = conexion.scalar(
        text(
            "SELECT version FROM cierre WHERE agencia_id = :agencia AND id = :cierre"
            " AND tipo = 'venta'"
        ),
        valores,
    )
    if version is None:
        raise HTTPException(404)
    filas = conexion.execute(
        text(
            "SELECT numero, importe, motivo, creado_en, actor_id FROM importe_cierre"
            " WHERE agencia_id = :agencia AND cierre_id = :cierre ORDER BY numero"
        ),
        valores,
    )
    return DetallePrivado(
        cierre_id=cierre,
        version=version,
        historial=[
            ValorHistorico(
                importe_usd=f"{f.importe:.2f}",
                motivo=f.motivo,
                numero=f.numero,
                fecha=f.creado_en,
                actor_id=f.actor_id,
            )
            for f in filas
        ],
    )
