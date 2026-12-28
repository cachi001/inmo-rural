"""Contraseña temporal: generarla, saber si sigue pendiente y dar acceso a una persona.

La contraseña solo existe en la respuesta de quien la pidió. En la base queda que falta
cambiarla, quién la emitió y cuándo vence.
"""

import secrets
import string
from dataclasses import dataclass, field
from datetime import datetime
from threading import Lock
from typing import Annotated, Literal
from uuid import UUID

from fastapi import Depends, HTTPException, Request
from pydantic import Field
from sqlalchemy import Connection, text

from inmorural_api.auth.cuentas import CorreoEnUso, Cuentas, CuentasNoDisponibles
from inmorural_api.tipos import EstadoClaveTemporal, Modelo
from inmorural_comun.base import Grupo

DIAS_DE_VIGENCIA = 7
GRUPOS, LARGO_DE_GRUPO = 5, 4
# Sin los que se confunden al dictarla o copiarla a mano: 0 O o 1 l I.
SIMBOLOS = "".join(c for c in string.ascii_letters + string.digits if c not in "0Oo1lI")
SEGUNDOS_DE_TURNO = 15

PENDIENTE = text(
    "SELECT CASE WHEN vence_en > now() THEN 'vigente' ELSE 'vencida' END AS estado, vence_en"
    " FROM acceso_temporal WHERE persona_id = :persona"
)
EMITIR = text(
    "INSERT INTO acceso_temporal (persona_id, agencia_id, emitida_por, vence_en)"
    " VALUES (:persona, :agencia, :por, now() + make_interval(days => :dias))"
)
REEMPLAZAR = text(
    "UPDATE acceso_temporal SET emitida_por = :por, vence_en = now() + make_interval(days => :dias)"
    " WHERE persona_id = :persona AND agencia_id = :agencia"
)
VENCIMIENTO = text("SELECT vence_en FROM acceso_temporal WHERE persona_id = :persona")
POR_IDENTIDAD = text("SELECT persona_por_identidad(:emisor, :sujeto)")

# Dos altas del mismo correo a la vez se pisarían la contraseña.
_turno = Lock()


class Acceso(Modelo):
    """Lo que ve, una única vez, quien da el alta."""

    tipo: Literal["clave_temporal", "cuenta_existente", "ya_entregada"]
    clave: str | None = Field(default=None, repr=False)
    vence_en: datetime | None = None


YA_ENTREGADA = Acceso(tipo="ya_entregada")
CUENTA_EXISTENTE = Acceso(tipo="cuenta_existente")


@dataclass(frozen=True)
class CuentaLista:
    """Una cuenta de Clerk preparada. Sin `clave`, la persona entra con la que ya usa."""

    sujeto: str
    clave: str | None = field(default=None, repr=False)


def generar_clave() -> str:
    """Unos 115 bits al azar, con mayúsculas, minúsculas y números."""
    while True:
        grupos = (
            "".join(secrets.choice(SIMBOLOS) for _ in range(LARGO_DE_GRUPO)) for _ in range(GRUPOS)
        )
        clave = "-".join(grupos)
        if (
            any(c.isupper() for c in clave)
            and any(c.islower() for c in clave)
            and any(c.isdigit() for c in clave)
        ):
            return clave


@dataclass(frozen=True)
class Pendiente:
    estado: EstadoClaveTemporal
    # También identifica la emisión: cada reemplazo lo cambia.
    vence_en: datetime


def pendiente(conexion: Connection, persona: UUID) -> Pendiente | None:
    """Necesita la persona fijada en la transacción."""
    fila = conexion.execute(PENDIENTE, {"persona": persona}).one_or_none()
    return None if fila is None else Pendiente(fila.estado, fila.vence_en)


def preparar_cuenta(
    cuentas: Cuentas, lectura: Grupo, *, emisor: str, correo: str, alta: UUID
) -> CuentaLista:
    """Busca o crea la cuenta de quien se suma. Se llama fuera de toda transacción.

    422 si el correo tiene una cuenta que la persona no confirmó.
    """
    if not _turno.acquire(timeout=SEGUNDOS_DE_TURNO):
        raise CuentasNoDisponibles
    try:
        cuenta = cuentas.buscar(correo)
        clave = generar_clave()
        if cuenta is None:
            try:
                return CuentaLista(cuentas.crear(correo=correo, clave=clave, alta=alta), clave)
            except CorreoEnUso:
                raise HTTPException(409) from None
        if cuenta.correo_verificado:
            return CuentaLista(cuenta.sujeto)
        with lectura.transaccion() as conexion:
            registrada = conexion.scalar(POR_IDENTIDAD, {"emisor": emisor, "sujeto": cuenta.sujeto})
        # La creó un alta que se cortó antes de guardarse: nadie recibió su contraseña.
        if cuenta.alta is not None and registrada is None:
            cuentas.cambiar_clave(cuenta.sujeto, clave)
            return CuentaLista(cuenta.sujeto, clave)
        raise HTTPException(422)
    finally:
        _turno.release()


def emitir(
    conexion: Connection, cuenta: CuentaLista, *, agencia: UUID, persona: UUID, por: UUID
) -> Acceso:
    """Deja pendiente el cambio, en la transacción que crea el vínculo (después de crearlo)."""
    if cuenta.clave is None:
        return CUENTA_EXISTENTE
    datos = {"persona": persona, "agencia": agencia, "por": por, "dias": DIAS_DE_VIGENCIA}
    conexion.execute(EMITIR, datos)
    return _entregar(conexion, persona, cuenta.clave)


def reemplazar(
    grupo: Grupo,
    cuentas: Cuentas,
    *,
    sujeto: str,
    agencia: UUID,
    persona: UUID,
    por: UUID,
) -> Acceso:
    """Otra contraseña temporal para quien no cambió la anterior.

    409 si ya eligió la suya o si la emitió otra inmobiliaria. Si Clerk falla, la anterior
    sigue sirviendo y se puede repetir.
    """
    datos = {"persona": persona, "agencia": agencia, "por": por, "dias": DIAS_DE_VIGENCIA}
    with grupo.transaccion(agencia=agencia, persona=por) as conexion:
        if conexion.execute(REEMPLAZAR, datos).rowcount == 0:
            raise HTTPException(409)
    clave = generar_clave()
    cuentas.cambiar_clave(sujeto, clave)
    # Si la persona eligió la suya mientras respondía Clerk, la que vale es esta, que conoce
    # quien la emitió: tiene que volver a quedar pendiente.
    with grupo.transaccion(agencia=agencia, persona=por) as conexion:
        if conexion.execute(REEMPLAZAR, datos).rowcount == 0:
            conexion.execute(EMITIR, datos)
        return _entregar(conexion, persona, clave)


def _entregar(conexion: Connection, persona: UUID, clave: str) -> Acceso:
    vence_en = conexion.scalar(VENCIMIENTO, {"persona": persona})
    return Acceso(tipo="clave_temporal", clave=clave, vence_en=vence_en)


def _cuentas(request: Request) -> Cuentas:
    cuentas: Cuentas = request.app.state.cuentas
    return cuentas


CuentasDeLaApi = Annotated[Cuentas, Depends(_cuentas)]
