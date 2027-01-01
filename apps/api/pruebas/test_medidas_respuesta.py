"""P08. Los importes y las áreas tienen reglas de precisión diferentes."""

from decimal import Decimal

import pytest
from test_texto_respuesta import URL, campo

from inmorural_api.respuesta.texto import armar, numero


@pytest.mark.parametrize(
    ("tipo", "metros", "esperado"),
    [
        ("campo", "361000.0000", "36,1 ha"),
        ("campo", "361234.0000", "36,1234 ha"),
        ("campo", "50.0000", "0,005 ha"),
        ("campo", "12345.0000", "1,2345 ha"),
        ("campo", "1.0000", "0,0001 ha"),
        ("campo", "0.0001", "0,00000001 ha"),
        ("campo", "99999999999999.9999", "9.999.999.999,99999999 ha"),
        ("lote", "1234.5678", "1.234,5678 m²"),
        ("casa", "88.0001", "88,0001 m² cubiertos"),
    ],
)
def test_medida_exacta_y_precio_independiente(tipo: str, metros: str, esperado: str) -> None:
    por_ha = tipo == "campo"
    dato = campo(
        tipo=tipo,
        ofrecida_m2=Decimal(metros) if tipo != "casa" else Decimal("800.0000"),
        cubierta_m2=Decimal(metros) if tipo == "casa" else None,
        base="ha" if por_ha else "total",
        importe=Decimal("2500.50"),
    )
    sufijo = " por ha" if por_ha else ""
    assert f" · {esperado} · USD 2.500,5{sufijo}." in armar(dato, URL)
    assert numero(Decimal("2500.556")) == "2.500,56"
