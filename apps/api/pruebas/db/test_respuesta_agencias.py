"""P05. Misma referencia en dos carteras. Una reserva no debe invalidar la otra."""

import pytest
from test_respuesta import (  # noqa: F401
    Sesion,
    app,
    cliente,
    encargada,
    otra,
    preparada,
    publicar,
    reservar_desde_otra,
    sin_contenido,
    vendedor,
)

pytestmark = pytest.mark.integracion


def test_misma_referencia_y_reserva_aislada(
    vendedor: Sesion,  # noqa: F811
    encargada: Sesion,  # noqa: F811
    otra: Sesion,  # noqa: F811
) -> None:
    a, va = publicar(vendedor, encargada, "ca-014")
    b, vb = publicar(otra, otra, "ca-014")
    assert a != b
    primera = preparada(vendedor, a, va)
    segunda = preparada(otra, b, vb)
    assert primera["url"] != segunda["url"]
    assert vendedor.preparacion(segunda["id"]).status_code == 404
    assert otra.preparacion(primera["id"]).status_code == 404
    reservar_desde_otra(vendedor, encargada, a)
    bloqueada = vendedor.salida(primera["id"], "copiar", 1)
    assert bloqueada.status_code == 409
    sin_contenido(bloqueada.json())
    disponible = otra.salida(segunda["id"], "copiar", 1)
    assert disponible.status_code == 200
    assert segunda["url"] in disponible.json()["texto"]
    assert primera["url"] not in disponible.json()["texto"]
