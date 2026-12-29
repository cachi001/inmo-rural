"""Lo que entra y sale de E04_04, E04_05 y E04_06, igual a los esquemas del contrato."""

from datetime import datetime
from typing import Annotated, Literal, Self
from uuid import UUID

from pydantic import Field, StringConstraints, model_validator

from inmorural_api.ofertas.modelos import VERSION_MAXIMA, Modelo, Pedido
from inmorural_api.revision.modelos import URL

V = Annotated[int, Field(ge=1, le=VERSION_MAXIMA)]
TextoComercial = Annotated[
    str, StringConstraints(min_length=1, max_length=2000, pattern=r"[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ]")
]
EstadoDePreparacion = Literal["preparada", "habilitada", "caducada", "cancelada"]


class Preparar(Pedido):
    """Solo oferta y versión comercial: sin destinatario, saludo ni canal."""

    oferta_id: UUID
    version_oferta: V


class Preparacion(Modelo):
    id: UUID
    version: V
    estado: EstadoDePreparacion
    vence_en: datetime
    version_oferta: V
    texto: TextoComercial | None = None
    url: URL | None = None

    @model_validator(mode="after")
    def contenido_solo_vigente(self) -> Self:
        con_contenido = self.estado in ("preparada", "habilitada")
        if con_contenido != (self.texto is not None) or con_contenido != (self.url is not None):
            raise ValueError("solo una preparación vigente lleva texto y url")
        return self


class Salida(Pedido):
    accion: Literal["copiar", "cancelar"]


class Habilitacion(Modelo):
    preparacion_id: UUID
    estado: Literal["habilitada", "cancelada"]
    version: V
    texto: TextoComercial | None = None
    enlace: URL | None = None

    @model_validator(mode="after")
    def contenido_solo_habilitada(self) -> Self:
        habilitada = self.estado == "habilitada"
        if habilitada != (self.texto is not None) or habilitada != (self.enlace is not None):
            raise ValueError("solo una habilitada lleva texto y enlace")
        return self
