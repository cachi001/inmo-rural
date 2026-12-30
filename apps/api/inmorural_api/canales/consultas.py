"""Lecturas de canales y bajas. Cada una filtra por agencia, además de la base.

Las pendientes no se guardan: son las ofertas que no se ofrecen por los canales que ya existían,
menos las confirmadas. Así ninguna se pierde por una tarea que falló.
"""

from typing import Any
from uuid import UUID

from fastapi import HTTPException
from sqlalchemy import Connection, RowMapping, text

from inmorural_api.auth.dependencias import Acceso
from inmorural_api.canales.modelos import BajaDeCanal, BajasDeOferta, Canal, Canales
from inmorural_api.canales.modelos import ResponsableDeCanal as Responsable

LIMITE = 100

# Los perfiles que tienen la pantalla (matriz.py). Cualquier otro caso bloquea el canal.
ACTIVO = "{m}.estado = 'activa' AND {m}.perfil IN ('encargado', 'vendedor')"
PERSONAS = (
    f"c.titular_id, pt.nombre AS titular, {ACTIVO.format(m='mt')} AS titular_activo,"
    f" c.suplente_id, ps.nombre AS suplente, {ACTIVO.format(m='ms')} AS suplente_activo"
)
CON_PERSONAS = (
    " JOIN membresia mt ON mt.agencia_id = c.agencia_id AND mt.id = c.titular_id"
    " JOIN persona pt ON pt.id = mt.persona_id"
    " JOIN membresia ms ON ms.agencia_id = c.agencia_id AND ms.id = c.suplente_id"
    " JOIN persona ps ON ps.id = ms.persona_id"
)
CANALES = (
    f"SELECT c.id, c.numero, c.nombre, c.plazo_horas, c.version, {PERSONAS}"  # noqa: S608
    f" FROM canal c{CON_PERSONAS} WHERE c.agencia_id = :agencia"
)
BAJAS = (
    "SELECT o.id AS oferta_id, o.referencia, r.titulo, o.visibilidad, o.disponibilidad,"  # noqa: S608
    f" c.id AS canal_id, coalesce(b.canal, c.nombre) AS canal, {PERSONAS},"
    " o.no_se_ofrece_desde AS desde,"
    " o.no_se_ofrece_desde + make_interval(hours => c.plazo_horas) AS vence_en,"
    " o.no_se_ofrece_desde + make_interval(hours => c.plazo_horas) <= now() AS cumplido,"
    " b.id AS baja, b.resultado, b.constancia, b.creado_en AS confirmada_en,"
    " pb.nombre AS confirmada_por, count(*) OVER () AS total"
    " FROM oferta o"
    " JOIN canal c ON c.agencia_id = o.agencia_id AND c.creado_en <= o.no_se_ofrece_desde"
    f"{CON_PERSONAS}"
    " LEFT JOIN revision r ON r.agencia_id = o.agencia_id AND r.id = o.revision_publica_id"
    " LEFT JOIN baja_canal b ON b.agencia_id = o.agencia_id AND b.oferta_id = o.id"
    " AND b.canal_id = c.id AND b.desde = o.no_se_ofrece_desde"
    " LEFT JOIN membresia mb ON mb.agencia_id = b.agencia_id AND mb.id = b.actor_id"
    " LEFT JOIN persona pb ON pb.id = mb.persona_id"
    " WHERE o.agencia_id = :agencia AND o.no_se_ofrece_desde IS NOT NULL"
)
PENDIENTES = text(f"{BAJAS} AND b.id IS NULL ORDER BY vence_en, o.referencia, c.numero LIMIT :n")
DE_OFERTA = text(f"{BAJAS} AND o.id = :oferta ORDER BY c.numero")
CONFIRMADA = text(f"{BAJAS} AND b.id = :baja")

COPIADOS = (
    "oferta_id",
    "referencia",
    "titulo",
    "visibilidad",
    "disponibilidad",
    "canal_id",
    "canal",
    "desde",
    "vence_en",
    "resultado",
    "constancia",
    "confirmada_por",
    "confirmada_en",
)


def _responsables(fila: RowMapping) -> dict[str, Responsable]:
    return {
        cual: Responsable(
            membresia_id=fila[f"{cual}_id"], nombre=fila[cual], activo=fila[f"{cual}_activo"]
        )
        for cual in ("titular", "suplente")
    }


def _canal(fila: RowMapping) -> Canal:
    return Canal(
        **{k: fila[k] for k in ("id", "numero", "nombre", "plazo_horas", "version")},
        **_responsables(fila),
        listo=fila["titular_activo"] and fila["suplente_activo"],
    )


def _baja(fila: RowMapping, acceso: Acceso) -> BajaDeCanal:
    confirmada = fila["baja"] is not None
    return BajaDeCanal(
        **{k: fila[k] for k in COPIADOS},
        **_responsables(fila),
        estado="confirmada" if confirmada else "vencida" if fila["cumplido"] else "pendiente",
        puede_confirmar=not confirmada
        and fila["titular_activo"]
        and fila["suplente_activo"]
        and acceso.membresia in (fila["titular_id"], fila["suplente_id"]),
    )


def leer_canal(conexion: Connection, agencia: UUID, canal: UUID) -> Canal:
    fila = (
        conexion.execute(text(f"{CANALES} AND c.id = :id"), {"agencia": agencia, "id": canal})
        .mappings()
        .one_or_none()
    )
    if fila is None:
        raise HTTPException(404)
    return _canal(fila)


def leer_canales(conexion: Connection, acceso: Acceso) -> Canales:
    valores: dict[str, Any] = {"agencia": acceso.agencia}
    canales = conexion.execute(text(f"{CANALES} ORDER BY c.numero"), valores).mappings().all()
    bajas = conexion.execute(PENDIENTES, {**valores, "n": LIMITE}).mappings().all()
    return Canales(
        canales=[_canal(f) for f in canales],
        bajas=[_baja(f, acceso) for f in bajas],
        total_de_bajas=bajas[0]["total"] if bajas else 0,
    )


def leer_bajas(conexion: Connection, acceso: Acceso, oferta: UUID) -> BajasDeOferta:
    valores = {"agencia": acceso.agencia, "oferta": oferta}
    existe = text("SELECT 1 FROM oferta WHERE agencia_id = :agencia AND id = :oferta")
    if conexion.scalar(existe, valores) is None:
        raise HTTPException(404)
    filas = conexion.execute(DE_OFERTA, valores).mappings()
    return BajasDeOferta(items=[_baja(f, acceso) for f in filas])


def leer_confirmada(conexion: Connection, acceso: Acceso, baja: UUID) -> BajaDeCanal:
    fila = (
        conexion.execute(CONFIRMADA, {"agencia": acceso.agencia, "baja": baja})
        .mappings()
        .one_or_none()
    )
    # Se repitió el pedido cuando la oferta ya había vuelto a ofrecerse: esa baja no está vigente.
    if fila is None:
        raise HTTPException(409)
    return _baja(fila, acceso)
