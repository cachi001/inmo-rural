"""Lo que necesita a una persona: tareas en `revision` y fotos a medias (C-20).

Todo pasa dentro de una agencia, con el usuario limitado del trabajador.
"""

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from sqlalchemy import text

from inmorural_comun.almacen import Almacen
from inmorural_comun.base import Grupo
from inmorural_comun.telemetria import registro
from inmorural_worker.cola import MAXIMO_DE_INTENTOS
from inmorural_worker.fotos import huerfanos

EXISTE = text("SELECT EXISTS (SELECT FROM agencia WHERE id = :agencia)")
EN_REVISION = text("""
SELECT id, tipo, recurso_id, comando_id, intentos, creado_en FROM trabajo
WHERE agencia_id = :agencia AND estado = 'revision' ORDER BY creado_en, id
""")
# `intentos` no vuelve a cero: un intento viejo que despierte no puede coincidir con uno nuevo.
REINTENTAR = text("""
UPDATE trabajo SET estado = 'pendiente', tope = intentos + :mas, disponible_en = clock_timestamp()
WHERE agencia_id = :agencia AND id = :id AND estado = 'revision'
RETURNING comando_id, intentos
""")
FALLIDOS = text(
    "SELECT id FROM archivo WHERE agencia_id = :agencia AND estado = 'fallido' ORDER BY id"
)


class AgenciaInexistente(LookupError):
    """No hay una agencia con ese identificador."""


@dataclass(frozen=True)
class EnRevision:
    id: UUID
    tipo: str
    recurso: UUID
    comando: UUID
    intentos: int
    creada: datetime


@dataclass(frozen=True)
class FotosAMedias:
    fallidas: list[UUID]
    huerfanas: list[str]


def en_revision(grupo: Grupo, agencia: UUID) -> list[EnRevision]:
    """Las tareas en revisión de la agencia, de la más antigua a la más nueva."""
    with grupo.transaccion(agencia=agencia) as conexion:
        if not conexion.scalar(EXISTE, {"agencia": agencia}):
            raise AgenciaInexistente
        return [EnRevision(*fila) for fila in conexion.execute(EN_REVISION, {"agencia": agencia})]


def reintentar(grupo: Grupo, agencia: UUID, id: UUID) -> bool:
    """Devuelve la tarea a la cola con intentos nuevos. `False` si no estaba en revisión."""
    valores = {"agencia": agencia, "id": id, "mas": MAXIMO_DE_INTENTOS}
    with grupo.transaccion(agencia=agencia) as conexion:
        fila = conexion.execute(REINTENTAR, valores).one_or_none()
    if fila is None:
        return False
    registro.info(
        "Una persona devolvió una tarea a la cola",
        agencia=agencia,
        comando=fila.comando_id,
        intento=fila.intentos,
    )
    return True


def fotos_a_medias(grupo: Grupo, almacen: Almacen, agencia: UUID) -> FotosAMedias:
    """Archivos `fallido` y objetos sin registro. No borra ni cambia nada."""
    with grupo.transaccion(agencia=agencia) as conexion:
        if not conexion.scalar(EXISTE, {"agencia": agencia}):
            raise AgenciaInexistente
        fallidas = list(conexion.scalars(FALLIDOS, {"agencia": agencia}))
    return FotosAMedias(fallidas, huerfanos(grupo, almacen, agencia))
