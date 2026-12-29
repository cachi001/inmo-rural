"""Lectura de la ubicación de una revisión, y su copia a la revisión siguiente."""

from typing import Any
from uuid import UUID, uuid4

from fastapi import HTTPException
from sqlalchemy import Connection, Row, text

from inmorural_api.ubicacion.modelos import GeografiaPublica, Lugar, Punto, Ubicacion

UBICACION = text(
    "SELECT o.version, u.precision, ST_X(u.punto_privado) AS privado_x,"
    " ST_Y(u.punto_privado) AS privado_y, ST_X(u.punto_publico) AS publico_x,"
    " ST_Y(u.punto_publico) AS publico_y, ST_X(u.entrada) AS entrada_x,"
    " ST_Y(u.entrada) AS entrada_y, coalesce(u.permitir_llegada, false) AS permitir_llegada,"
    " u.entrada_confirmada_en IS NOT NULL AS confirmada FROM revision r"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " LEFT JOIN ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id"
    " WHERE r.agencia_id = :agencia AND r.oferta_id = :oferta AND r.id = :revision"
)

# Sin la confirmación, la llegada ni el permiso de precisión: se verifican en cada revisión.
COPIAR = text(
    "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_privado, punto_publico,"
    " entrada) SELECT u.agencia_id, :id, n.id,"
    " CASE WHEN u.precision = 'exacta' THEN 'zona' ELSE u.precision END, u.punto_privado,"
    " CASE WHEN u.precision <> 'exacta' THEN u.punto_publico END, u.entrada FROM revision n"
    " JOIN revision a ON a.agencia_id = n.agencia_id AND a.oferta_id = n.oferta_id"
    " AND a.numero = n.numero - 1"
    " JOIN ubicacion u ON u.agencia_id = a.agencia_id AND u.revision_id = a.id"
    " WHERE n.agencia_id = :agencia AND n.id = :revision"
)


def punto(x: float | None, y: float | None) -> Punto | None:
    return None if x is None or y is None else Punto(type="Point", coordinates=(x, y))


def leer(conexion: Connection, agencia: UUID, oferta: UUID, revision: UUID) -> Ubicacion:
    fila = conexion.execute(
        UBICACION, {"agencia": agencia, "oferta": oferta, "revision": revision}
    ).one_or_none()
    if fila is None:
        raise HTTPException(404)
    puntos = {
        "punto_privado": punto(fila.privado_x, fila.privado_y),
        "punto_publico": punto(fila.publico_x, fila.publico_y),
        "entrada": punto(fila.entrada_x, fila.entrada_y),
    }
    lugar = Lugar(
        precision=fila.precision or "zona",
        permitir_llegada=fila.permitir_llegada,
        confirmar_entrada=fila.confirmada,
        **{nombre: valor for nombre, valor in puntos.items() if valor is not None},
    )
    return Ubicacion(revision_id=revision, lugar=lugar, version_oferta=fila.version)


def copiar_de_la_anterior(conexion: Connection, agencia: UUID, revision: UUID) -> None:
    conexion.execute(COPIAR, {"agencia": agencia, "id": uuid4(), "revision": revision})


def publica(fila: Row[Any]) -> GeografiaPublica | None:
    """De una fila con `ubicacion_precision`, `ubicacion_x` y `ubicacion_y`, y nada privado."""
    zona = punto(fila.ubicacion_x, fila.ubicacion_y)
    if zona is None or fila.ubicacion_precision == "exacta":
        return None
    return GeografiaPublica(precision=fila.ubicacion_precision, punto=zona)
