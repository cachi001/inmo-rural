"""Lo que entra y sale de E03_03, igual a los esquemas del contrato."""

from typing import Annotated, Literal, Self

from pydantic import Field, StrictBool, model_validator

from inmorural_api.ofertas.modelos import Pedido

Longitud = Annotated[float, Field(strict=True, ge=-180, le=180)]
Latitud = Annotated[float, Field(strict=True, ge=-90, le=90)]
Anillo = Annotated[list[tuple[Longitud, Latitud]], Field(min_length=4)]
Poligono = Annotated[list[Anillo], Field(min_length=1)]


class Contorno(Pedido):
    type: Literal["MultiPolygon"]
    coordinates: Annotated[list[Poligono], Field(min_length=1)]

    @model_validator(mode="after")
    def anillos_cerrados(self) -> Self:
        if any(anillo[0] != anillo[-1] for partes in self.coordinates for anillo in partes):
            raise ValueError("cada anillo termina donde empieza")
        return self

    def vertices(self) -> int:
        return sum(len(anillo) for partes in self.coordinates for anillo in partes)


class Parcela(Pedido):
    contorno: Contorno | None = None
    fuente: Literal["manual", "arba"] | None = None
    confirmar_fraccion: StrictBool

    @model_validator(mode="after")
    def contorno_con_fuente(self) -> Self:
        if (self.contorno is None) != (self.fuente is None):
            raise ValueError("contorno y fuente van juntos")
        return self
