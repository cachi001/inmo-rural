"""E04_02 y E04_03: la ficha que abre quien recibe el enlace, y sus fotos. Sin sesión y sin caché.

Qué se ve lo decide una sola regla de la base (`situacion_publica`). Oculta, borrador, inexistente
o exacta sin permiso vigente dan 404; retirada, 410 sin contenido; reservada, vendida o alquilada,
un antecedente sin datos comerciales (decisión 5 de C-09). El contenido sale de otra función
acotada, en la misma consulta.

Cada foto se sirve por la API y no por el almacén: en cada pedido se vuelve a comprobar la
publicación, la disponibilidad, la revisión publicada, el permiso de precisión y el de la foto
(`imagen_publica`). Así una revocación o una baja cortan también un enlace que ya circulaba.
"""

from typing import Annotated, Any
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.db.grupos import LecturaDeImagenes, LecturaPublica
from inmorural_api.ofertas.modelos import Slug
from inmorural_api.publico.modelos import Antecedente, VistaPublica
from inmorural_api.revision import faltantes
from inmorural_api.revision.rutas import _datos, _ficha, imagen_publica
from inmorural_api.ubicacion.consultas import geografia
from inmorural_comun.almacen import Almacen
from inmorural_comun.telemetria import datos_del_error, registro

SIN_CACHE = {"Cache-Control": "no-store"}


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/publico", tags=["E04"], dependencies=[Depends(_sin_cache)])

# `pendientes` no sale de la base: la ficha ya se aprobó sin pendientes y solo hace falta para
# calcular el total.
FICHA = text(
    "SELECT f.*, s.*, '[]'::jsonb AS pendientes FROM situacion_publica(:slug, :referencia) s"
    " CROSS JOIN ficha_publica_completa(:slug, :referencia) f"
)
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
    if fila is None:
        raise HTTPException(404, headers=SIN_CACHE)
    if fila.situacion == "retirada":
        raise HTTPException(410, headers=SIN_CACHE)
    if fila.situacion == "antecedente":
        return Antecedente(
            referencia=fila.referencia,
            estado=fila.disponibilidad,
            mensaje=AVISOS[fila.disponibilidad],
        )
    if fila.titulo is None:
        raise HTTPException(404, headers=SIN_CACHE)
    calculado = faltantes.total(_datos(fila))
    # Una ficha con total fuera de rango no se entrega (PR11).
    if calculado is not None and calculado > faltantes.TOPE:
        raise HTTPException(404, headers=SIN_CACHE)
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
    lugar = geografia(
        fila.lugar_precision, fila.lugar_x, fila.lugar_y, fila.llegada_x, fila.llegada_y
    )
    imagenes = [imagen_publica(slug, referencia, f) for f in fotos]
    return _ficha(fila, imagenes).model_copy(update={"ubicacion": lugar})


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
    lectura: LecturaDeImagenes,
    almacen: Annotated[Almacen, Depends(_almacen)],
) -> Response:
    """Solo la copia depurada de una foto vigente de la ficha publicada. Nunca redirige."""
    with lectura.transaccion() as conexion:
        # Lo mismo que la ficha: retirada da 410, y reservada o cerrada no tiene fotos.
        if isinstance(_leer(conexion, slug, referencia), Antecedente):
            raise HTTPException(404, headers=SIN_CACHE)
        foto = conexion.execute(
            IMAGEN, {"slug": slug, "referencia": referencia, "archivo": archivoId}
        ).one_or_none()
    if foto is None:
        raise HTTPException(404, headers=SIN_CACHE)
    try:
        copia = almacen.leer(foto.copia)
    except Exception as error:
        registro.error("El almacén no entregó la copia", **datos_del_error(error))
        raise HTTPException(503, headers={"Retry-After": "1"}) from None
    return Response(copia, media_type=foto.tipo, headers=SIN_CACHE)
