"""Datos de la inmobiliaria y manejo de su equipo (E01_04, E01_05, E01_11 a E01_13, E01_18, E01_19).

Cada cambio toma primero la fila de la agencia: así dos bajas a la vez no la dejan sin encargado.
"""

from typing import Annotated
from uuid import UUID
from zoneinfo import available_timezones

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy import Connection, text

from inmorural_api.agencias import equipo
from inmorural_api.agencias.modelos import (
    Agencia,
    CambiarAgencia,
    CambiarMiembro,
    EstadoPlataforma,
    Miembro,
    MiembroSumado,
    PaginaMiembro,
    SumarMiembro,
)
from inmorural_api.agencias.ubicaciones import existe
from inmorural_api.auth.acceso_temporal import (
    YA_ENTREGADA,
    CuentasDeLaApi,
    emitir,
    preparar_cuenta,
    reemplazar,
    registrar_persona,
    turno,
)
from inmorural_api.auth.acceso_temporal import Acceso as AccesoEntregado
from inmorural_api.auth.dependencias import (
    Acceso,
    Configuracion,
    IdentidadVerificada,
    Persona,
    exigir,
    exigir_administrador,
)
from inmorural_api.db import comandos
from inmorural_api.db.comandos import ClaveDeOperacion, VersionEsperada
from inmorural_api.db.grupos import Escritura, Lectura, Plataforma

# «localtime» y «Factory» dependen del servidor: no dicen de qué lugar se trata.
ZONAS_HORARIAS = frozenset(available_timezones() - {"localtime", "Factory"})

AGENCIA = text(
    "SELECT id, slug, nombre, zona_horaria, estado, version, provincia_id, localidad_id,"
    " whatsapp, correo, matricula, direccion FROM agencia WHERE id = :agencia"
)
ESTADO = text("SELECT id, estado, version FROM agencia WHERE id = :agencia")
# `contacto` es la columna anterior, más corta. Se mantiene al día para poder volver atrás.
EDITAR = text(
    "UPDATE agencia SET nombre = :nombre, whatsapp = :whatsapp, correo = :correo,"
    " contacto = left(:correo, 150), zona_horaria = :zona_horaria, provincia_id = :provincia_id,"
    " localidad_id = :localidad_id, matricula = :matricula, direccion = :direccion,"
    " version = version + 1 WHERE id = :agencia"
)


def _sin_guardar(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(
    prefix="/agencias/{agenciaId}", tags=["E01"], dependencies=[Depends(_sin_guardar)]
)

_del_equipo = exigir("E01_04")
_de_plataforma = exigir_administrador("E01_04")


def _equipo_o_plataforma(
    agenciaId: UUID,
    identidad: IdentidadVerificada,
    persona: Persona,
    lectura: Lectura,
    configuracion: Configuracion,
) -> Acceso | UUID:
    """Vale el primer control que pase, cada uno completo. Si no pasa ninguno, responde el
    del equipo: no revela qué agencias hay."""
    try:
        return _del_equipo(agenciaId, identidad, persona, lectura, configuracion)
    except HTTPException as negado:
        try:
            return _de_plataforma(identidad, persona, lectura, configuracion)
        except HTTPException:
            raise negado from None


def _agencia(conexion: Connection, id_: UUID) -> Agencia:
    fila = conexion.execute(AGENCIA, {"agencia": id_}).mappings().one()
    return Agencia.model_validate(dict(fila))


@router.get("", operation_id="E01_04", response_model_exclude_none=True)
def consultar_agencia(
    agenciaId: UUID,
    quien: Annotated[Acceso | UUID, Depends(_equipo_o_plataforma)],
    lectura: Lectura,
    plataforma: Plataforma,
) -> Agencia | EstadoPlataforma:
    if isinstance(quien, Acceso):
        with lectura.transaccion(agencia=quien.agencia, persona=quien.persona) as conexion:
            return _agencia(conexion, quien.agencia)
    with plataforma.transaccion(agencia=agenciaId, persona=quien) as conexion:
        fila = conexion.execute(ESTADO, {"agencia": agenciaId}).mappings().one_or_none()
    if fila is None:
        raise HTTPException(404)
    return EstadoPlataforma.model_validate(dict(fila))


@router.put("", operation_id="E01_05", response_model_exclude_none=True)
def editar_agencia(
    cambio: CambiarAgencia,
    acceso: Annotated[Acceso, Depends(exigir("E01_05"))],
    clave: ClaveDeOperacion,
    version: VersionEsperada,
    escritura: Escritura,
) -> Agencia:
    if cambio.zona_horaria not in ZONAS_HORARIAS:
        raise equipo.dato_invalido("zona_horaria")
    if not existe(cambio.provincia_id, cambio.localidad_id):
        raise equipo.dato_invalido("localidad_id")
    datos = cambio.model_dump()
    pedido = _pedido(acceso, clave, "E01_05", [version, datos])
    with escritura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        actual = equipo.tomar_agencia(conexion, acceso)
        if comandos.previo(conexion, pedido) is None:
            if actual != version:
                raise HTTPException(409)
            equipo.exigir_a_cargo(conexion, acceso)
            conexion.execute(EDITAR, datos | {"agencia": acceso.agencia})
            comandos.confirmar(
                conexion,
                pedido,
                tipo="agencia_editada",
                recurso="agencia",
                recurso_id=acceso.agencia,
                version=version + 1,
            )
        return _agencia(conexion, acceso.agencia)


@router.get("/miembros", operation_id="E01_11", response_model_exclude_none=True)
def listar_miembros(
    acceso: Annotated[Acceso, Depends(exigir("E01_11"))],
    lectura: Lectura,
    cursor: UUID | None = None,
    limite: Annotated[int, Query(ge=1, le=100)] = 25,
) -> PaginaMiembro:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        miembros, siguiente = equipo.pagina(conexion, acceso, cursor, limite)
    return PaginaMiembro(items=miembros, siguiente=str(siguiente) if siguiente else None)


@router.get("/miembros/{miembroId}", operation_id="E01_12", response_model_exclude_none=True)
def consultar_miembro(
    miembroId: UUID, acceso: Annotated[Acceso, Depends(exigir("E01_12"))], lectura: Lectura
) -> Miembro:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return equipo.miembro(conexion, acceso, miembroId)


@router.post(
    "/miembros/{miembroId}/cambios", operation_id="E01_13", response_model_exclude_none=True
)
def cambiar_miembro(
    miembroId: UUID,
    cambio: CambiarMiembro,
    acceso: Annotated[Acceso, Depends(exigir("E01_13"))],
    clave: ClaveDeOperacion,
    version: VersionEsperada,
    escritura: Escritura,
) -> Miembro:
    if (cambio.accion == "perfil") != (cambio.perfil is not None):
        raise equipo.dato_invalido("perfil")
    pedido = _pedido(acceso, clave, "E01_13", [miembroId, version, cambio.model_dump()])
    with escritura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        equipo.tomar_agencia(conexion, acceso)
        if comandos.previo(conexion, pedido) is None:
            nueva = equipo.cambiar(conexion, acceso, miembroId, cambio, version)
            comandos.confirmar(
                conexion,
                pedido,
                tipo=f"miembro_{cambio.accion}",
                recurso="membresia",
                recurso_id=miembroId,
                version=nueva,
            )
        return equipo.miembro(conexion, acceso, miembroId)


@router.post("/miembros", operation_id="E01_18", status_code=201, response_model_exclude_none=True)
def sumar_miembro(
    alta: SumarMiembro,
    acceso: Annotated[Acceso, Depends(exigir("E01_18"))],
    clave: ClaveDeOperacion,
    configuracion: Configuracion,
    lectura: Lectura,
    escritura: Escritura,
    cuentas: CuentasDeLaApi,
) -> MiembroSumado:
    emisor = configuracion.emisor
    pedido = _pedido(acceso, clave, "E01_18", alta.model_dump())
    with turno():
        with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
            if previo := comandos.previo(conexion, pedido):
                sumado = equipo.miembro(conexion, acceso, previo.recurso)
                return MiembroSumado(miembro=sumado, acceso=YA_ENTREGADA)
        # Antes de preparar la cuenta: a quien ya está no se le toca nada.
        cuenta = cuentas.buscar(alta.correo)
        if cuenta is not None:
            with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
                if equipo.ya_esta(conexion, acceso, emisor, cuenta.sujeto):
                    raise HTTPException(409)
        lista = preparar_cuenta(
            cuentas,
            lectura,
            emisor=emisor,
            correo=alta.correo,
            agencia=acceso.agencia,
            alta=clave,
        )
        with escritura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
            equipo.tomar_agencia(conexion, acceso)
            equipo.exigir_a_cargo(conexion, acceso)
            persona = registrar_persona(conexion, lista, emisor=emisor, nombre=alta.nombre)
            id_ = equipo.vincular(conexion, acceso, persona, alta.perfil)
            entregado = emitir(
                conexion, lista, agencia=acceso.agencia, persona=persona, por=acceso.persona
            )
            comandos.confirmar(
                conexion,
                pedido,
                tipo="miembro_sumado",
                recurso="membresia",
                recurso_id=id_,
                version=1,
                codigo=201,
            )
            sumado = equipo.miembro(conexion, acceso, id_)
    return MiembroSumado(miembro=sumado, acceso=entregado)


@router.post("/miembros/{miembroId}/clave", operation_id="E01_19", response_model_exclude_none=True)
def reemplazar_clave(
    miembroId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E01_19"))],
    clave: ClaveDeOperacion,
    lectura: Lectura,
    escritura: Escritura,
    cuentas: CuentasDeLaApi,
) -> AccesoEntregado:
    pedido = _pedido(acceso, clave, "E01_19", miembroId)
    with turno():
        with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
            if comandos.previo(conexion, pedido):
                return YA_ENTREGADA
            datos = {"agencia": acceso.agencia, "miembro": miembroId}
            vinculo = conexion.execute(equipo.SUJETO, datos).one_or_none()
        if vinculo is None:
            raise HTTPException(404)
        if vinculo.estado == "revocada":
            raise HTTPException(409)
        entregado = reemplazar(
            escritura,
            cuentas,
            sujeto=vinculo.sujeto,
            agencia=acceso.agencia,
            persona=vinculo.persona_id,
            por=acceso.persona,
        )
        # Después de Clerk: si falla, repetir el pedido genera otra en vez de darla por entregada.
        with escritura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
            # Si dejó de ser encargado en el medio, no recibe la contraseña.
            equipo.tomar_agencia(conexion, acceso)
            equipo.exigir_a_cargo(conexion, acceso)
            comandos.confirmar(
                conexion,
                pedido,
                tipo="clave_temporal_reemplazada",
                recurso="membresia",
                recurso_id=miembroId,
                version=vinculo.version,
            )
    return entregado


def _pedido(acceso: Acceso, clave: UUID, operacion: str, intencion: object) -> comandos.Pedido:
    return comandos.Pedido(
        agencia=acceso.agencia,
        persona=acceso.persona,
        clave=clave,
        operacion=operacion,
        intencion=intencion,
        actor=acceso.membresia,
    )
