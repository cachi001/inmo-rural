"""Lo que entra y sale de E04_01 y E04_07, igual a los parámetros y a `PaginaFicha` del contrato."""

from typing import Annotated, Literal

from pydantic import Field, StringConstraints

from inmorural_api.ofertas.modelos import Area, Importe, Modelo, Operacion, Tipo
from inmorural_api.revision.modelos import Ficha

NUMERO = r"-?[0-9]{1,3}(\.[0-9]{1,15})?"


class Busqueda(Modelo):
    """Los filtros. Cuáles van juntos se revisa aparte, para poder nombrar el campo."""

    tipo: Tipo | None = None
    operacion: Operacion | None = None
    zona: (
        Annotated[str, StringConstraints(min_length=1, max_length=80, pattern=r"^[^\x00]*\z")]
        | None
    ) = None
    medida: Literal["ofrecida", "terreno", "cubierta"] | None = None
    min_m2: Area | None = None
    max_m2: Area | None = None
    minimo_exclusivo: bool | None = None
    max_total: Importe | None = None
    max_ha: Importe | None = None
    moneda: Literal["USD", "ARS"] | None = None
    # Oeste, sur, este y norte, separados por comas.
    bbox: Annotated[str, StringConstraints(pattern=rf"^{NUMERO}(,{NUMERO}){{3}}\z")] | None = None
    cursor: Annotated[str, StringConstraints(min_length=1, max_length=150)] | None = None
    limite: Annotated[int, Field(ge=1, le=100)] = 25


class PaginaFicha(Modelo):
    items: Annotated[list[Ficha], Field(max_length=100)]
    siguiente: str | None = None
    # Solo con ventana: cuántas cumplen los demás filtros y no tienen zona pública, así que el mapa
    # no las puede mostrar.
    sin_punto: int | None = None
