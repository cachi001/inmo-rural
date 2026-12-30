"""E04_02, E04_03 y E04_08: la ficha que abre quien recibe el enlace, sus fotos y su recorrido 3D.
Sin sesión y sin caché.

Qué se ve lo decide una sola regla de la base (`situacion_publica`). Oculta, borrador, inexistente
o exacta sin permiso vigente dan 404; retirada, 410 sin contenido; reservada, vendida o alquilada,
un antecedente sin datos comerciales (decisión 5 de C-09). El contenido sale de otra función
acotada, en la misma consulta.

Cada foto se sirve por la API y no por el almacén: en cada pedido se vuelve a comprobar la
publicación, la disponibilidad, la revisión publicada, el permiso de precisión y el de la foto
(`imagen_publica`). Así una revocación o una baja cortan también un enlace que ya circulaba.

El recorrido tiene su propia función acotada (`recorrido_publico`, 0021), con la misma regla.
"""

import re
from typing import Annotated, Any
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Path, Request, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.db.grupos import LecturaDeImagenes, LecturaPublica
from inmorural_api.lotes.modelos import Contorno
from inmorural_api.ofertas import consultas
from inmorural_api.ofertas.modelos import Slug
from inmorural_api.publico.modelos import (
    Antecedente,
    LoteDeRecorrido,
    Recorrido,
    VistaPublica,
)
from inmorural_api.revision import faltantes
from inmorural_api.revision.rutas import _datos, _ficha, imagen_publica
from inmorural_api.ubicacion.consultas import geografia, punto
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
# Las columnas que `_datos` espera y el recorrido no trae.
RECORRIDO = text("SELECT *, '[]'::jsonb AS pendientes FROM recorrido_publico(:slug, :referencia)")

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


def _comercial(fila: Row[Any]) -> dict[str, Any] | None:
    """Precio y superficie de una fila disponible. Nada si su total queda fuera de rango (PR11)."""
    calculado = faltantes.total(_datos(fila))
    if calculado is not None and calculado > faltantes.TOPE:
        return None
    ofrecida = fila.ofrecida_m2
    return {
        "precio": consultas._precio(fila._mapping),
        "total": None if calculado is None else f"{calculado:.2f}",
        "ofrecida_m2": None if ofrecida is None else f"{ofrecida:.4f}",
    }


def _contorno(crudo: str | None) -> Contorno | None:
    return None if crudo is None else Contorno.model_validate_json(crudo)


def _orden(numero: str) -> list[tuple[int, int, str]]:
    """«2» antes que «10»."""
    return [
        (0, int(parte), "") if parte.isdecimal() else (1, 0, parte.lower())
        for parte in re.split(r"([0-9]+)", numero)
        if parte
    ]


def _lote(fila: Row[Any]) -> LoteDeRecorrido | None:
    comercial: dict[str, Any] = {}
    if fila.estado == "disponible":
        propio = _comercial(fila)
        if propio is None:
            return None
        comercial = propio
    return LoteDeRecorrido(
        referencia=fila.referencia,
        numero=fila.numero,
        estado=fila.estado,
        punto=punto(fila.lugar_x, fila.lugar_y),
        contorno=_contorno(fila.contorno),
        **comercial,
    )


@router.get(
    "/{slug}/ofertas/{referencia}/recorrido",
    operation_id="E04_08",
    response_model_exclude_none=True,
)
def recorrido(
    slug: Annotated[Slug, Path()],
    referencia: Annotated[Slug, Path()],
    lectura: LecturaPublica,
) -> Recorrido:
    with lectura.transaccion() as conexion:
        # Los mismos 404 y 410 de la ficha. Reservada o cerrada no tiene recorrido.
        if isinstance(_leer(conexion, slug, referencia), Antecedente):
            raise HTTPException(404)
        filas = conexion.execute(RECORRIDO, {"slug": slug, "referencia": referencia}).all()
    # Sin la pedida no hay punto público, o dejó de poder verse entre las dos lecturas.
    pedida = next((fila for fila in filas if fila.es_pedida), None)
    if pedida is None or pedida.estado != "disponible":
        raise HTTPException(404)
    comercial = _comercial(pedida)
    lugar = punto(pedida.lugar_x, pedida.lugar_y)
    if comercial is None or lugar is None:
        raise HTTPException(404)
    # Desde una aproximada no se nombra a los vecinos: su ficha diría dónde está.
    de_loteo = pedida.numero is not None and pedida.lugar_precision == "exacta"
    lotes = [_lote(fila) for fila in filas if fila.numero is not None] if de_loteo else []
    return Recorrido(
        referencia=pedida.referencia,
        agencia=pedida.agencia_nombre,
        titulo=pedida.titulo,
        zona=pedida.zona,
        tipo=pedida.tipo,
        precision=pedida.lugar_precision,
        punto=lugar,
        contorno=_contorno(pedida.contorno),
        cubierta_m2=None if pedida.cubierta_m2 is None else f"{pedida.cubierta_m2:.4f}",
        lotes=sorted((lote for lote in lotes if lote), key=lambda lote: _orden(lote.numero)),
        **comercial,
    )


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
