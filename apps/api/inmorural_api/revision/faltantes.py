"""Qué le falta a una revisión para publicarse. Sin base de datos: se prueba sola.

RN08 decide las medidas por tipo. Lo demás son controles propios de la publicación:
tipo, precio, nombre, zona, pendientes y total (decisiones 1 a 3 de C-08).
"""

from collections.abc import Callable
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from inmorural_api.reglas import rn08

PILOTO = ("campo", "casa", "lote")
# El mayor `Importe` del contrato.
TOPE = Decimal("9999999999999999.99")
CENTAVO = Decimal("0.01")
M2_POR_HA = Decimal(10_000)


@dataclass(frozen=True)
class Datos:
    """Lo que se publica de una revisión, ya leído de la base."""

    tipo: str
    precio_tipo: str
    importe: Decimal | None = None
    base: str | None = None
    ofrecida_m2: Decimal | None = None
    cubierta_m2: Decimal | None = None
    titulo: str | None = None
    zona: str | None = None
    pendientes: list[str] = field(default_factory=list)
    fraccion_confirmada: bool = False
    # Es exacta y el permiso del propietario venció, se dio de baja o falta.
    sin_permiso_exacto: bool = False


def total(datos: Datos) -> Decimal | None:
    """Precio total redondeado para mostrar. Nada si se consulta o no se puede calcular."""
    if datos.precio_tipo != "informado" or datos.importe is None:
        return None
    if datos.base == "total":
        exacto = datos.importe
    elif datos.ofrecida_m2 is None:
        return None
    else:
        exacto = datos.importe * datos.ofrecida_m2 / M2_POR_HA
    if exacto < CENTAVO:
        return None
    return exacto.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def faltantes(datos: Datos, evaluar: Callable[..., rn08.Resultado] = rn08.evaluar) -> list[str]:
    """Lista vacía: se puede enviar y aprobar. Si RN08 falla, 503 (`ReglaNoDisponible`)."""
    if datos.tipo not in PILOTO:
        return ["tipo_fuera_piloto"]
    medida = datos.cubierta_m2 if datos.tipo == "casa" else datos.ofrecida_m2
    resultado = evaluar(
        datos.tipo,
        medida_apta=medida is not None and medida > 0,
        fraccion_confirmada=datos.tipo == "lote" and datos.fraccion_confirmada,
    )
    lista: list[str] = list(resultado.faltantes)
    if datos.tipo == "casa" and datos.base == "ha":
        lista.append("base_no_admitida")
    if datos.precio_tipo == "pendiente":
        lista.append("precio_pendiente")
    if datos.titulo is None:
        lista.append("titulo")
    if datos.zona is None:
        lista.append("zona")
    if datos.pendientes:
        lista.append("pendientes_sin_resolver")
    if datos.sin_permiso_exacto:
        lista.append("permiso_precision")
    calculado = total(datos)
    if calculado is not None and calculado > TOPE:
        lista.append("total_fuera_rango")
    return lista
