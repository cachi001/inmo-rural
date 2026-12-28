"""La sesión propia (E01_01)."""

from uuid import UUID

from fastapi import APIRouter, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import text

from inmorural_api.auth.dependencias import ES_ADMINISTRADOR, Persona
from inmorural_api.auth.matriz import Perfil
from inmorural_api.db.grupos import Lectura

router = APIRouter(tags=["E01"])

# Sin agencia fijada, la base ya limita a lo propio y activo; se repite acá a propósito.
ACCESOS = text(
    "SELECT a.id AS agencia_id, a.slug, a.nombre, m.id AS membresia_id, m.perfil"
    " FROM membresia m JOIN agencia a ON a.id = m.agencia_id"
    " WHERE m.persona_id = :persona AND m.estado = 'activa' AND a.estado = 'activa'"
    " ORDER BY a.nombre, a.id"
)


class MiAcceso(BaseModel):
    model_config = ConfigDict(extra="forbid")

    agencia_id: UUID
    slug: str = Field(min_length=1, max_length=40, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    nombre: str = Field(min_length=1, max_length=80)
    membresia_id: UUID
    perfil: Perfil


class Sesion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    persona_id: UUID
    es_administrador: bool
    accesos: list[MiAcceso]


@router.get("/me", operation_id="E01_01")
def mi_sesion(persona: Persona, lectura: Lectura, response: Response) -> Sesion:
    with lectura.transaccion(persona=persona) as conexion:
        filas = conexion.execute(ACCESOS, {"persona": persona}).mappings().all()
        administra = bool(conexion.scalar(ES_ADMINISTRADOR, {"persona": persona}))
    response.headers["Cache-Control"] = "no-store"
    accesos = [MiAcceso.model_validate(dict(f)) for f in filas]
    return Sesion(persona_id=persona, es_administrador=administra, accesos=accesos)
