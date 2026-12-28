"""Lo que se recibe y se devuelve de una inmobiliaria y de su equipo."""

from datetime import datetime
from typing import Literal
from uuid import UUID

from inmorural_api.auth.acceso_temporal import Acceso
from inmorural_api.auth.matriz import Perfil
from inmorural_api.tipos import (
    Correo,
    Direccion,
    Entrada,
    EstadoClaveTemporal,
    EstadoDeAgencia,
    LocalidadId,
    Matricula,
    Modelo,
    Nombre,
    ProvinciaId,
    Telefono,
    Texto,
)

Accion = Literal["activar", "suspender", "revocar", "perfil"]
EstadoDeMiembro = Literal["pendiente", "activa", "suspendida", "revocada"]


class Agencia(Modelo):
    id: UUID
    slug: str
    nombre: str
    zona_horaria: str
    estado: EstadoDeAgencia
    version: int
    # Las anteriores a C-14 pueden no tenerlos hasta que se editan.
    provincia_id: str | None = None
    localidad_id: str | None = None
    whatsapp: str | None = None
    correo: str | None = None
    matricula: str | None = None
    direccion: str | None = None


class EstadoPlataforma(Modelo):
    id: UUID
    estado: EstadoDeAgencia
    version: int


class CambiarAgencia(Entrada):
    nombre: Nombre
    whatsapp: Telefono
    correo: Correo
    zona_horaria: str
    provincia_id: ProvinciaId
    localidad_id: LocalidadId
    # Si faltan, se borra lo que había.
    matricula: Matricula | None = None
    direccion: Direccion | None = None


class Miembro(Modelo):
    id: UUID
    persona_id: UUID
    nombre: str
    perfil: Perfil
    estado: EstadoDeMiembro
    version: int
    # Solo la ve el encargado, y solo si falta cambiarla.
    clave_temporal: EstadoClaveTemporal | None = None
    clave_vence_en: datetime | None = None


class PaginaMiembro(Modelo):
    items: list[Miembro]
    siguiente: str | None = None


class SumarMiembro(Entrada):
    nombre: Nombre
    correo: Correo
    perfil: Perfil


class MiembroSumado(Modelo):
    miembro: Miembro
    acceso: Acceso


class CambiarMiembro(Entrada):
    accion: Accion
    # Va solo, y siempre, con la acción «perfil».
    perfil: Perfil | None = None
    motivo: Texto
