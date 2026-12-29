"""El texto de la respuesta copiable (C-09), sin base de datos."""

from decimal import Decimal

from inmorural_api.respuesta.texto import Publicado, armar, numero

URL = "https://inmorural.localhost/ensayo/la-014"


def campo(**cambios: object) -> Publicado:
    datos: dict[str, object] = {
        "titulo": "Campo La Aurora",
        "referencia": "la-014",
        "zona": "Pergamino",
        "operacion": "venta",
        "tipo": "campo",
        "precio_tipo": "informado",
        "importe": Decimal("7800.00"),
        "moneda": "USD",
        "base": "ha",
        "ofrecida_m2": Decimal("361000.0000"),
        "cubierta_m2": None,
    }
    return Publicado(**(datos | cambios))  # type: ignore[arg-type]


def test_formato_fijo_sin_saludo() -> None:
    assert armar(campo(), URL) == (
        "Campo La Aurora (ref. la-014), en Pergamino.\n"
        "En venta, disponible · 36,1 ha · USD 7.800 por ha.\n"
        f"Fotos y ubicación: {URL}"
    )


def test_un_alquiler_no_se_lee_como_venta() -> None:
    alquiler = armar(campo(operacion="alquiler", base="total", importe=Decimal("900000")), URL)
    assert "En alquiler, disponible · 36,1 ha · USD 900.000." in alquiler
    assert "venta" not in alquiler


def test_precio_total_y_a_consultar() -> None:
    total = armar(campo(base="total", importe=Decimal("1250000.50")), URL)
    assert "USD 1.250.000,5." in total
    consultar = armar(campo(precio_tipo="consultar", importe=None, moneda=None, base=None), URL)
    assert "36,1 ha · Precio a consultar." in consultar


def test_casa_y_lote() -> None:
    casa = campo(tipo="casa", ofrecida_m2=None, cubierta_m2=Decimal("120.0000"), base="total")
    assert "120 m² cubiertos · USD 7.800." in armar(casa, URL)
    lote = campo(tipo="lote", ofrecida_m2=Decimal("450.5000"), base="total")
    assert "450,5 m² · USD 7.800." in armar(lote, URL)


def test_numero() -> None:
    assert numero(Decimal("1234567.891")) == "1.234.567,89"
    assert numero(Decimal("0.50")) == "0,5"
