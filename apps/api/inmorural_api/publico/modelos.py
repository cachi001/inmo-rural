"""Lo que sale de E04_02, igual a los esquemas `VistaPublica`, `Ficha` y `Antecedente`."""

from typing import Literal

from inmorural_api.ofertas.modelos import Modelo, Slug, Texto
from inmorural_api.revision.modelos import Ficha


class Antecedente(Modelo):
    """Una oferta reservada o cerrada: solo la referencia y un aviso, sin datos comerciales."""

    referencia: Slug
    estado: Literal["reservada", "vendida", "alquilada"]
    mensaje: Texto


VistaPublica = Ficha | Antecedente
