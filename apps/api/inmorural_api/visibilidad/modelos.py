"""Lo que entra en E02_13, igual al esquema `CambioVisibilidad` del contrato."""

from typing import Literal

from inmorural_api.ofertas.modelos import Pedido, Texto

Accion = Literal["ocultar", "mostrar", "proteger_ubicacion", "retirar"]


class CambioVisibilidad(Pedido):
    accion: Accion
    motivo: Texto
