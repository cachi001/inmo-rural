"""E03_01 y E03_02: consultar y guardar dónde está una propiedad, para el equipo de su agencia.

El punto privado, la zona pública y la entrada son independientes: guardar uno no mueve otro.
El vendedor y el colaborador proponen; solo el encargado confirma la entrada (decisión 3 de C-10).
Si ellos no la mueven, lo que el encargado confirmó se conserva.
"""

from typing import Annotated, Any
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Response
from sqlalchemy import Connection, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA
from inmorural_api.revision.rutas import _revision, _tomar
from inmorural_api.ubicacion import consultas
from inmorural_api.ubicacion.modelos import Lugar, Punto, Ubicacion


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(
    prefix="/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}",
    tags=["E03"],
    dependencies=[Depends(_sin_cache)],
)

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]

# Entre la zona pública y el punto privado o la entrada.
METROS_MINIMOS = 1000


def _geometria(nombre: str) -> str:
    return (
        f"ST_SetSRID(ST_MakePoint(CAST(:{nombre}_x AS float8), CAST(:{nombre}_y AS float8)), 4326)"
    )


PRIVADO, PUBLICO, ENTRADA = map(_geometria, ("privado", "publico", "entrada"))

# Los permisos comparan la hora actual y no la del comienzo de la transacción, que pudo esperar.
COMPROBAR = text(
    f"SELECT least(ST_Distance({PUBLICO}::geography, {PRIVADO}::geography),"  # noqa: S608
    f" ST_Distance({PUBLICO}::geography, {ENTRADA}::geography)) AS metros,"
    " p.revision_id IS NOT NULL AS respaldada,"
    f" coalesce(p.entrada = {ENTRADA}, false) AS misma_entrada,"
    " coalesce(p.revocada_en IS NULL AND p.desde <= clock_timestamp()"
    " AND clock_timestamp() < p.hasta, false) AS vigente"
    " FROM (SELECT 1) uno LEFT JOIN permiso_precision p"
    " ON p.agencia_id = :agencia AND p.revision_id = :revision"
)
GUARDAR = text(
    "INSERT INTO ubicacion AS u (agencia_id, id, revision_id, precision, punto_privado,"  # noqa: S608
    " punto_publico, entrada, permitir_llegada, entrada_confirmada_por, entrada_confirmada_en)"
    f" VALUES (:agencia, :id, :revision, :precision, {PRIVADO}, {PUBLICO}, {ENTRADA},"
    " :permitir_llegada, CAST(:confirma AS uuid),"
    " CASE WHEN CAST(:confirma AS uuid) IS NOT NULL THEN now() END)"
    " ON CONFLICT (agencia_id, revision_id) DO UPDATE SET precision = EXCLUDED.precision,"
    " punto_privado = EXCLUDED.punto_privado, punto_publico = EXCLUDED.punto_publico,"
    " entrada = EXCLUDED.entrada, permitir_llegada = EXCLUDED.permitir_llegada,"
    # Una entrada que no cambió conserva quién la confirmó y cuándo. Quien no puede confirmar manda
    # siempre `confirmar_entrada` falso: con `propone`, eso no quita la confirmación.
    " (entrada_confirmada_por, entrada_confirmada_en) = (SELECT"
    " CASE WHEN sigue THEN u.entrada_confirmada_por ELSE EXCLUDED.entrada_confirmada_por END,"
    " CASE WHEN sigue THEN u.entrada_confirmada_en ELSE EXCLUDED.entrada_confirmada_en END"
    " FROM (SELECT coalesce((EXCLUDED.entrada_confirmada_en IS NOT NULL OR :propone)"
    " AND u.entrada_confirmada_en IS NOT NULL AND u.entrada = EXCLUDED.entrada, false)"
    " AS sigue) c)"
)


def _coordenadas(nombre: str, punto: Punto | None) -> dict[str, float | None]:
    x, y = punto.coordinates if punto else (None, None)
    return {f"{nombre}_x": x, f"{nombre}_y": y}


def _guardar(
    conexion: Connection, acceso: Acceso, oferta: UUID, revision: UUID, esperada: int, lugar: Lugar
) -> Hecho:
    actual = _tomar(conexion, acceso, oferta, esperada)
    if _revision(conexion, acceso, oferta, revision).estado != "borrador":
        raise ReglaIncumplida(["revision_no_editable"])
    if actual.visibilidad == "retirada" or actual.disponibilidad in ("vendida", "alquilada"):
        raise ReglaIncumplida(["oferta_cerrada"])
    valores: dict[str, Any] = {
        "agencia": acceso.agencia,
        "revision": revision,
        **_coordenadas("privado", lugar.punto_privado),
        **_coordenadas("publico", lugar.punto_publico),
        **_coordenadas("entrada", lugar.entrada),
    }
    control = conexion.execute(COMPROBAR, valores).one()
    if control.respaldada and not control.misma_entrada:
        raise ReglaIncumplida(["entrada_respaldada"])
    if lugar.precision == "exacta":
        if not control.vigente:
            raise ReglaIncumplida(["permiso_precision"])
    elif control.metros is not None and control.metros < METROS_MINIMOS:
        raise ReglaIncumplida(["zona_cercana"])
    conexion.execute(
        GUARDAR,
        {
            **valores,
            "id": uuid4(),
            "precision": lugar.precision,
            "permitir_llegada": lugar.permitir_llegada,
            "confirma": acceso.membresia if lugar.confirmar_entrada else None,
            "propone": acceso.perfil != "encargado",
        },
    )
    conexion.execute(
        text("UPDATE oferta SET version = version + 1 WHERE agencia_id = :agencia AND id = :id"),
        {"agencia": acceso.agencia, "id": oferta},
    )
    return Hecho(revision, esperada + 1)


@router.get("/ubicacion", operation_id="E03_01", response_model_exclude_none=True)
def consultar_ubicacion(
    ofertaId: UUID,
    revisionId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E03_01"))],
    lectura: Lectura,
) -> Ubicacion:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer(conexion, acceso.agencia, ofertaId, revisionId)


@router.put("/lugar", operation_id="E03_02", response_model_exclude_none=True)
def guardar_lugar(
    ofertaId: UUID,
    revisionId: UUID,
    lugar: Lugar,
    acceso: Annotated[Acceso, Depends(exigir("E03_02"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Ubicacion:
    # Permiso condicional de la matriz. La exacta y la llegada también piden confirmar.
    if lugar.confirmar_entrada and acceso.perfil != "encargado":
        raise HTTPException(403)

    def responder(conexion: Connection, hecho: Hecho) -> Ubicacion:
        leida = consultas.leer(conexion, acceso.agencia, ofertaId, revisionId)
        if leida.version_oferta != hecho.version:
            raise Conflicto(leida.version_oferta)
        return leida

    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E03_02", 200, "ubicacion_guardada", "revision"),
        firma("E03_02", lugar, ofertaId, revisionId, version),
        lambda conexion: _guardar(conexion, acceso, ofertaId, revisionId, version, lugar),
        responder,
    )
