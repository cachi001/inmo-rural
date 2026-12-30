"""Lo que sale de E04_02, igual a los esquemas `VistaPublica`, `Ficha` y `Antecedente`."""

from typing import Literal

from inmorural_api.lotes.modelos import Contorno
from inmorural_api.ofertas.modelos import Area, Importe, Modelo, Precio, Slug, Texto
from inmorural_api.revision.modelos import Ficha
from inmorural_api.ubicacion.modelos import Aproximada, Punto


class Antecedente(Modelo):
    """Una oferta reservada o cerrada: solo la referencia y un aviso, sin datos comerciales."""

    referencia: Slug
    estado: Literal["reservada", "vendida", "alquilada"]
    mensaje: Texto


VistaPublica = Ficha | Antecedente


class LoteDeRecorrido(Modelo):
    """Un lote del loteo. Precio y superficie, solo si está disponible."""

    referencia: Slug
    numero: str
    estado: Literal["disponible", "reservada", "vendida", "alquilada"]
    precio: Precio | None = None
    total: Importe | None = None
    ofrecida_m2: Area | None = None
    punto: Punto | None = None
    contorno: Contorno | None = None


class Recorrido(Modelo):
    """Lo que dibuja el recorrido 3D. El contorno, solo de una exacta con permiso vigente."""

    referencia: Slug
    agencia: str
    titulo: str
    zona: str
    tipo: Literal["campo", "casa", "lote"]
    precio: Precio
    total: Importe | None = None
    ofrecida_m2: Area | None = None
    cubierta_m2: Area | None = None
    precision: Aproximada | Literal["exacta"]
    punto: Punto
    contorno: Contorno | None = None
    # Vacía si la propiedad no es parte de un loteo o si su ubicación es aproximada.
    lotes: list[LoteDeRecorrido]
