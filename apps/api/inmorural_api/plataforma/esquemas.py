"""Lo que entra y sale de las operaciones de plataforma. Los nombres son los del contrato."""

from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import Field

from inmorural_api.auth.acceso_temporal import Acceso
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
    Slug,
    Telefono,
    Texto,
)

EstadoDeSolicitud = Literal["pendiente", "aprobada", "rechazada"]
Cursor = Annotated[str, Field(min_length=1, max_length=150)]
ZONA_HORARIA = "America/Argentina/Buenos_Aires"
# El primer tramo de cada página propia: una agencia con ese identificador quedaría tapada.
# La web tiene la misma lista en `publico/disponible.ts`.
RESERVADOS = frozenset(
    {
        "administracion",
        "api",
        "ingresar",
        "lugares",
        "nosotros",
        "panel",
        "propiedades",
        "registrar",
        "salud",
        "sumar",
    }
)


class DatosEncargado(Entrada):
    nombre: Nombre
    correo: Correo


class SolicitarAlta(Entrada):
    nombre: Nombre
    slug: Slug
    provincia_id: ProvinciaId
    localidad_id: LocalidadId
    whatsapp: Telefono
    correo: Correo
    matricula: Matricula | None = None
    encargado: DatosEncargado


class SolicitudRecibida(Modelo):
    estado: Literal["recibida"] = "recibida"


class AltaAgencia(SolicitarAlta):
    id: UUID
    direccion: Direccion | None = None
    zona_horaria: Annotated[str, Field(min_length=1, max_length=80)] = ZONA_HORARIA


class ResolverSolicitud(Entrada):
    decision: Literal["aprobar", "rechazar"]
    agencia_id: UUID | None = None
    slug: Slug | None = None
    motivo: Texto | None = None


class CambiarEstado(Entrada):
    estado: EstadoDeAgencia
    motivo: Texto


class Pagina(Entrada):
    cursor: Cursor | None = None
    limite: Annotated[int, Field(ge=1, le=100)] = 25


class FiltroDeSolicitudes(Pagina):
    estado: EstadoDeSolicitud | None = None


class FiltroDeAgencias(Pagina):
    estado: EstadoDeAgencia | None = None


class Encargado(Modelo):
    nombre: str
    correo: str


class Solicitud(Modelo):
    id: UUID
    estado: EstadoDeSolicitud
    version: int
    nombre: str
    slug: str
    provincia_id: str
    localidad_id: str
    whatsapp: str
    correo: str
    matricula: str | None
    encargado: Encargado
    creada_en: datetime
    resuelta_en: datetime | None
    resuelta_por: str | None
    motivo: str | None
    agencia_id: UUID | None


class AgenciaAdministrada(Modelo):
    id: UUID
    slug: str
    nombre: str
    estado: EstadoDeAgencia
    version: int
    acceso_inicial: EstadoClaveTemporal | None
    provincia_id: str | None
    localidad_id: str | None
    whatsapp: str | None
    correo: str | None
    encargado: str | None
    motivo: str | None


class PaginaSolicitud(Modelo):
    items: list[Solicitud]
    siguiente: str | None = None


class PaginaAgenciaAdministrada(Modelo):
    items: list[AgenciaAdministrada]
    siguiente: str | None = None


class AltaRealizada(Modelo):
    agencia: AgenciaAdministrada
    acceso: Acceso


class SolicitudResuelta(Modelo):
    solicitud: Solicitud
    agencia: AgenciaAdministrada | None = None
    acceso: Acceso | None = None


class EstadoPlataforma(Modelo):
    id: UUID
    estado: EstadoDeAgencia
    version: int
