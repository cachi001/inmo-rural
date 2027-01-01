"""Lo que entra y sale de E02_10, E02_11, E02_12 y E02_14, igual a los esquemas del contrato."""

from datetime import datetime
from typing import Annotated, Literal, Self
from uuid import UUID

from pydantic import Field, StringConstraints, model_validator

from inmorural_api.ofertas.modelos import (
    Area,
    Importe,
    Modelo,
    Operacion,
    Pedido,
    Precio,
    Texto,
)
from inmorural_api.ubicacion.modelos import GeografiaPublica

AccionDeRevision = Literal["pedir_difusion", "enviar", "aprobar", "rechazar", "reemplazar_borrador"]
AccionEditorial = Literal[
    "enviar", "publicar", "rechazar", "ocultar", "mostrar", "retirar", "proteger_ubicacion"
]
URL = Annotated[str, StringConstraints(pattern=r"^https://")]


class Ficha(Modelo):
    """Cómo se vería la oferta publicada, con sus fotos en orden y la portada primero."""

    referencia: str
    agencia: str
    contacto: str
    whatsapp: str | None = None
    correo: str | None = None
    url: URL
    operacion: Operacion
    tipo: Literal["campo", "casa", "lote"]
    titulo: str
    zona: str
    precio: Precio
    total: Importe | None = None
    ofrecida_m2: Area | None = None
    terreno_m2: Area | None = None
    cubierta_m2: Area | None = None
    financiacion: str | None = None
    descripcion: str | None = None
    destacados: list[str] | None = None
    uso_actual: str | None = None
    acceso: str | None = None
    agua: str | None = None
    mejoras: str | None = None
    imagenes: list[URL]
    ubicacion: GeografiaPublica | None = None
    estado: Literal["disponible"]


class VistaPrevia(Modelo):
    revision_id: UUID
    version_oferta: int
    faltantes: list[str]
    ficha: Ficha | None = None

    @model_validator(mode="after")
    def ficha_sin_faltantes(self) -> Self:
        if bool(self.faltantes) == (self.ficha is not None):
            raise ValueError("con faltantes no hay ficha, y sin faltantes la hay")
        return self


class DecidirRevision(Pedido):
    revision_id: UUID
    accion: AccionDeRevision
    motivo: Texto | None = None

    @model_validator(mode="after")
    def motivo_cuando_hace_falta(self) -> Self:
        if self.accion in ("rechazar", "reemplazar_borrador") and self.motivo is None:
            raise ValueError("rechazar y reemplazar piden motivo")
        return self


class ReciboRelevo(Modelo):
    accion: Literal["reemplazar_borrador"]
    oferta_id: UUID
    revision_reemplazada_id: UUID
    revision_trabajo_id: UUID
    version_resultado: int


class EventoEditorial(Modelo):
    revision_id: UUID
    accion: AccionEditorial
    actor_id: UUID
    fecha: datetime
    motivo: str | None = None
    version_resultado: int


class PaginaEventoEditorial(Modelo):
    items: Annotated[list[EventoEditorial], Field(max_length=100)]
    siguiente: str | None = None
