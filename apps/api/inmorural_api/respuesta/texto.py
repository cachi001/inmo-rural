"""El texto de una respuesta. Sin base de datos: se prueba solo.

Sin saludo ni destinatario: el contrato dice que el saludo no se transmite (decisión 3 de C-09).
Sale siempre igual de la misma revisión, así que no se guarda.
"""

from dataclasses import dataclass
from decimal import Decimal

from inmorural_api.revision.faltantes import M2_POR_HA

OPERACIONES = {"venta": "En venta", "alquiler": "En alquiler"}


@dataclass(frozen=True)
class Publicado:
    """Lo que el texto toma de la revisión publicada."""

    titulo: str
    referencia: str
    zona: str
    operacion: str
    tipo: str
    precio_tipo: str
    importe: Decimal | None
    moneda: str | None
    base: str | None
    ofrecida_m2: Decimal | None
    cubierta_m2: Decimal | None


def numero(valor: Decimal, decimales: int = 2) -> str:
    """Con punto de miles y coma decimal; sin decimales si son cero."""
    redondeado = round(valor, decimales)
    entero, _, fraccion = f"{redondeado:,.{decimales}f}".partition(".")
    entero = entero.replace(",", ".")
    fraccion = fraccion.rstrip("0")
    return f"{entero},{fraccion}" if fraccion else entero


def superficie(datos: Publicado) -> str | None:
    if datos.tipo == "casa":
        return None if datos.cubierta_m2 is None else f"{numero(datos.cubierta_m2)} m² cubiertos"
    if datos.ofrecida_m2 is None:
        return None
    if datos.tipo == "campo":
        return f"{numero(datos.ofrecida_m2 / M2_POR_HA)} ha"
    return f"{numero(datos.ofrecida_m2)} m²"


def precio(datos: Publicado) -> str:
    if datos.precio_tipo != "informado" or datos.importe is None:
        return "Precio a consultar"
    importe = f"{datos.moneda} {numero(datos.importe)}"
    return f"{importe} por ha" if datos.base == "ha" else importe


def armar(datos: Publicado, url: str) -> str:
    """Tres líneas: qué es y dónde, cómo se ofrece, y el enlace a la ficha."""
    # Solo se prepara y se copia una oferta disponible: el estado no puede ser otro.
    oferta = f"{OPERACIONES[datos.operacion]}, disponible"
    partes = [p for p in (oferta, superficie(datos), precio(datos)) if p]
    # Título, zona y referencia tienen tope: el texto queda muy por debajo de 2.000 caracteres.
    return (
        f"{datos.titulo} (ref. {datos.referencia}), en {datos.zona}.\n"
        f"{' · '.join(partes)}.\n"
        f"Fotos y ubicación: {url}"
    )
