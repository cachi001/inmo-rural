"""Contraseña temporal: generarla, saber si sigue pendiente y dar acceso a una persona.

La contraseña solo existe en la respuesta de quien la pidió. En la base queda que falta
cambiarla, quién la emitió, cuándo vence y su huella, para reconocerla sin guardarla.
"""

import hashlib
import secrets
import string
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from threading import BoundedSemaphore, Lock
from typing import Annotated, Literal
from uuid import UUID, uuid4

from fastapi import Depends, HTTPException, Request
from pydantic import Field
from sqlalchemy import Connection, text

from inmorural_api.auth.cuentas import CorreoEnUso, Cuentas, CuentasNoDisponibles
from inmorural_api.tipos import EstadoClaveTemporal, Modelo
from inmorural_comun.base import CupoAgotado, Grupo

DIAS_DE_VIGENCIA = 7
GRUPOS, LARGO_DE_GRUPO = 5, 4
# Sin los que se confunden al dictarla o copiarla a mano: 0 O o 1 l I.
SIMBOLOS = "".join(c for c in string.ascii_letters + string.digits if c not in "0Oo1lI")
SEGUNDOS_DE_TURNO = 15
# Quien espera ocupa un hilo de la API: sin un tope, muchas altas frenarían todo lo demás.
PEDIDOS_EN_TURNO = 4

PENDIENTE = text(
    "SELECT CASE WHEN vence_en > now() THEN 'vigente' ELSE 'vencida' END AS estado,"
    " vence_en, huella"
    " FROM acceso_temporal WHERE persona_id = :persona"
)
EMITIR = text(
    "INSERT INTO acceso_temporal (persona_id, agencia_id, emitida_por, vence_en, huella)"
    " VALUES (:persona, :agencia, :por, now() + make_interval(days => :dias), :huella)"
)
REEMPLAZAR = text(
    "UPDATE acceso_temporal SET emitida_por = :por,"
    " vence_en = now() + make_interval(days => :dias)"
    " WHERE persona_id = :persona AND agencia_id = :agencia"
)
# Aparte y recién cuando Clerk aceptó la nueva: hasta entonces vale la anterior.
ANOTAR_HUELLA = text(
    "UPDATE acceso_temporal SET huella = :huella"
    " WHERE persona_id = :persona AND agencia_id = :agencia"
)
REEMPLAZABLE = text(
    "SELECT 1 FROM acceso_temporal WHERE persona_id = :persona AND agencia_id = :agencia"
)
VENCIMIENTO = text("SELECT vence_en FROM acceso_temporal WHERE persona_id = :persona")
POR_IDENTIDAD = text("SELECT persona_por_identidad(:emisor, :sujeto)")
SITUACION = text("SELECT situacion_de_acceso(:persona)")
LIBERAR = text("SELECT liberar_acceso(:persona)")
YA_ESTUVO = text(
    "SELECT 1 FROM membresia WHERE agencia_id = :agencia AND persona_id = :persona LIMIT 1"
)
CREAR_PERSONA = text(
    "INSERT INTO persona (id, emisor, sujeto, nombre) VALUES (:id, :emisor, :sujeto, :nombre)"
    " ON CONFLICT DO NOTHING"
)

_turno = Lock()
_lugares = BoundedSemaphore(PEDIDOS_EN_TURNO)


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
    # Tenía pendiente una contraseña de una inmobiliaria en la que ya no está.
    retomada: bool = False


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


def huella_de(clave: str) -> str:
    """Alcanza con SHA-256: la temporal tiene unos 115 bits al azar y no se puede adivinar."""
    return hashlib.sha256(clave.encode()).hexdigest()


@dataclass(frozen=True)
class Pendiente:
    estado: EstadoClaveTemporal
    # También identifica la emisión: cada reemplazo lo cambia.
    vence_en: datetime
    huella: str

    def es_la_temporal(self, clave: str) -> bool:
        return secrets.compare_digest(huella_de(clave), self.huella)

    @property
    def emitida_en(self) -> datetime:
        """Al segundo, como las fechas de un token."""
        emitida = self.vence_en - timedelta(days=DIAS_DE_VIGENCIA)
        return emitida.replace(microsecond=0)


def pendiente(conexion: Connection, persona: UUID) -> Pendiente | None:
    """Necesita la persona fijada en la transacción."""
    fila = conexion.execute(PENDIENTE, {"persona": persona}).one_or_none()
    return None if fila is None else Pendiente(fila.estado, fila.vence_en, fila.huella)


@contextmanager
def turno() -> Iterator[None]:
    """Un alta, un reemplazo o un cambio por vez, de principio a fin.

    Dos a la vez para la misma cuenta se pisarían la contraseña. Quien espera todavía no tomó
    ninguna conexión. Vale para esta réplica: entre dos, el choque termina en 409 y se repite.
    """
    if not _lugares.acquire(blocking=False):
        raise CupoAgotado
    try:
        if not _turno.acquire(timeout=SEGUNDOS_DE_TURNO):
            raise CuentasNoDisponibles
        try:
            yield
        finally:
            _turno.release()
    finally:
        _lugares.release()


def preparar_cuenta(
    cuentas: Cuentas, lectura: Grupo, *, emisor: str, correo: str, agencia: UUID, alta: UUID
) -> CuentaLista:
    """Busca o crea la cuenta de quien se suma. Se llama en su `turno` y sin transacción abierta.

    422 si el correo tiene una cuenta que la persona no confirmó, o si todavía no terminó el
    primer ingreso que le dio otra inmobiliaria.
    """
    cuenta = cuentas.buscar(correo)
    clave = generar_clave()
    if cuenta is None:
        try:
            return CuentaLista(cuentas.crear(correo=correo, clave=clave, alta=alta), clave)
        except CorreoEnUso:
            raise HTTPException(409) from None
    with lectura.transaccion(agencia=agencia) as conexion:
        persona = conexion.scalar(POR_IDENTIDAD, {"emisor": emisor, "sujeto": cuenta.sujeto})
        datos = {"persona": persona, "agencia": agencia}
        situacion = conexion.scalar(SITUACION, datos)
        ya_estuvo = conexion.scalar(YA_ESTUVO, datos) is not None
    # Una cuenta sin persona y con la marca es de un alta que se cortó antes de guardarse:
    # nadie recibió su contraseña.
    cortada = persona is None and cuenta.alta is not None and not cuenta.correo_verificado
    if cortada or situacion == "libre":
        confirmada = situacion == "libre" and cuentas.correo_confirmado(cuenta.sujeto)
        cuentas.cambiar_clave(cuenta.sujeto, clave)
        # Ya confirmó su correo: quien la suma no puede conocer su contraseña. La anterior la sabe
        # quien la emitió, así que queda una que nadie conoce y la persona recupera la suya.
        return CuentaLista(
            cuenta.sujeto, None if confirmada else clave, retomada=situacion == "libre"
        )
    # A quien ya estuvo en esta inmobiliaria se lo reconoce sin que confirme el correo, pero solo
    # por el suyo: pudo agregar a su cuenta el de quien se está sumando.
    conocida = ya_estuvo and cuenta.correo_principal
    if situacion is None and (cuenta.correo_verificado or conocida):
        return CuentaLista(cuenta.sujeto)
    raise HTTPException(422)


def registrar_persona(
    conexion: Connection, cuenta: CuentaLista, *, emisor: str, nombre: str
) -> UUID:
    """La persona de esa cuenta, antes de vincularla. Si ya existía, conserva su nombre.

    409 si en el medio cambió la situación con la que se preparó la cuenta.
    """
    identidad = {"emisor": emisor, "sujeto": cuenta.sujeto}
    datos = identidad | {"id": uuid4(), "nombre": nombre}
    creada = conexion.execute(CREAR_PERSONA, datos).rowcount == 1
    persona: UUID = conexion.execute(POR_IDENTIDAD, identidad).scalar_one()
    if cuenta.retomada:
        if not conexion.scalar(LIBERAR, {"persona": persona}):
            raise HTTPException(409)
    # Otra alta registró esta cuenta recién creada: la contraseña que vale puede ser la suya.
    elif cuenta.clave is not None and not creada:
        raise HTTPException(409)
    # Se le emitió una contraseña temporal después de mirarla.
    elif cuenta.clave is None and conexion.scalar(SITUACION, {"persona": persona}) is not None:
        raise HTTPException(409)
    return persona


def emitir(
    conexion: Connection, cuenta: CuentaLista, *, agencia: UUID, persona: UUID, por: UUID
) -> Acceso:
    """Deja pendiente el cambio, en la transacción que crea el vínculo (después de crearlo)."""
    if cuenta.clave is None:
        return CUENTA_EXISTENTE
    datos = {"persona": persona, "agencia": agencia, "por": por, "dias": DIAS_DE_VIGENCIA}
    conexion.execute(EMITIR, datos | {"huella": huella_de(cuenta.clave)})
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

    409 si ya confirmó su correo, si ya eligió la suya o si la emitió otra inmobiliaria. Con el
    correo confirmado, quien la pide podría completar el ingreso en su lugar: la persona la
    recupera sola. Si Clerk falla, la anterior sigue sirviendo y se puede repetir.
    """
    datos = {"persona": persona, "agencia": agencia, "por": por, "dias": DIAS_DE_VIGENCIA}
    with grupo.transaccion(agencia=agencia, persona=por) as conexion:
        if conexion.execute(REEMPLAZABLE, datos).first() is None:
            raise HTTPException(409)
    # Antes de tocar nada: renovar el plazo reviviría la anterior, que conoce quien la emitió.
    if cuentas.correo_confirmado(sujeto):
        raise HTTPException(409)
    with grupo.transaccion(agencia=agencia, persona=por) as conexion:
        if conexion.execute(REEMPLAZAR, datos).rowcount == 0:
            raise HTTPException(409)
    clave = generar_clave()
    cuentas.cambiar_clave(sujeto, clave)
    # Confirmó mientras respondía Clerk: la nueva no se entrega y nadie la conoce.
    if cuentas.correo_confirmado(sujeto):
        raise HTTPException(409)
    # Si la persona eligió la suya mientras respondía Clerk, la que vale es esta, que conoce
    # quien la emitió: tiene que volver a quedar pendiente.
    nueva = datos | {"huella": huella_de(clave)}
    with grupo.transaccion(agencia=agencia, persona=por) as conexion:
        if conexion.execute(REEMPLAZAR, datos).rowcount == 0:
            conexion.execute(EMITIR, nueva)
        else:
            conexion.execute(ANOTAR_HUELLA, nueva)
        return _entregar(conexion, persona, clave)


def _entregar(conexion: Connection, persona: UUID, clave: str) -> Acceso:
    vence_en = conexion.scalar(VENCIMIENTO, {"persona": persona})
    return Acceso(tipo="clave_temporal", clave=clave, vence_en=vence_en)


def _cuentas(request: Request) -> Cuentas:
    cuentas: Cuentas = request.app.state.cuentas
    return cuentas


CuentasDeLaApi = Annotated[Cuentas, Depends(_cuentas)]
