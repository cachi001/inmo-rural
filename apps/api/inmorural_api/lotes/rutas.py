"""E03_03: delimitar lo que se ofrece y confirmar la fracción de un lote.

El vendedor y el colaborador proponen el contorno; solo el encargado confirma la fracción, y puede
hacerlo sin contorno. Otro contorno u otra superficie ofrecida anulan la confirmación. El área del
dibujo es una medida técnica: nunca reemplaza la superficie ofrecida.
"""

from typing import Annotated, Any
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, Response
from sqlalchemy import Connection, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.lotes.modelos import Contorno, Parcela
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA
from inmorural_api.revision.rutas import _revision, _tomar
from inmorural_api.ubicacion import consultas
from inmorural_api.ubicacion.modelos import Ubicacion


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(
    prefix="/agencias/{agenciaId}/ofertas/{ofertaId}/revisiones/{revisionId}",
    tags=["E03"],
    dependencies=[Depends(_sin_cache)],
)

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]

# Un dibujo más grande que esto es un error, y evita cálculos sin límite.
VERTICES_MAXIMOS = 5000
AREA_MINIMA_M2 = 1
AREA_MAXIMA_M2 = 10_000_000_000

DIBUJO = "ST_SetSRID(ST_GeomFromGeoJSON(CAST(:contorno AS text)), 4326)"

# Parte por parte: dos que se superponen se unen después y no invalidan el dibujo.
VALIDO = text(f"SELECT bool_and(ST_IsValid(d.geom)) FROM ST_Dump({DIBUJO}) d")  # noqa: S608
# Unir evita contar dos veces lo superpuesto o repetido. La grilla es de un centímetro.
UNIR = text(
    "WITH unido AS (SELECT ST_Normalize(ST_Multi(ST_CollectionExtract("  # noqa: S608
    f"ST_UnaryUnion({DIBUJO}, 0.0000001), 3))) AS geom)"
    " SELECT CAST(geom AS text) AS geom, ST_Area(geom::geography) AS area FROM unido"
)
ACTUAL = text(
    "SELECT u.fraccion_confirmada, u.validado_por,"  # noqa: S608
    f" ST_AsText(u.contorno, {consultas.DECIMALES}) IS NOT DISTINCT FROM"
    f" ST_AsText(CAST(:geom AS geometry), {consultas.DECIMALES}) AS mismo_contorno"
    " FROM ubicacion u WHERE u.agencia_id = :agencia AND u.revision_id = :revision"
)
GUARDAR = text(
    "UPDATE ubicacion SET contorno = CAST(:geom AS geometry), fuente = :fuente,"
    " area_calculada_m2 = round(CAST(:area AS numeric), 4),"
    " fraccion_confirmada = CAST(:validador AS uuid) IS NOT NULL,"
    " validado_por = CAST(:validador AS uuid)"
    " WHERE agencia_id = :agencia AND revision_id = :revision"
)


def _medir(conexion: Connection, contorno: Contorno | None) -> dict[str, Any]:
    if contorno is None:
        return {"geom": None, "area": None}
    if contorno.vertices() > VERTICES_MAXIMOS:
        raise ReglaIncumplida(["contorno_extenso"])
    dibujo = {"contorno": contorno.model_dump_json()}
    if not conexion.scalar(VALIDO, dibujo):
        raise ReglaIncumplida(["contorno_invalido"])
    medido = conexion.execute(UNIR, dibujo).one()
    if medido.area is None or medido.area < AREA_MINIMA_M2:
        raise ReglaIncumplida(["contorno_invalido"])
    if medido.area > AREA_MAXIMA_M2:
        raise ReglaIncumplida(["contorno_extenso"])
    return {"geom": medido.geom, "area": medido.area}


def _guardar(
    conexion: Connection,
    acceso: Acceso,
    oferta: UUID,
    revision: UUID,
    esperada: int,
    parcela: Parcela,
) -> Hecho:
    actual = _tomar(conexion, acceso, oferta, esperada)
    fila = _revision(conexion, acceso, oferta, revision)
    if fila.estado != "borrador":
        raise ReglaIncumplida(["revision_no_editable"])
    if actual.visibilidad == "retirada" or actual.disponibilidad in ("vendida", "alquilada"):
        raise ReglaIncumplida(["oferta_cerrada"])
    if parcela.confirmar_fraccion and fila.tipo != "lote":
        raise ReglaIncumplida(["fraccion_solo_lote"])
    valores: dict[str, Any] = {
        "agencia": acceso.agencia,
        "revision": revision,
        "fuente": parcela.fuente,
        **_medir(conexion, parcela.contorno),
    }
    anterior = conexion.execute(ACTUAL, valores).one_or_none()
    if anterior is None:
        raise ReglaIncumplida(["lugar_previo"])
    # Con el mismo contorno, confirmar de nuevo conserva quién lo hizo, y guardar una propuesta
    # no quita la confirmación. El encargado sí puede quitarla.
    sigue = (
        anterior.fraccion_confirmada
        and anterior.mismo_contorno
        and (parcela.confirmar_fraccion or acceso.perfil != "encargado")
    )
    if sigue:
        validador = anterior.validado_por
    else:
        validador = acceso.membresia if parcela.confirmar_fraccion else None
    conexion.execute(GUARDAR, {**valores, "validador": validador})
    conexion.execute(
        text("UPDATE oferta SET version = version + 1 WHERE agencia_id = :agencia AND id = :id"),
        {"agencia": acceso.agencia, "id": oferta},
    )
    return Hecho(revision, esperada + 1)


@router.put("/parcela", operation_id="E03_03", response_model_exclude_none=True)
def guardar_parcela(
    ofertaId: UUID,
    revisionId: UUID,
    parcela: Parcela,
    acceso: Annotated[Acceso, Depends(exigir("E03_03"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Ubicacion:
    # Permiso condicional de la matriz.
    if parcela.confirmar_fraccion and acceso.perfil != "encargado":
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
        Intencion("E03_03", 200, "parcela_guardada", "revision"),
        firma("E03_03", parcela, ofertaId, revisionId, version),
        lambda conexion: _guardar(conexion, acceso, ofertaId, revisionId, version, parcela),
        responder,
    )
