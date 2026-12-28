"""Lo que entra y sale de E05_01 a E05_08, igual a los esquemas del contrato."""

from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import AfterValidator, AwareDatetime, Field, StrictBool, StringConstraints

from inmorural_api.ofertas.modelos import Modelo, Operacion, Pedido, Slug, Texto

ImporteVenta = Annotated[
    str, StringConstraints(pattern=r"^(?!0\.00\z)(0|[1-9][0-9]{0,8})\.[0-9]{2}\z")
]


def _si(confirmado: bool) -> bool:
    if not confirmado:
        raise ValueError("falta confirmar")
    return confirmado


class Reservar(Pedido):
    # `Literal[True]` admitiría también el número 1.
    confirmado: Annotated[StrictBool, AfterValidator(_si)]


class Motivo(Pedido):
    motivo: Texto


class Venta(Pedido):
    tipo: Literal["venta"]
    fecha: AwareDatetime
    importe_usd: ImporteVenta | None = None


class Alquiler(Pedido):
    tipo: Literal["alquiler"]
    fecha: AwareDatetime


Cerrar = Annotated[Venta | Alquiler, Field(discriminator="tipo")]


class ImportePrivado(Pedido):
    importe_usd: ImporteVenta
    motivo: Texto


class Reoferta(Pedido):
    referencia: Slug
    operacion: Operacion


class Reserva(Modelo):
    id: UUID
    oferta_id: UUID
    estado: Literal["activa", "liberada", "consumida"]
    responsable_id: UUID
    creado_en: datetime
    version_oferta: int
    final_en: datetime | None = None


class Cierre(Modelo):
    """El cierre como lo ven encargado y vendedor: dice si falta el importe, nunca cuánto es."""

    id: UUID
    oferta_id: UUID
    reserva_id: UUID | None = None
    tipo: Operacion
    fecha: datetime
    actor_id: UUID
    importe_pendiente: bool
    version: int
    version_oferta: int


class Historial(Modelo):
    oferta_id: UUID
    version: int
    reservas: list[Reserva]
    cierre: Cierre | None = None


class ValorHistorico(Modelo):
    importe_usd: ImporteVenta
    motivo: Texto
    numero: int
    fecha: datetime
    actor_id: UUID


class DetallePrivado(Modelo):
    cierre_id: UUID
    version: int
    historial: list[ValorHistorico]
