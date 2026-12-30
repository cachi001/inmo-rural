"""E02_13: ocultar, proteger la ubicación, mostrar y retirar.

Solo el encargado. Ocultar, proteger y retirar no consultan RN08: funcionan aunque falle. Mostrar
vuelve a comprobar todo lo que se exige para publicar. Repetir un pedido ya hecho devuelve la
oferta como está ahora, sin otro evento.
"""

from typing import Annotated, Any
from uuid import UUID

from fastapi import APIRouter, Depends, Header, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura
from inmorural_api.errores import ReglaIncumplida
from inmorural_api.ofertas import consultas
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA, Oferta
from inmorural_api.revision.rutas import (
    _anotar,
    _comprobar_contenido,
    _comprobar_difusion,
    _revision,
    _tomar,
)
from inmorural_api.visibilidad import barrera
from inmorural_api.visibilidad.modelos import Accion, CambioVisibilidad


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E02"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]

ACTIVIDADES: dict[Accion, str] = {
    "ocultar": "oferta_ocultada",
    "mostrar": "oferta_mostrada",
    "proteger_ubicacion": "ubicacion_protegida",
    "retirar": "oferta_retirada",
}
QUEDA = {"ocultar": "oculta", "mostrar": "publicada", "retirar": "retirada"}


def _comprobar_mostrar(
    conexion: Connection, acceso: Acceso, oferta: UUID, actual: Row[Any]
) -> None:
    if actual.visibilidad != "oculta" or actual.disponibilidad not in ("disponible", "reservada"):
        raise ReglaIncumplida(["no_se_puede_mostrar"])
    publicada: UUID = actual.revision_publica_id
    fila = _revision(conexion, acceso, oferta, publicada)
    protegida = barrera.protegida(conexion, acceso.agencia, oferta)
    if protegida is not None and (protegida == publicada or fila.ubicacion_precision == "exacta"):
        raise ReglaIncumplida(["ubicacion_protegida"])
    _comprobar_difusion(conexion, acceso, publicada)
    _comprobar_contenido(fila)


def _revision_a_retirar(
    conexion: Connection, acceso: Acceso, oferta: UUID, actual: Row[Any]
) -> UUID:
    """La que queda en el historial: la publicada o, en un borrador, la última."""
    if actual.visibilidad == "retirada":
        raise ReglaIncumplida(["no_se_puede_retirar"])
    if actual.disponibilidad == "reservada":
        raise ReglaIncumplida(["reserva_activa"])
    if actual.visibilidad != "borrador":
        publicada: UUID = actual.revision_publica_id
        return publicada
    ultima = conexion.execute(
        text(
            "SELECT id, estado FROM revision WHERE agencia_id = :agencia AND oferta_id = :oferta"
            " ORDER BY numero DESC LIMIT 1"
        ),
        {"agencia": acceso.agencia, "oferta": oferta},
    ).one_or_none()
    # Sin ninguna revisión, el contrato pide un respaldo externo que no existe (decisión 1).
    if ultima is None:
        raise ReglaIncumplida(["sin_respaldo"])
    if ultima.estado == "en_revision":
        raise ReglaIncumplida(["revision_en_decision"])
    revision: UUID = ultima.id
    return revision


def _cambiar(
    conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int, pedido: CambioVisibilidad
) -> Hecho:
    actual = _tomar(conexion, acceso, oferta, esperada)
    accion, nueva = pedido.accion, esperada + 1
    revision: UUID = actual.revision_publica_id
    if accion == "proteger_ubicacion":
        if actual.visibilidad not in ("publicada", "oculta"):
            raise ReglaIncumplida(["no_se_puede_proteger"])
        barrera.proteger(conexion, acceso, oferta, revision, nueva, pedido.motivo)
        return Hecho(oferta, nueva)
    if accion == "ocultar":
        if actual.visibilidad != "publicada":
            raise ReglaIncumplida(["no_se_puede_ocultar"])
    elif accion == "mostrar":
        _comprobar_mostrar(conexion, acceso, oferta, actual)
    else:
        revision = _revision_a_retirar(conexion, acceso, oferta, actual)
    conexion.execute(
        text(
            "UPDATE oferta SET visibilidad = :visibilidad, version = :version,"
            " version_comercial = version_comercial + :comercial"
            " WHERE agencia_id = :agencia AND id = :id"
        ),
        {
            "agencia": acceso.agencia,
            "id": oferta,
            "visibilidad": QUEDA[accion],
            "version": nueva,
            # Un borrador nunca fue público: no hay respuestas que invalidar.
            "comercial": 0 if actual.visibilidad == "borrador" else 1,
        },
    )
    _anotar(conexion, acceso, oferta, revision, accion, nueva, pedido.motivo)
    return Hecho(oferta, nueva)


@router.post(
    "/ofertas/{ofertaId}/visibilidad", operation_id="E02_13", response_model_exclude_none=True
)
def cambiar_visibilidad(
    ofertaId: UUID,
    pedido: CambioVisibilidad,
    acceso: Annotated[Acceso, Depends(exigir("E02_13"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Oferta:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E02_13", 200, ACTIVIDADES[pedido.accion], "oferta"),
        firma("E02_13", pedido, ofertaId, version),
        lambda conexion: _cambiar(conexion, acceso, ofertaId, version, pedido),
        lambda conexion, hecho: consultas.leer_oferta(conexion, acceso.agencia, hecho.recurso_id),
    )
