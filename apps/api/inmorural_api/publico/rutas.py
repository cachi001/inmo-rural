"""E04_02 y E04_03: la ficha que abre quien recibe el enlace, y sus fotos. Sin sesión y sin caché.

La ficha la lee una función acotada de la base (`ficha_publica_ubicada`), con columnas fijas de
una agencia activa. Oculta, borrador o inexistente dan 404; retirada, 410 sin contenido;
reservada, vendida o alquilada, un antecedente sin datos comerciales (decisión 5 de C-09).

Cada foto se sirve por la API y no por el almacén: en cada pedido se vuelve a comprobar la
publicación, la disponibilidad, la revisión publicada y el permiso de la foto (`imagen_publica`).
Así una revocación o una baja cortan también un enlace que ya circulaba (K02 de C-11b).
"""

from typing import Annotated, Any
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.db.grupos import LecturaPublica
from inmorural_api.ofertas.modelos import Slug
from inmorural_api.publico.modelos import Antecedente, VistaPublica
from inmorural_api.revision import faltantes
from inmorural_api.revision.rutas import _datos, _ficha, imagen_publica
from inmorural_comun.almacen import Almacen
from inmorural_comun.telemetria import datos_del_error, registro

SIN_CACHE = {"Cache-Control": "no-store"}


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/publico", tags=["E04"], dependencies=[Depends(_sin_cache)])

# `pendientes` no sale de la base: la ficha ya se aprobó sin pendientes y solo hace falta para
# calcular el total.
FICHA = text("SELECT *, '[]'::jsonb AS pendientes FROM ficha_publica_ubicada(:slug, :referencia)")
IMAGENES = text("SELECT archivo_id FROM imagenes_publicas(:slug, :referencia)")
IMAGEN = text("SELECT tipo, copia FROM imagen_publica(:slug, :referencia, :archivo)")

AVISOS = {
    "reservada": "Esta propiedad está reservada.",
    "vendida": "Esta propiedad ya se vendió.",
    "alquilada": "Esta propiedad ya se alquiló.",
}


def _leer(conexion: Connection, slug: str, referencia: str) -> Row[Any] | Antecedente:
    """La fila de una ficha que se puede mostrar, o el antecedente. Si no, 404 o 410."""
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
    return fila


@router.get("/{slug}/ofertas/{referencia}", operation_id="E04_02", response_model_exclude_none=True)
def ficha_publica(
    slug: Annotated[Slug, Path()],
    referencia: Annotated[Slug, Path()],
    lectura: LecturaPublica,
) -> VistaPublica:
    with lectura.transaccion() as conexion:
        fila = _leer(conexion, slug, referencia)
        if isinstance(fila, Antecedente):
            return fila
        fotos = conexion.scalars(IMAGENES, {"slug": slug, "referencia": referencia}).all()
    return _ficha(fila, [imagen_publica(slug, referencia, f) for f in fotos])


def _almacen(request: Request) -> Almacen:
    almacen: Almacen = request.app.state.almacen
    return almacen


@router.get(
    "/{slug}/ofertas/{referencia}/imagenes/{archivoId}",
    operation_id="E04_03",
    response_class=Response,
    responses={200: {"content": {"image/jpeg": {}, "image/png": {}}}},
)
def imagen(
    slug: Annotated[Slug, Path()],
    referencia: Annotated[Slug, Path()],
    archivoId: UUID,
    lectura: LecturaPublica,
    almacen: Annotated[Almacen, Depends(_almacen)],
) -> Response:
    """Solo la copia depurada de una foto vigente de la ficha publicada. Nunca redirige."""
    with lectura.transaccion() as conexion:
        # Lo mismo que la ficha: retirada da 410, y reservada o cerrada no tiene fotos.
        if isinstance(_leer(conexion, slug, referencia), Antecedente):
            raise HTTPException(404)
        foto = conexion.execute(
            IMAGEN, {"slug": slug, "referencia": referencia, "archivo": archivoId}
        ).one_or_none()
    if foto is None:
        raise HTTPException(404)
    try:
        copia = almacen.leer(foto.copia)
    except Exception as error:
        registro.error("El almacén no entregó la copia", **datos_del_error(error))
        raise HTTPException(503, headers={"Retry-After": "1"}) from None
    return Response(copia, media_type=foto.tipo, headers=SIN_CACHE)
