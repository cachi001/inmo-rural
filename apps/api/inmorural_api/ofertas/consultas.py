"""SQL de la cartera. Cada consulta filtra por agencia, además de la seguridad por fila."""

from collections.abc import Mapping
from decimal import Decimal
from typing import Any
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import Connection, text

from inmorural_api.ofertas.modelos import (
    Bien,
    Consultar,
    Edicion,
    Monto,
    Oferta,
    Pendiente,
    PermisoDifusion,
    Precio,
    Resumen,
    Revision,
)

Fila = Mapping[Any, Any]

COLUMNAS_DE_BIEN = "id, codigo, tipo, conjunto_id, numero_lote, fuente"

# La revisión que describe la oferta en la lista: la de trabajo o, si no hay, la última.
OFERTAS = """
SELECT o.id, o.inmueble_id, o.referencia, o.operacion, o.version, o.disponibilidad,
  o.visibilidad, o.version_comercial, o.revision_publica_id, o.origen_id,
  t.id AS revision_trabajo_id, i.tipo AS r_tipo, r.estado AS r_estado, r.titulo AS r_titulo,
  r.zona AS r_zona, r.ofrecida_m2 AS r_ofrecida_m2, r.cubierta_m2 AS r_cubierta_m2,
  r.precio_tipo, r.importe, r.moneda, r.base, l.codigo AS r_loteo,
  i.numero_lote AS r_numero_lote,
  CASE WHEN r.estado = 'borrador' AND r.pedido_difusion_version = o.version
    THEN r.pedido_difusion_en END AS r_difusion_solicitada_en,
  (SELECT f.archivo_id FROM foto_revision f
    JOIN archivo a ON a.agencia_id = f.agencia_id AND a.id = f.archivo_id
    WHERE f.agencia_id = o.agencia_id AND f.revision_id = r.id
      AND f.posicion = 1 AND a.estado = 'autorizado') AS r_portada_id
FROM oferta o
JOIN inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
LEFT JOIN inmueble l ON l.agencia_id = i.agencia_id AND l.id = i.conjunto_id
LEFT JOIN revision t ON t.agencia_id = o.agencia_id AND t.oferta_id = o.id
  AND t.estado IN ('borrador', 'en_revision')
LEFT JOIN LATERAL (
  SELECT * FROM revision u WHERE u.agencia_id = o.agencia_id AND u.oferta_id = o.id
  ORDER BY (u.id = t.id) DESC NULLS LAST, u.numero DESC LIMIT 1
) r ON true
WHERE o.agencia_id = :agencia
"""

REVISION = text(
    "SELECT r.*, o.version AS version_oferta, a.decision AS a_decision,"
    " a.evidencia AS a_evidencia, a.confirmada_en AS a_confirmada_en FROM revision r"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " LEFT JOIN autorizacion a ON a.agencia_id = r.agencia_id AND a.revision_id = r.id"
    " WHERE r.agencia_id = :agencia AND r.oferta_id = :oferta AND r.id = :revision"
)
# Las fotos de una revisión, con la portada primero. Una revocada ya no está asociada.
FOTOS = text(
    "SELECT archivo_id FROM foto_revision WHERE agencia_id = :agencia AND revision_id = :revision"
    " ORDER BY posicion"
)


def _decimal(valor: Decimal | None, decimales: int) -> str | None:
    return None if valor is None else f"{valor:.{decimales}f}"


def _precio(fila: Fila) -> Precio:
    if fila["precio_tipo"] == "informado":
        return Monto(
            modo="informado",
            importe=f"{fila['importe']:.2f}",
            moneda=fila["moneda"],
            base=fila["base"],
        )
    if fila["precio_tipo"] == "consultar":
        return Consultar(modo="consultar")
    return Pendiente(modo="pendiente")


def bien(fila: Fila) -> Bien:
    return Bien.model_validate(dict(fila))


def oferta(fila: Fila) -> Oferta:
    con_revision = fila["r_estado"] is not None
    resumen = Resumen(
        tipo=fila["r_tipo"],
        estado=fila["r_estado"],
        portada_id=fila["r_portada_id"],
        difusion_solicitada_en=fila["r_difusion_solicitada_en"],
        titulo=fila["r_titulo"],
        zona=fila["r_zona"],
        ofrecida_m2=_decimal(fila["r_ofrecida_m2"], 4),
        cubierta_m2=_decimal(fila["r_cubierta_m2"], 4),
        loteo=fila["r_loteo"],
        numero_lote=fila["r_numero_lote"],
        precio=_precio(fila) if con_revision else None,
    )
    propios = {c: fila[c] for c in Oferta.model_fields if c != "resumen"}
    return Oferta(**propios, resumen=resumen)


def leer_bien(conexion: Connection, agencia: UUID, inmueble: UUID) -> Bien:
    fila = (
        conexion.execute(
            text(
                f"SELECT {COLUMNAS_DE_BIEN} FROM inmueble"  # noqa: S608
                " WHERE agencia_id = :agencia AND id = :id"
            ),
            {"agencia": agencia, "id": inmueble},
        )
        .mappings()
        .one_or_none()
    )
    if fila is None:
        raise HTTPException(404)
    return bien(fila)


def leer_oferta(conexion: Connection, agencia: UUID, identificador: UUID) -> Oferta:
    fila = (
        conexion.execute(
            text(OFERTAS + " AND o.id = :id"), {"agencia": agencia, "id": identificador}
        )
        .mappings()
        .one_or_none()
    )
    if fila is None:
        raise HTTPException(404)
    return oferta(fila)


def fotos(conexion: Connection, agencia: UUID, revision: UUID) -> list[UUID]:
    return list(conexion.scalars(FOTOS, {"agencia": agencia, "revision": revision}))


def leer_revision(
    conexion: Connection, agencia: UUID, identificador: UUID, revision: UUID
) -> Revision:
    fila = (
        conexion.execute(
            REVISION, {"agencia": agencia, "oferta": identificador, "revision": revision}
        )
        .mappings()
        .one_or_none()
    )
    if fila is None:
        raise HTTPException(404)
    textos = ["titulo", "zona", "descripcion", "financiacion"]
    textos += ["uso_actual", "acceso", "agua", "mejoras"]
    medidas = ("ofrecida_m2", "terreno_m2", "cubierta_m2")
    datos: dict[str, Any] = {campo: fila[campo] for campo in [*textos, "destacados", "pendientes"]}
    datos |= {medida: _decimal(fila[medida], 4) for medida in medidas}
    # Sin fotos no se informa la lista, igual que los demás campos vacíos.
    datos["fotos"] = fotos(conexion, agencia, revision) or None
    contenido = Edicion.model_construct(precio=_precio(fila), **datos)
    autorizacion = None
    if fila["a_decision"] is not None:
        autorizacion = PermisoDifusion.model_construct(
            decision=fila["a_decision"],
            evidencia=fila["a_evidencia"],
            confirmada_en=fila["a_confirmada_en"],
        )
    return Revision.model_construct(
        id=fila["id"],
        oferta_id=fila["oferta_id"],
        numero=fila["numero"],
        version_oferta=fila["version_oferta"],
        estado=fila["estado"],
        contenido=contenido,
        autorizacion=autorizacion,
    )
