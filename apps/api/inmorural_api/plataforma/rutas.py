"""Solicitudes de alta y administración de inmobiliarias (E01_02, 03, 14 a 17 y 21)."""

from functools import cache
from typing import Annotated
from uuid import UUID, uuid4
from zoneinfo import available_timezones

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy import text

from inmorural_api.agencias.ubicaciones import existe
from inmorural_api.auth.acceso_temporal import Acceso, CuentasDeLaApi
from inmorural_api.auth.dependencias import Configuracion, exigir_administrador
from inmorural_api.db import comandos
from inmorural_api.db.comandos import ClaveDeOperacion, Pedido, VersionEsperada
from inmorural_api.db.grupos import Escritura, Lectura, Plataforma
from inmorural_api.plataforma import consultas
from inmorural_api.plataforma.altas import Aprobacion, dar_alta, reemplazar_inicial
from inmorural_api.plataforma.consultas import campo_invalido
from inmorural_api.plataforma.esquemas import (
    AltaAgencia,
    AltaRealizada,
    CambiarEstado,
    EstadoPlataforma,
    FiltroDeAgencias,
    FiltroDeSolicitudes,
    PaginaAgenciaAdministrada,
    PaginaSolicitud,
    ResolverSolicitud,
    SolicitarAlta,
    SolicitudRecibida,
    SolicitudResuelta,
)
from inmorural_comun.base import Grupo

# Sin destino en el conflicto: la API no puede leer la tabla, ni para saber cuál hubo.
RECIBIR = text(
    "INSERT INTO solicitud_alta (id, nombre, slug, provincia_id, localidad_id, whatsapp, correo,"
    " matricula, encargado_nombre, encargado_correo) VALUES (:id, :nombre, :slug, :provincia_id,"
    " :localidad_id, :whatsapp, :correo, :matricula, :encargado_nombre, :encargado_correo)"
    " ON CONFLICT DO NOTHING"
)
RECHAZAR = text(
    "UPDATE solicitud_alta SET estado = 'rechazada', version = version + 1, motivo = :motivo,"
    " resuelta_en = now(), resuelta_por = :por"
    " WHERE id = :id AND version = :version AND estado = 'pendiente'"
)
# Los cambios de equipo bloquean la misma fila: nadie quita al último encargado en el medio.
BLOQUEAR = text("SELECT estado, version FROM agencia WHERE id = :id FOR UPDATE")
HAY_ENCARGADO = text("SELECT tiene_encargado_activo(:id)")
CAMBIAR_ESTADO = text(
    "UPDATE agencia SET estado = :estado, motivo_estado = :motivo, version = version + 1"
    " WHERE id = :id"
)


def _sin_copias(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(tags=["E01"], dependencies=[Depends(_sin_copias)])


@cache
def _zonas() -> frozenset[str]:
    return frozenset(available_timezones())


def _validar_localidad(datos: SolicitarAlta) -> None:
    if not existe(datos.provincia_id, datos.localidad_id):
        raise campo_invalido("localidad_id")


@router.post("/solicitudes", operation_id="E01_14", status_code=202)
def pedir_alta(datos: SolicitarAlta, escritura: Escritura) -> SolicitudRecibida:
    """Pública. Responde igual si el correo ya tenía una pendiente o la dirección está ocupada."""
    _validar_localidad(datos)
    valores = datos.model_dump(exclude={"encargado"}) | {
        "id": uuid4(),
        "encargado_nombre": datos.encargado.nombre,
        "encargado_correo": datos.encargado.correo,
    }
    with escritura.transaccion() as conexion:
        conexion.execute(RECIBIR, valores)
    return SolicitudRecibida()


@router.get("/solicitudes", operation_id="E01_15", response_model_exclude_none=True)
def ver_solicitudes(
    filtro: Annotated[FiltroDeSolicitudes, Query()],
    persona: Annotated[UUID, Depends(exigir_administrador("E01_15"))],
    plataforma: Plataforma,
) -> PaginaSolicitud:
    with plataforma.transaccion(persona=persona) as conexion:
        return consultas.listar_solicitudes(conexion, filtro)


@router.post(
    "/solicitudes/{solicitudId}/resolucion",
    operation_id="E01_16",
    response_model_exclude_none=True,
)
def resolver(
    solicitudId: UUID,
    datos: ResolverSolicitud,
    clave: ClaveDeOperacion,
    version: VersionEsperada,
    persona: Annotated[UUID, Depends(exigir_administrador("E01_16"))],
    plataforma: Plataforma,
    lectura: Lectura,
    cuentas: CuentasDeLaApi,
    configuracion: Configuracion,
) -> SolicitudResuelta:
    if datos.decision == "rechazar":
        if datos.motivo is None:
            raise campo_invalido("motivo")
        for campo in ("agencia_id", "slug"):
            if getattr(datos, campo) is not None:
                raise campo_invalido(campo)
        return _rechazar(plataforma, solicitudId, version, datos.motivo, persona)
    if datos.motivo is not None:
        raise campo_invalido("motivo")
    if datos.agencia_id is None:
        raise campo_invalido("agencia_id")
    if datos.slug is None:
        raise campo_invalido("slug")
    alta = dar_alta(
        plataforma,
        lectura,
        cuentas,
        emisor=configuracion.emisor,
        pedido=Pedido(
            datos.agencia_id, persona, clave, "E01_16", [solicitudId, version, datos.slug]
        ),
        origen=Aprobacion(solicitudId, version, datos.slug),
    )
    return SolicitudResuelta(solicitud=alta.solicitud, agencia=alta.agencia, acceso=alta.acceso)


def _rechazar(
    plataforma: Grupo, id_: UUID, version: int, motivo: str, persona: UUID
) -> SolicitudResuelta:
    """Sin inmobiliaria no hay dónde guardar un comando: repetirlo da 409 por la versión."""
    valores = {"id": id_, "version": version, "motivo": motivo, "por": persona}
    with plataforma.transaccion(persona=persona) as conexion:
        cambiadas = conexion.execute(RECHAZAR, valores).rowcount
        solicitud = consultas.solicitud(conexion, id_)
        if solicitud is None:
            raise HTTPException(404)
        if cambiadas == 0:
            raise HTTPException(409)
        return SolicitudResuelta(solicitud=solicitud)


@router.get("/agencias", operation_id="E01_17", response_model_exclude_none=True)
def ver_agencias(
    filtro: Annotated[FiltroDeAgencias, Query()],
    persona: Annotated[UUID, Depends(exigir_administrador("E01_17"))],
    plataforma: Plataforma,
) -> PaginaAgenciaAdministrada:
    with plataforma.transaccion(persona=persona) as conexion:
        return consultas.listar_agencias(conexion, filtro)


@router.post("/agencias", operation_id="E01_02", status_code=201, response_model_exclude_none=True)
def registrar(
    datos: AltaAgencia,
    clave: ClaveDeOperacion,
    persona: Annotated[UUID, Depends(exigir_administrador("E01_02"))],
    plataforma: Plataforma,
    lectura: Lectura,
    cuentas: CuentasDeLaApi,
    configuracion: Configuracion,
) -> AltaRealizada:
    _validar_localidad(datos)
    if datos.zona_horaria not in _zonas():
        raise campo_invalido("zona_horaria")
    alta = dar_alta(
        plataforma,
        lectura,
        cuentas,
        emisor=configuracion.emisor,
        pedido=Pedido(datos.id, persona, clave, "E01_02", datos.model_dump(mode="json")),
        origen=datos,
    )
    return AltaRealizada(agencia=alta.agencia, acceso=alta.acceso)


@router.put("/agencias/{agenciaId}/estado", operation_id="E01_03")
def cambiar_estado(
    agenciaId: UUID,
    datos: CambiarEstado,
    clave: ClaveDeOperacion,
    version: VersionEsperada,
    persona: Annotated[UUID, Depends(exigir_administrador("E01_03"))],
    plataforma: Plataforma,
) -> EstadoPlataforma:
    pedido = Pedido(agenciaId, persona, clave, "E01_03", [version, datos.model_dump(mode="json")])
    with plataforma.transaccion(agencia=agenciaId, persona=persona) as conexion:
        actual = conexion.execute(BLOQUEAR, {"id": agenciaId}).one_or_none()
        if actual is None:
            raise HTTPException(404)
        previo = comandos.previo(conexion, pedido)
        if previo is not None:
            return EstadoPlataforma(id=agenciaId, estado=datos.estado, version=previo.version)
        if actual.version != version or actual.estado == datos.estado:
            raise HTTPException(409)
        if datos.estado == "activa" and not conexion.scalar(HAY_ENCARGADO, {"id": agenciaId}):
            raise HTTPException(422)
        conexion.execute(CAMBIAR_ESTADO, {"id": agenciaId, **datos.model_dump()})
        comandos.confirmar(
            conexion,
            pedido,
            tipo="agencia_suspendida" if datos.estado == "suspendida" else "agencia_reactivada",
            recurso="agencia",
            recurso_id=agenciaId,
            version=version + 1,
        )
    return EstadoPlataforma(id=agenciaId, estado=datos.estado, version=version + 1)


@router.post(
    "/agencias/{agenciaId}/clave-inicial", operation_id="E01_21", response_model_exclude_none=True
)
def reemplazar_clave_inicial(
    agenciaId: UUID,
    clave: ClaveDeOperacion,
    persona: Annotated[UUID, Depends(exigir_administrador("E01_21"))],
    plataforma: Plataforma,
    cuentas: CuentasDeLaApi,
) -> Acceso:
    pedido = Pedido(agenciaId, persona, clave, "E01_21", str(agenciaId))
    return reemplazar_inicial(plataforma, cuentas, pedido)
