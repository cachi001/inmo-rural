"""Qué filtros van juntos y cómo se sigue en la página siguiente. Sin base: se prueba solo."""

import hashlib
import re
from decimal import Decimal
from typing import Any

from inmorural_api.catalogo.modelos import Busqueda

NOMBRE = r"[a-z0-9]+(?:-[a-z0-9]+)*"
CURSOR = re.compile(rf"([0-9a-f]{{16}})\.({NOMBRE})")
# El de todas las agencias dice de cuál es la referencia, porque se repite entre ellas.
CURSOR_GENERAL = re.compile(rf"([0-9a-f]{{16}})\.({NOMBRE})/({NOMBRE})")
# Ningún identificador es vacío: una huella de acá no coincide con la de una agencia.
TODAS = ""


class FiltroInvalido(ValueError):
    """Nombra el campo que hay que corregir."""

    def __init__(self, campo: str) -> None:
        super().__init__(campo)
        self.campo = campo


def revisar(busqueda: Busqueda) -> None:
    """RN17 y RN32: una combinación incompleta o contradictoria se rechaza, no se ignora."""
    b = busqueda
    if b.minimo_exclusivo is not None and b.min_m2 is None:
        raise FiltroInvalido("min_m2")
    if (b.min_m2 is not None or b.max_m2 is not None) and b.medida is None:
        raise FiltroInvalido("medida")
    if (b.max_total is not None or b.max_ha is not None) and b.moneda is None:
        raise FiltroInvalido("moneda")
    if b.min_m2 is not None and b.max_m2 is not None:
        minimo, maximo = Decimal(b.min_m2), Decimal(b.max_m2)
        if minimo > maximo or (minimo == maximo and b.minimo_exclusivo):
            raise FiltroInvalido("min_m2")


def ventana(bbox: str | None) -> dict[str, float | None]:
    if bbox is None:
        return dict.fromkeys(("oeste", "sur", "este", "norte"))
    oeste, sur, este, norte = (float(n) for n in bbox.split(","))
    if not (-180 <= oeste < este <= 180 and -90 <= sur < norte <= 90):
        raise FiltroInvalido("bbox")
    return {"oeste": oeste, "sur": sur, "este": este, "norte": norte}


def huella(slug: str, busqueda: Busqueda) -> str:
    """Identifica la búsqueda: un cursor de otra no sirve en esta."""
    filtros = busqueda.model_dump_json(exclude={"cursor", "limite"}, exclude_none=True)
    return hashlib.sha256(f"{slug}\n{filtros}".encode()).hexdigest()[:16]


def cursor_de(slug: str, busqueda: Busqueda, referencia: str) -> str:
    return f"{huella(slug, busqueda)}.{referencia}"


def despues_de(slug: str, busqueda: Busqueda) -> str | None:
    """La última referencia de la página anterior."""
    if busqueda.cursor is None:
        return None
    partes = CURSOR.fullmatch(busqueda.cursor)
    if partes is None or partes[1] != huella(slug, busqueda):
        raise FiltroInvalido("cursor")
    return partes[2]


def valores(slug: str, busqueda: Busqueda) -> dict[str, Any]:
    """Los parámetros de `catalogo_publico`. Una fila de más indica si hay otra página."""
    revisar(busqueda)
    return _filtros(busqueda) | {"slug": slug, "despues_de": despues_de(slug, busqueda)}


def _filtros(b: Busqueda) -> dict[str, Any]:
    return {
        "tipo": b.tipo,
        "operacion": b.operacion,
        "zona": b.zona,
        "medida": b.medida,
        "min_m2": None if b.min_m2 is None else Decimal(b.min_m2),
        "max_m2": None if b.max_m2 is None else Decimal(b.max_m2),
        "exclusivo": b.minimo_exclusivo,
        "max_total": None if b.max_total is None else Decimal(b.max_total),
        "max_ha": None if b.max_ha is None else Decimal(b.max_ha),
        "moneda": b.moneda,
        **ventana(b.bbox),
        "cuantas": b.limite + 1,
    }


def cursor_general(busqueda: Busqueda, slug: str, referencia: str) -> str:
    return f"{huella(TODAS, busqueda)}.{slug}/{referencia}"


def valores_generales(busqueda: Busqueda) -> dict[str, Any]:
    """Los parámetros de `catalogo_publico_general`."""
    revisar(busqueda)
    agencia, referencia = None, None
    if busqueda.cursor is not None:
        partes = CURSOR_GENERAL.fullmatch(busqueda.cursor)
        if partes is None or partes[1] != huella(TODAS, busqueda):
            raise FiltroInvalido("cursor")
        agencia, referencia = partes[2], partes[3]
    return _filtros(busqueda) | {"despues_agencia": agencia, "despues_ref": referencia}
