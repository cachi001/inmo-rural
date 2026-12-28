"""Consultas y cambios del equipo de una inmobiliaria.

Todas las funciones reciben una transacción con la agencia y la persona ya fijadas.
"""

from typing import Any
from uuid import UUID, uuid4

from fastapi import HTTPException
from fastapi.exceptions import RequestValidationError
from sqlalchemy import Connection, Row, text

from inmorural_api.agencias.modelos import Accion, CambiarMiembro, EstadoDeMiembro, Miembro
from inmorural_api.auth.dependencias import PERSONA, Acceso
from inmorural_api.auth.matriz import Perfil

# Desde qué estados se admite cada acción y en cuál termina. Revocada es definitiva.
TRANSICIONES: dict[Accion, tuple[frozenset[str], EstadoDeMiembro]] = {
    "activar": (frozenset({"pendiente", "suspendida"}), "activa"),
    "suspender": (frozenset({"activa"}), "suspendida"),
    "revocar": (frozenset({"pendiente", "activa", "suspendida"}), "revocada"),
    "perfil": (frozenset({"activa"}), "activa"),
}

# El acceso temporal que emitió otra inmobiliaria no se muestra.
_MIEMBROS = (
    "SELECT m.id, m.persona_id, p.nombre, m.perfil, m.estado, m.version,"
    " CASE WHEN t.vence_en > now() THEN 'vigente' WHEN t.vence_en IS NOT NULL THEN 'vencida' END"
    " AS clave_temporal, t.vence_en AS clave_vence_en"
    " FROM membresia m JOIN persona p ON p.id = m.persona_id"
    " LEFT JOIN acceso_temporal t ON t.persona_id = m.persona_id"
    " AND t.agencia_id = m.agencia_id AND :ve_claves"
    " WHERE m.agencia_id = :agencia"
)
MIEMBRO = text(f"{_MIEMBROS} AND m.id = :miembro")
_DESDE = (
    " AND m.estado <> 'revocada' AND (CAST(:desde AS uuid) IS NULL"
    " OR (m.creado_en, m.id) > (SELECT d.creado_en, d.id FROM membresia d"
    " WHERE d.agencia_id = :agencia AND d.id = :desde))"
    " ORDER BY m.creado_en, m.id LIMIT :limite"
)
PAGINA = text(_MIEMBROS + _DESDE)
EXISTE = text("SELECT 1 FROM membresia WHERE agencia_id = :agencia AND id = :miembro")
SUJETO = text(
    "SELECT m.persona_id, m.estado, m.version, p.sujeto"
    " FROM membresia m JOIN persona p ON p.id = m.persona_id"
    " WHERE m.agencia_id = :agencia AND m.id = :miembro"
)
TOMAR = text("SELECT estado, version FROM agencia WHERE id = :agencia FOR UPDATE")
SIGUE_A_CARGO = text(
    "SELECT 1 FROM membresia WHERE agencia_id = :agencia AND id = :miembro"
    " AND estado = 'activa' AND perfil = 'encargado'"
)
OTRO_ENCARGADO = text(
    "SELECT 1 FROM membresia WHERE agencia_id = :agencia AND id <> :miembro"
    " AND estado = 'activa' AND perfil = 'encargado' LIMIT 1"
)
CAMBIAR = text(
    "UPDATE membresia SET perfil = :perfil, estado = :estado, motivo = :motivo,"
    " cambio_en = now(), cambio_por = :por, version = version + 1"
    " WHERE agencia_id = :agencia AND id = :miembro RETURNING version"
)
YA_ESTA = text(
    "SELECT 1 FROM membresia"
    " WHERE agencia_id = :agencia AND persona_id = :persona AND estado <> 'revocada'"
)
VINCULAR = text(
    "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
    " VALUES (:agencia, :id, :persona, :perfil, 'activa', :por) ON CONFLICT DO NOTHING"
)


def dato_invalido(campo: str, origen: str = "body") -> RequestValidationError:
    """400 que nombra el campo, sin repetir su valor."""
    return RequestValidationError([{"loc": (origen, campo), "type": "value_error", "msg": ""}])


def tomar_agencia(conexion: Connection, acceso: Acceso) -> int:
    """Pone en fila los cambios de una inmobiliaria activa. Devuelve su versión."""
    agencia = conexion.execute(TOMAR, {"agencia": acceso.agencia}).one()
    if agencia.estado != "activa":
        raise HTTPException(403)
    version: int = agencia.version
    return version


def exigir_a_cargo(conexion: Connection, acceso: Acceso) -> None:
    """403 si otro encargado le quitó el puesto mientras se atendía el pedido."""
    datos = {"agencia": acceso.agencia, "miembro": acceso.membresia}
    if conexion.scalar(SIGUE_A_CARGO, datos) is None:
        raise HTTPException(403)


def miembro(conexion: Connection, acceso: Acceso, id_: UUID) -> Miembro:
    datos = {"agencia": acceso.agencia, "miembro": id_, "ve_claves": _ve_claves(acceso)}
    fila = conexion.execute(MIEMBRO, datos).one_or_none()
    # Igual para uno ajeno que para uno que no existe.
    if fila is None:
        raise HTTPException(404)
    return _miembro(fila)


def pagina(
    conexion: Connection, acceso: Acceso, desde: UUID | None, limite: int
) -> tuple[list[Miembro], UUID | None]:
    """Quienes están en el equipo, por antigüedad, y el cursor si hay más."""
    datos = {"agencia": acceso.agencia, "ve_claves": _ve_claves(acceso)}
    if desde is not None and conexion.scalar(EXISTE, datos | {"miembro": desde}) is None:
        raise dato_invalido("cursor", "query")
    filas = conexion.execute(PAGINA, datos | {"desde": desde, "limite": limite + 1}).all()
    miembros = [_miembro(fila) for fila in filas[:limite]]
    return miembros, miembros[-1].id if len(filas) > limite else None


def cambiar(
    conexion: Connection, acceso: Acceso, id_: UUID, pedido: CambiarMiembro, version: int
) -> int:
    """Necesita la agencia tomada. Devuelve la versión nueva."""
    actual = miembro(conexion, acceso, id_)
    desde, estado = TRANSICIONES[pedido.accion]
    if actual.version != version or actual.estado not in desde:
        raise HTTPException(409)
    perfil = pedido.perfil or actual.perfil
    datos = {"agencia": acceso.agencia, "miembro": id_}
    era_encargado = (actual.perfil, actual.estado) == ("encargado", "activa")
    if (
        era_encargado
        and (perfil, estado) != ("encargado", "activa")
        and conexion.scalar(OTRO_ENCARGADO, datos) is None
    ):
        raise HTTPException(422)
    exigir_a_cargo(conexion, acceso)
    nueva: int = conexion.execute(
        CAMBIAR,
        datos
        | {"perfil": perfil, "estado": estado, "motivo": pedido.motivo, "por": acceso.persona},
    ).scalar_one()
    return nueva


def ya_esta(conexion: Connection, acceso: Acceso, emisor: str, sujeto: str) -> bool:
    persona = conexion.scalar(PERSONA, {"emisor": emisor, "sujeto": sujeto})
    datos = {"agencia": acceso.agencia, "persona": persona}
    return persona is not None and conexion.scalar(YA_ESTA, datos) is not None


def vincular(conexion: Connection, acceso: Acceso, persona: UUID, perfil: Perfil) -> UUID:
    id_ = uuid4()
    datos = {
        "agencia": acceso.agencia,
        "id": id_,
        "persona": persona,
        "perfil": perfil,
        "por": acceso.persona,
    }
    # El índice único impide dos vínculos vigentes de la misma persona.
    if conexion.execute(VINCULAR, datos).rowcount == 0:
        raise HTTPException(409)
    return id_


def _ve_claves(acceso: Acceso) -> bool:
    return acceso.perfil == "encargado"


def _miembro(fila: Row[Any]) -> Miembro:
    return Miembro.model_validate(dict(fila._mapping))
