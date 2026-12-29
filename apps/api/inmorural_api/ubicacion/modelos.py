"""Lo que entra y sale de E03_01 y E03_02, y lo poco que ve el público."""

from typing import Literal, Self
from uuid import UUID

from pydantic import StrictBool, model_validator

from inmorural_api.lotes.modelos import Latitud, Longitud, Parcela
from inmorural_api.ofertas.modelos import Area, Modelo, Pedido

Aproximada = Literal["cercania", "paraje", "zona", "partido"]


class Punto(Pedido):
    type: Literal["Point"]
    coordinates: tuple[Longitud, Latitud]


class Lugar(Pedido):
    precision: Aproximada | Literal["exacta"]
    punto_privado: Punto | None = None
    punto_publico: Punto | None = None
    entrada: Punto | None = None
    permitir_llegada: StrictBool
    confirmar_entrada: StrictBool

    @model_validator(mode="after")
    def exacta_con_entrada_confirmada(self) -> Self:
        if self.permitir_llegada and self.precision != "exacta":
            raise ValueError("la llegada pide precisión exacta")
        if self.precision == "exacta" and not self.confirmar_entrada:
            raise ValueError("la exacta pide confirmar la entrada")
        if self.confirmar_entrada and self.entrada is None:
            raise ValueError("no hay entrada para confirmar")
        return self


class Ubicacion(Modelo):
    """Para el equipo de la agencia. El área calculada es técnica, nunca la ofrecida."""

    revision_id: UUID
    lugar: Lugar
    parcela: Parcela | None = None
    area_calculada_m2: Area | None = None
    version_oferta: int


class GeografiaPublica(Modelo):
    """Lo único que sale de la agencia. Sin lugar para el punto privado.

    La entrada sale como llegada, solo de una exacta con permiso y con la llegada autorizada.
    """

    precision: Aproximada | Literal["exacta"]
    punto: Punto | None = None
    llegada: Punto | None = None

    @model_validator(mode="after")
    def llegada_solo_exacta(self) -> Self:
        if self.llegada is not None and self.precision != "exacta":
            raise ValueError("la llegada pide precisión exacta")
        return self
