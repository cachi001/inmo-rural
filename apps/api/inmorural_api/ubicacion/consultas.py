"""Lectura de la ubicación de una revisión, y su copia a la revisión siguiente."""

from typing import Any
from uuid import UUID, uuid4

from fastapi import HTTPException
from sqlalchemy import Connection, Row, text

from inmorural_api.lotes.modelos import Contorno, Parcela
from inmorural_api.ubicacion.modelos import GeografiaPublica, Lugar, Punto, Ubicacion

# Los del contorno: un centímetro, la misma grilla con que se guarda.
DECIMALES = 7

UBICACION = text(
    "SELECT o.version, u.precision, ST_X(u.punto_privado) AS privado_x,"  # noqa: S608
    " ST_Y(u.punto_privado) AS privado_y, ST_X(u.punto_publico) AS publico_x,"
    " ST_Y(u.punto_publico) AS publico_y, ST_X(u.entrada) AS entrada_x,"
    " ST_Y(u.entrada) AS entrada_y, coalesce(u.permitir_llegada, false) AS permitir_llegada,"
    " u.entrada_confirmada_en IS NOT NULL AS confirmada,"
    f" ST_AsGeoJSON(u.contorno, {DECIMALES}, 0) AS contorno, u.fuente, u.area_calculada_m2,"
    " coalesce(u.fraccion_confirmada, false) AS fraccion_confirmada FROM revision r"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " LEFT JOIN ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id"
    " WHERE r.agencia_id = :agencia AND r.oferta_id = :oferta AND r.id = :revision"
)

# Sin las confirmaciones, la llegada ni el permiso de precisión: se verifican en cada revisión.
COPIAR = text(
    "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_privado, punto_publico,"
    " entrada, contorno, fuente, area_calculada_m2) SELECT u.agencia_id, :id, n.id,"
    " CASE WHEN u.precision = 'exacta' THEN 'zona' ELSE u.precision END, u.punto_privado,"
    " CASE WHEN u.precision <> 'exacta' THEN u.punto_publico END, u.entrada, u.contorno,"
    " u.fuente, u.area_calculada_m2 FROM revision n"
    " JOIN revision a ON a.agencia_id = n.agencia_id AND a.oferta_id = n.oferta_id"
    " AND a.numero = n.numero - 1"
    " JOIN ubicacion u ON u.agencia_id = a.agencia_id AND u.revision_id = a.id"
    " WHERE n.agencia_id = :agencia AND n.id = :revision"
)


def sin_permiso(agencia: str, revision: str) -> str:
    """SQL: la revisión es exacta y no tiene un permiso vigente para esa misma entrada.

    Compara la hora actual y no la del comienzo de la transacción, que pudo esperar. Los dos
    argumentos son columnas o parámetros de la consulta, nunca datos.
    """
    return (
        "EXISTS (SELECT FROM ubicacion su WHERE"  # noqa: S608
        f" su.agencia_id = {agencia} AND su.revision_id = {revision} AND su.precision = 'exacta'"
        " AND NOT EXISTS (SELECT FROM permiso_precision sp WHERE sp.agencia_id = su.agencia_id"
        " AND sp.revision_id = su.revision_id AND sp.entrada = su.entrada"
        " AND sp.revocada_en IS NULL AND sp.desde <= clock_timestamp()"
        " AND clock_timestamp() < sp.hasta))"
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
    parcela = None
    if fila.contorno is not None:
        parcela = Parcela(
            contorno=Contorno.model_validate_json(fila.contorno),
            fuente=fila.fuente,
            confirmar_fraccion=fila.fraccion_confirmada,
        )
    elif fila.fraccion_confirmada:
        parcela = Parcela(confirmar_fraccion=True)
    area = fila.area_calculada_m2
    return Ubicacion(
        revision_id=revision,
        lugar=lugar,
        parcela=parcela,
        area_calculada_m2=None if area is None else f"{area:.4f}",
        version_oferta=fila.version,
    )


def copiar_de_la_anterior(conexion: Connection, agencia: UUID, revision: UUID) -> None:
    conexion.execute(COPIAR, {"agencia": agencia, "id": uuid4(), "revision": revision})


def geografia(
    precision: str | None,
    x: float | None,
    y: float | None,
    llegada_x: float | None,
    llegada_y: float | None,
) -> GeografiaPublica | None:
    """Lo que se publica de la ubicación. Quien llama ya comprobó el permiso de una exacta."""
    visible, llegada = punto(x, y), punto(llegada_x, llegada_y)
    if precision is None or (visible is None and llegada is None):
        return None
    return GeografiaPublica.model_validate(
        {"precision": precision, "punto": visible, "llegada": llegada}
    )


def publica(fila: Row[Any]) -> GeografiaPublica | None:
    """De una fila de la vista previa. Las lecturas que no traen la llegada nunca son exactas."""
    return geografia(
        fila.ubicacion_precision,
        fila.ubicacion_x,
        fila.ubicacion_y,
        getattr(fila, "llegada_x", None),
        getattr(fila, "llegada_y", None),
    )
