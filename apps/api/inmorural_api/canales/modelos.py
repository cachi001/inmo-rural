"""Lo que entra y sale de E09_02, E09_04, E09_05 y E09_06, igual a los esquemas del contrato."""

from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AwareDatetime, Field

from inmorural_api.ofertas.modelos import Disponibilidad, Modelo, Pedido, Texto
from inmorural_api.tipos import Nombre

Resultado = Literal["retirada", "no_publicada"]
Plazo = Annotated[int, Field(ge=1, le=168, strict=True)]


class ResponsableDeCanal(Modelo):
    membresia_id: UUID
    nombre: str
    activo: bool


class Canal(Modelo):
    id: UUID
    numero: int
    nombre: str
    titular: ResponsableDeCanal
    suplente: ResponsableDeCanal
    plazo_horas: int
    listo: bool
    version: int


class GuardarCanal(Pedido):
    nombre: Nombre
    titular_id: UUID
    suplente_id: UUID
    plazo_horas: Plazo


class BajaDeCanal(Modelo):
    oferta_id: UUID
    referencia: str
    titulo: str | None = None
    visibilidad: Literal["publicada", "oculta", "retirada"]
    disponibilidad: Disponibilidad
    canal_id: UUID
    canal: str
    titular: ResponsableDeCanal
    suplente: ResponsableDeCanal
    desde: datetime
    vence_en: datetime
    estado: Literal["pendiente", "vencida", "confirmada"]
    puede_confirmar: bool
    resultado: Resultado | None = None
    constancia: str | None = None
    confirmada_por: str | None = None
    confirmada_en: datetime | None = None


class Canales(Modelo):
    canales: list[Canal]
    bajas: list[BajaDeCanal]
    total_de_bajas: int


class BajasDeOferta(Modelo):
    items: list[BajaDeCanal]


class ConfirmarBaja(Pedido):
    canal_id: UUID
    desde: AwareDatetime
    resultado: Resultado
    constancia: Texto
