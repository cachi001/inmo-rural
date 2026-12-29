"""E04_02: la ficha que abre quien recibe el enlace. Sin sesión y sin caché.

La lee una función acotada de la base (`ficha_publica_completa`), con columnas fijas de una
agencia activa. Oculta, borrador o inexistente dan 404; retirada, 410 sin contenido; reservada,
vendida o alquilada, un antecedente sin datos comerciales (decisión 5 de C-09).
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, Response
from sqlalchemy import text

from inmorural_api.db.grupos import LecturaPublica
from inmorural_api.ofertas.modelos import Slug
from inmorural_api.publico.modelos import Antecedente, VistaPublica
from inmorural_api.revision import faltantes
from inmorural_api.revision.rutas import _datos, _ficha


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/publico", tags=["E04"], dependencies=[Depends(_sin_cache)])

# `pendientes` no sale de la base: la ficha ya se aprobó sin pendientes y solo hace falta para
# calcular el total.
FICHA = text("SELECT *, '[]'::jsonb AS pendientes FROM ficha_publica_completa(:slug, :referencia)")

AVISOS = {
    "reservada": "Esta propiedad está reservada.",
    "vendida": "Esta propiedad ya se vendió.",
    "alquilada": "Esta propiedad ya se alquiló.",
}


@router.get("/{slug}/ofertas/{referencia}", operation_id="E04_02", response_model_exclude_none=True)
def ficha_publica(
    slug: Annotated[Slug, Path()],
    referencia: Annotated[Slug, Path()],
    lectura: LecturaPublica,
) -> VistaPublica:
    with lectura.transaccion() as conexion:
        fila = conexion.execute(FICHA, {"slug": slug, "referencia": referencia}).one_or_none()
    if fila is None or fila.visibilidad in ("borrador", "oculta"):
        raise HTTPException(404)
    if fila.visibilidad == "retirada":
        raise HTTPException(410)
    if fila.disponibilidad != "disponible":
        return Antecedente(
            referencia=fila.referencia,
            estado=fila.disponibilidad,
            mensaje=AVISOS[fila.disponibilidad],
        )
    if fila.titulo is None:
        raise HTTPException(404)
    calculado = faltantes.total(_datos(fila))
    # Una ficha con total fuera de rango no se entrega (PR11).
    if calculado is not None and calculado > faltantes.TOPE:
        raise HTTPException(404)
    return _ficha(fila)
