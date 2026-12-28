"""Lo que se recibe y se devuelve de una inmobiliaria y de su equipo."""

from typing import Annotated, Literal
from uuid import UUID

from pydantic import BeforeValidator

from inmorural_api.auth.acceso_temporal import Acceso
from inmorural_api.auth.matriz import Perfil
from inmorural_api.tipos import (
    Correo,
    Direccion,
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


def _sin_nulo(valor: object) -> object:
    if valor is None:
        raise ValueError("Un dato opcional se omite")
    return valor


# El contrato admite que falte, no que venga nulo.
SinNulo = BeforeValidator(_sin_nulo)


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


class CambiarAgencia(Modelo):
    nombre: Nombre
    whatsapp: Telefono
    correo: Correo
    zona_horaria: str
    provincia_id: ProvinciaId
    localidad_id: LocalidadId
    # Si faltan, se borra lo que había.
    matricula: Annotated[Matricula | None, SinNulo] = None
    direccion: Annotated[Direccion | None, SinNulo] = None


class Miembro(Modelo):
    id: UUID
    persona_id: UUID
    nombre: str
    perfil: Perfil
    estado: EstadoDeMiembro
    version: int
    # Solo la ve el encargado, y solo si falta cambiarla.
    clave_temporal: EstadoClaveTemporal | None = None


class PaginaMiembro(Modelo):
    items: list[Miembro]
    siguiente: str | None = None


class SumarMiembro(Modelo):
    nombre: Nombre
    correo: Correo
    perfil: Perfil


class MiembroSumado(Modelo):
    miembro: Miembro
    acceso: Acceso


class CambiarMiembro(Modelo):
    accion: Accion
    # Va solo, y siempre, con la acción «perfil».
    perfil: Annotated[Perfil | None, SinNulo] = None
    motivo: Texto
