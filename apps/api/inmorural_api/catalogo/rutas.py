"""El catálogo para la lista y el mapa: E04_01, de una inmobiliaria, y E04_07, de todas. Sin sesión
y sin caché.

Cada uno lo lee una función acotada de la base (`catalogo_publico` y `catalogo_publico_general`),
que solo entrega lo publicado y disponible de agencias activas. Los filtros se resuelven ahí, con
importes exactos.
"""

from collections.abc import Sequence
from typing import Annotated, Any

from fastapi import APIRouter, HTTPException, Path, Query, Response
from fastapi.exceptions import RequestValidationError
from sqlalchemy import Connection, Row, text

from inmorural_api.catalogo.filtros import (
    FiltroInvalido,
    cursor_de,
    cursor_general,
    valores,
    valores_generales,
)
from inmorural_api.catalogo.modelos import Busqueda, PaginaFicha
from inmorural_api.db.grupos import LecturaPublica
from inmorural_api.ofertas.modelos import Slug
from inmorural_api.revision.rutas import _ficha, imagen_publica

router = APIRouter(prefix="/publico", tags=["E04"])

# `pendientes` no sale de la base: lo publicado ya se aprobó sin pendientes (igual que en E04_02).
CATALOGO = text(
    "SELECT *, '[]'::jsonb AS pendientes FROM catalogo_publico(:slug, :tipo, :operacion, :zona,"
    " :medida, CAST(:min_m2 AS numeric), CAST(:max_m2 AS numeric), :exclusivo,"
    " CAST(:max_total AS numeric), CAST(:max_ha AS numeric), :moneda, :oeste, :sur, :este,"
    " :norte, :despues_de, :cuantas)"
)

GENERAL = text(
    "SELECT *, '[]'::jsonb AS pendientes FROM catalogo_publico_general(:tipo, :operacion, :zona,"
    " :medida, CAST(:min_m2 AS numeric), CAST(:max_m2 AS numeric), :exclusivo,"
    " CAST(:max_total AS numeric), CAST(:max_ha AS numeric), :moneda, :oeste, :sur, :este,"
    " :norte, :despues_agencia, :despues_ref, :cuantas)"
)

# Aparte de la búsqueda, para no cambiar su plan: una consulta por página (C-18b).
PORTADAS = text("SELECT referencia, archivo_id FROM portadas_publicas(:slug, :referencias)")


@router.get("/{slug}/ofertas", operation_id="E04_01", response_model_exclude_none=True)
def catalogo(
    slug: Annotated[Slug, Path()],
    busqueda: Annotated[Busqueda, Query()],
    lectura: LecturaPublica,
    response: Response,
) -> PaginaFicha:
    response.headers["Cache-Control"] = "no-store"
    try:
        parametros = valores(slug, busqueda)
    except FiltroInvalido as error:
        raise _invalido(error) from None
    with lectura.transaccion() as conexion:
        filas = conexion.execute(CATALOGO, parametros).all()
        if not filas:
            raise HTTPException(404)
        ofertas = [fila for fila in filas if fila.referencia is not None]
        pagina = ofertas[: busqueda.limite]
        hay_mas = len(ofertas) > len(pagina)
        portadas = _portadas(conexion, pagina)
    siguiente = cursor_de(slug, busqueda, pagina[-1].referencia) if hay_mas else None
    return _pagina(busqueda, filas, pagina, portadas, siguiente)


@router.get("/ofertas", operation_id="E04_07", response_model_exclude_none=True)
def catalogo_general(
    busqueda: Annotated[Busqueda, Query()], lectura: LecturaPublica, response: Response
) -> PaginaFicha:
    """De todas las inmobiliarias: la excepción aprobada a separar por agencia."""
    response.headers["Cache-Control"] = "no-store"
    try:
        parametros = valores_generales(busqueda)
    except FiltroInvalido as error:
        raise _invalido(error) from None
    with lectura.transaccion() as conexion:
        filas = conexion.execute(GENERAL, parametros).all()
        ofertas = [fila for fila in filas if fila.referencia is not None]
        pagina = ofertas[: busqueda.limite]
        portadas = _portadas(conexion, pagina)
    ultima = pagina[-1] if len(ofertas) > len(pagina) else None
    siguiente = (
        None if ultima is None else cursor_general(busqueda, ultima.agencia_slug, ultima.referencia)
    )
    return _pagina(busqueda, filas, pagina, portadas, siguiente)


def _invalido(error: FiltroInvalido) -> RequestValidationError:
    return RequestValidationError(
        [{"type": "value_error", "loc": ("query", error.campo), "msg": ""}]
    )


def _portadas(conexion: Connection, pagina: Sequence[Row[Any]]) -> dict[tuple[str, str], str]:
    """Una consulta por agencia de la página: la referencia se repite entre ellas."""
    referencias: dict[str, list[str]] = {}
    for fila in pagina:
        referencias.setdefault(fila.agencia_slug, []).append(fila.referencia)
    return {
        (slug, portada.referencia): imagen_publica(slug, portada.referencia, portada.archivo_id)
        for slug, propias in referencias.items()
        for portada in conexion.execute(PORTADAS, {"slug": slug, "referencias": propias})
    }


def _pagina(
    busqueda: Busqueda,
    filas: Sequence[Row[Any]],
    pagina: Sequence[Row[Any]],
    portadas: dict[tuple[str, str], str],
    siguiente: str | None,
) -> PaginaFicha:
    items = []
    for fila in pagina:
        portada = portadas.get((fila.agencia_slug, fila.referencia))
        items.append(_ficha(fila, [] if portada is None else [portada]))
    return PaginaFicha(
        items=items,
        siguiente=siguiente,
        # Sin ventana la base no las cuenta y da 0, que no es una cuenta.
        sin_punto=None if busqueda.bbox is None else filas[0].sin_punto,
    )
