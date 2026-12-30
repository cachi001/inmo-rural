"""E09_02, E09_04, E09_05 y E09_06: control manual de los avisos en sitios externos.

No se conecta con ningún sitio. Quien es titular o suplente dice, con una constancia, que bajó el
aviso. La constancia no sale en vistas públicas ni en registros.
"""

from typing import Annotated
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Path, Response
from sqlalchemy import Connection, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.canales import consultas
from inmorural_api.canales.modelos import (
    BajaDeCanal,
    BajasDeOferta,
    Canal,
    Canales,
    ConfirmarBaja,
    GuardarCanal,
)
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E09"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
# Se omite al crear.
VersionEsperada = Annotated[int | None, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]
Numero = Annotated[int, Path(ge=1, le=2)]

ACTIVOS = text(
    "SELECT id FROM membresia WHERE agencia_id = :agencia AND id IN (:titular, :suplente)"
    " AND estado = 'activa' AND perfil IN ('encargado', 'vendedor')"
)
TOMAR = text(
    "SELECT id, version, nombre FROM canal"
    " WHERE agencia_id = :agencia AND numero = :numero FOR UPDATE"
)
CREAR = text(
    "INSERT INTO canal (agencia_id, id, numero, nombre, titular_id, suplente_id, plazo_horas)"
    " VALUES (:agencia, :id, :numero, :nombre, :titular, :suplente, :plazo)"
    " ON CONFLICT (agencia_id, numero) DO NOTHING RETURNING id"
)
CAMBIAR = text(
    "UPDATE canal SET nombre = :nombre, titular_id = :titular, suplente_id = :suplente,"
    " plazo_horas = :plazo, version = version + 1 WHERE agencia_id = :agencia AND id = :id"
)
CON_PENDIENTES = text(
    "SELECT 1 FROM oferta o JOIN canal c ON c.agencia_id = o.agencia_id"
    " AND c.id = :id AND c.creado_en <= o.no_se_ofrece_desde"
    " WHERE o.agencia_id = :agencia AND NOT EXISTS (SELECT FROM baja_canal b"
    " WHERE b.agencia_id = o.agencia_id AND b.oferta_id = o.id AND b.canal_id = c.id"
    " AND b.desde = o.no_se_ofrece_desde) LIMIT 1"
)
# Con la oferta tomada, no puede volver a ofrecerse mientras se confirma.
OFERTA = text(
    "SELECT no_se_ofrece_desde FROM oferta WHERE agencia_id = :agencia AND id = :oferta FOR SHARE"
)
CONFIRMAR = text(
    "INSERT INTO baja_canal (agencia_id, id, oferta_id, canal_id, canal, desde, resultado,"
    " constancia, actor_id)"
    " SELECT :agencia, :id, :oferta, c.id, c.nombre, :desde, :resultado, :constancia, :actor"
    " FROM canal c WHERE c.agencia_id = :agencia AND c.id = :canal AND c.creado_en <= :desde"
    " ON CONFLICT (agencia_id, oferta_id, canal_id, desde) DO NOTHING RETURNING id"
)


@router.get("/canales", operation_id="E09_02", response_model_exclude_none=True)
def ver_canales(acceso: Annotated[Acceso, Depends(exigir("E09_02"))], lectura: Lectura) -> Canales:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_canales(conexion, acceso)


def _guardar(
    conexion: Connection, acceso: Acceso, numero: int, esperada: int | None, pedido: GuardarCanal
) -> Hecho:
    actual = conexion.execute(TOMAR, {"agencia": acceso.agencia, "numero": numero}).one_or_none()
    vigente = None if actual is None else actual.version
    if vigente != esperada:
        raise Conflicto(vigente)
    if pedido.titular_id == pedido.suplente_id:
        raise ReglaIncumplida(["suplente_id"])
    datos = {
        "agencia": acceso.agencia,
        "id": uuid4() if actual is None else actual.id,
        "numero": numero,
        "nombre": pedido.nombre,
        "titular": pedido.titular_id,
        "suplente": pedido.suplente_id,
        "plazo": pedido.plazo_horas,
    }
    activos = set(conexion.scalars(ACTIVOS, datos))
    faltan = [
        campo for campo in ("titular_id", "suplente_id") if getattr(pedido, campo) not in activos
    ]
    if faltan:
        raise ReglaIncumplida(faltan)
    if actual is not None:
        # Otro nombre es otro sitio: las pendientes son avisos que siguen en el anterior.
        if pedido.nombre != actual.nombre and conexion.scalar(CON_PENDIENTES, datos):
            raise ReglaIncumplida(["nombre"])
        conexion.execute(CAMBIAR, datos)
        return Hecho(actual.id, actual.version + 1)
    creado: UUID | None = conexion.scalar(CREAR, datos)
    # Otra persona cargó ese lugar a la vez.
    if creado is None:
        raise Conflicto()
    return Hecho(creado, 1)


@router.put("/canales/{numero}", operation_id="E09_04", response_model_exclude_none=True)
def guardar_canal(
    numero: Numero,
    pedido: GuardarCanal,
    acceso: Annotated[Acceso, Depends(exigir("E09_04"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada = None,
) -> Canal:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E09_04", 200, "canal_guardado", "canal"),
        firma("E09_04", pedido, numero, version),
        lambda conexion: _guardar(conexion, acceso, numero, version, pedido),
        lambda conexion, hecho: consultas.leer_canal(conexion, acceso.agencia, hecho.recurso_id),
    )


@router.get("/ofertas/{ofertaId}/bajas", operation_id="E09_06", response_model_exclude_none=True)
def ver_bajas(
    ofertaId: UUID, acceso: Annotated[Acceso, Depends(exigir("E09_06"))], lectura: Lectura
) -> BajasDeOferta:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return consultas.leer_bajas(conexion, acceso, ofertaId)


def _confirmar(conexion: Connection, acceso: Acceso, oferta: UUID, pedido: ConfirmarBaja) -> Hecho:
    datos = {"agencia": acceso.agencia, "oferta": oferta}
    tomada = conexion.execute(OFERTA, datos).one_or_none()
    if tomada is None:
        raise HTTPException(404)
    canal = consultas.leer_canal(conexion, acceso.agencia, pedido.canal_id)
    # Ni el encargado confirma por otro: la constancia es de quien lo comprobó.
    if acceso.membresia not in (canal.titular.membresia_id, canal.suplente.membresia_id):
        raise HTTPException(403)
    if not canal.listo:
        raise ReglaIncumplida(["canal_bloqueado"])
    # Volvió a ofrecerse, o ya es otra baja que la que se estaba viendo.
    if tomada.no_se_ofrece_desde != pedido.desde:
        raise Conflicto()
    baja: UUID | None = conexion.scalar(
        CONFIRMAR,
        {
            **datos,
            "id": uuid4(),
            "canal": pedido.canal_id,
            "desde": pedido.desde,
            "resultado": pedido.resultado,
            "constancia": pedido.constancia,
            "actor": acceso.membresia,
        },
    )
    if baja is None:
        raise Conflicto()
    return Hecho(baja)


@router.post("/ofertas/{ofertaId}/bajas", operation_id="E09_05", response_model_exclude_none=True)
def confirmar_baja(
    ofertaId: UUID,
    pedido: ConfirmarBaja,
    acceso: Annotated[Acceso, Depends(exigir("E09_05"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
) -> BajaDeCanal:
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E09_05", 200, "aviso_externo_bajado", "baja_canal"),
        firma("E09_05", pedido, ofertaId),
        lambda conexion: _confirmar(conexion, acceso, ofertaId, pedido),
        lambda conexion, hecho: consultas.leer_confirmada(conexion, acceso, hecho.recurso_id),
    )
