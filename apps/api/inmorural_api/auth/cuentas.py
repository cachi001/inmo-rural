"""Cuentas en Clerk: el único lugar que usa su clave secreta.

Con esa clave se puede tomar cualquier cuenta. Por eso este módulo ofrece seis acciones
cerradas y ninguna forma de pedir otra cosa. Los errores no llevan texto de Clerk: puede
repetir el correo o la contraseña.
"""

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Mapping
from dataclasses import dataclass, field
from http.client import HTTPException
from pathlib import Path
from threading import Lock
from typing import Protocol
from urllib.parse import urlsplit
from uuid import UUID, uuid4

from inmorural_comun.secretos import leer_secreto
from inmorural_comun.telemetria import registro, tramo

API = "https://api.clerk.com/v1"
DIRECTORIO = "/run/clerk-gestion"
CLAVE_SECRETA = "clerk_clave_secreta"
FORMA_DE_CLAVE = re.compile(r"sk_(test|live)_[A-Za-z0-9]+")
SEGUNDOS_DE_ESPERA = 5
MAXIMO_DE_RESPUESTA = 1_000_000
CORREO_EN_USO = frozenset({"form_identifier_exists", "email_address_exists"})
OTROS_MEDIOS = (
    "phone_numbers",
    "web3_wallets",
    "passkeys",
    "external_accounts",
    "saml_accounts",
    "enterprise_accounts",
    "totp_enabled",
    "backup_code_enabled",
)
# Dato privado de la cuenta: qué alta la creó. Permite reconocerla si el alta se cortó.
MARCA = "inmorural_alta"


class CuentasNoDisponibles(RuntimeError):
    """Clerk no respondió, o respondió algo que no permite seguir."""


class CorreoEnUso(RuntimeError):
    """Otra cuenta tomó ese correo entre la búsqueda y la creación."""


class ClaveNoAdmitida(RuntimeError):
    """La contraseña no cumple las reglas o figura en una filtración."""


@dataclass(frozen=True)
class Cuenta:
    sujeto: str
    # Solo si lo confirmó la propia persona. Uno cargado por la API no prueba de quién es.
    correo_verificado: bool
    alta: UUID | None
    # Cualquiera puede agregar a su cuenta un correo ajeno sin confirmar.
    correo_principal: bool = True


class Cuentas(Protocol):
    def buscar(self, correo: str) -> Cuenta | None:
        """La cuenta con ese correo exacto, verificado o no."""

    def crear(self, *, correo: str, clave: str, alta: UUID) -> str:
        """Crea la cuenta con el correo sin verificar y devuelve su sujeto."""

    def cambiar_clave(self, sujeto: str, clave: str) -> None:
        """Pone la contraseña y cierra todas las sesiones, también la que lo pide."""

    def es_la_actual(self, sujeto: str, clave: str) -> bool:
        """Indica si esa es la contraseña vigente."""

    def tiene_otros_medios(self, sujeto: str) -> bool:
        """Indica si se puede ingresar con algo más que su único correo y su contraseña."""

    def correo_confirmado(self, sujeto: str) -> bool:
        """Indica si la persona confirmó su correo principal con un código que le llegó ahí."""


class _SinRedireccion(urllib.request.HTTPRedirectHandler):
    """Seguir una redirección podría llevar la clave a otro sitio."""

    def redirect_request(self, *_: object) -> None:
        return None


@dataclass(frozen=True)
class _Respuesta:
    estado: int
    datos: object

    @property
    def codigos(self) -> frozenset[str]:
        """Los códigos de error, sin sus textos."""
        errores = self.datos.get("errors") if isinstance(self.datos, Mapping) else None
        if not isinstance(errores, list):
            return frozenset()
        return frozenset(str(e.get("code")) for e in errores if isinstance(e, Mapping))

    def exigir_exito(self) -> None:
        if self.estado == 200:
            return
        if self.codigos & CORREO_EN_USO:
            raise CorreoEnUso
        if any(codigo.startswith("form_password") for codigo in self.codigos):
            raise ClaveNoAdmitida
        raise CuentasNoDisponibles


@dataclass(frozen=True)
class CuentasDeClerk:
    clave_secreta: str = field(repr=False)
    api: str = API
    espera: float = SEGUNDOS_DE_ESPERA

    def buscar(self, correo: str) -> Cuenta | None:
        consulta = urllib.parse.urlencode({"email_address": correo})
        respuesta = self._pedir("buscar", "GET", f"/users?{consulta}")
        respuesta.exigir_exito()
        datos = respuesta.datos
        usuarios = datos.get("data") if isinstance(datos, Mapping) else datos
        if not isinstance(usuarios, list):
            raise CuentasNoDisponibles
        halladas = [c for u in usuarios if (c := _cuenta(u, correo)) is not None]
        # Un correo sin verificar puede figurar en más de una cuenta.
        return max(halladas, key=lambda c: (c.correo_verificado, c.correo_principal), default=None)

    def crear(self, *, correo: str, clave: str, alta: UUID) -> str:
        respuesta = self._pedir(
            "crear",
            "POST",
            "/users",
            {
                "email_address": [correo],
                # Sin esto Clerk lo da por verificado, y quien da el alta podría quedarse
                # con la cuenta de otra persona.
                "email_address_identification_status": ["reserved"],
                "password": clave,
                "private_metadata": {MARCA: str(alta)},
            },
        )
        respuesta.exigir_exito()
        sujeto = respuesta.datos.get("id") if isinstance(respuesta.datos, Mapping) else None
        if not isinstance(sujeto, str) or not sujeto:
            raise CuentasNoDisponibles
        return sujeto

    def cambiar_clave(self, sujeto: str, clave: str) -> None:
        self._pedir(
            "cambiar_clave",
            "PATCH",
            _ruta(sujeto),
            {"password": clave, "sign_out_of_other_sessions": True},
        ).exigir_exito()

    def es_la_actual(self, sujeto: str, clave: str) -> bool:
        respuesta = self._pedir(
            "comprobar_clave", "POST", f"{_ruta(sujeto)}/verify_password", {"password": clave}
        )
        # 422: no coincide. 400: la cuenta no tiene contraseña.
        if respuesta.estado in {400, 422}:
            return False
        respuesta.exigir_exito()
        return True

    def tiene_otros_medios(self, sujeto: str) -> bool:
        respuesta = self._pedir("ver", "GET", _ruta(sujeto))
        respuesta.exigir_exito()
        usuario = respuesta.datos
        if not isinstance(usuario, Mapping):
            raise CuentasNoDisponibles
        correos = usuario.get("email_addresses")
        if not isinstance(correos, list):
            raise CuentasNoDisponibles
        return len(correos) != 1 or any(usuario.get(medio) for medio in OTROS_MEDIOS)

    def correo_confirmado(self, sujeto: str) -> bool:
        respuesta = self._pedir("ver_correo", "GET", _ruta(sujeto))
        respuesta.exigir_exito()
        usuario = respuesta.datos
        if not isinstance(usuario, Mapping):
            raise CuentasNoDisponibles
        correos = usuario.get("email_addresses")
        principal = usuario.get("primary_email_address_id")
        if not isinstance(correos, list):
            raise CuentasNoDisponibles
        return any(
            isinstance(dato, Mapping)
            and principal is not None
            and dato.get("id") == principal
            and _verificado(dato)
            for dato in correos
        )

    def _pedir(
        self, accion: str, metodo: str, ruta: str, cuerpo: Mapping[str, object] | None = None
    ) -> _Respuesta:
        pedido = urllib.request.Request(  # noqa: S310
            self.api + ruta,
            method=metodo,
            data=None if cuerpo is None else json.dumps(cuerpo).encode(),
            headers={
                "Authorization": f"Bearer {self.clave_secreta}",
                "Content-Type": "application/json",
                "User-Agent": "inmorural",
            },
        )
        abridor = urllib.request.build_opener(_SinRedireccion)
        with tramo(f"clerk.{accion}"):
            try:
                with abridor.open(pedido, timeout=self.espera) as respuesta:
                    return _Respuesta(respuesta.status, _leer(respuesta.read(MAXIMO_DE_RESPUESTA)))
            except urllib.error.HTTPError as error:
                with error:
                    return _Respuesta(error.code, _leer(error.read(MAXIMO_DE_RESPUESTA)))
            except OSError, HTTPException:
                # Sin la causa: su texto puede traer la dirección, con el correo.
                raise CuentasNoDisponibles from None


def _ruta(sujeto: str) -> str:
    return f"/users/{urllib.parse.quote(sujeto, safe='')}"


def _leer(contenido: bytes) -> object:
    try:
        datos: object = json.loads(contenido)
    except ValueError:
        return None
    return datos


def _cuenta(usuario: object, correo: str) -> Cuenta | None:
    if not isinstance(usuario, Mapping) or not isinstance(usuario.get("id"), str):
        return None
    correos = usuario.get("email_addresses")
    for dato in correos if isinstance(correos, list) else []:
        if (
            isinstance(dato, Mapping)
            and str(dato.get("email_address")).casefold() == correo.casefold()
        ):
            privados = usuario.get("private_metadata")
            marca = privados.get(MARCA) if isinstance(privados, Mapping) else None
            principal = dato.get("id") is not None and dato["id"] == usuario.get(
                "primary_email_address_id"
            )
            return Cuenta(usuario["id"], _verificado(dato), _uuid(marca), principal)
    return None


def _verificado(dato: Mapping[str, object]) -> bool:
    verificacion = dato.get("verification")
    return (
        isinstance(verificacion, Mapping)
        and verificacion.get("status") == "verified"
        and verificacion.get("strategy") != "admin"
    )


def _uuid(valor: object) -> UUID | None:
    try:
        return UUID(str(valor))
    except ValueError:
        return None


class CuentasDeEnsayo:
    """Reemplazo en memoria para el entorno sin claves reales. Nadie puede ingresar con esto."""

    def __init__(self) -> None:
        self._cuentas: dict[str, tuple[Cuenta, str]] = {}
        self._turno = Lock()
        # Las pruebas anotan acá a quien todavía no confirmó su correo.
        self.sin_confirmar: set[str] = set()

    def buscar(self, correo: str) -> Cuenta | None:
        hallada = self._cuentas.get(correo.casefold())
        return hallada[0] if hallada else None

    def crear(self, *, correo: str, clave: str, alta: UUID) -> str:
        with self._turno:
            if correo.casefold() in self._cuentas:
                raise CorreoEnUso
            cuenta = Cuenta(f"user_{uuid4().hex}", correo_verificado=False, alta=alta)
            self._cuentas[correo.casefold()] = (cuenta, clave)
            # Como en Clerk: una cuenta recién creada todavía no confirmó su correo.
            self.sin_confirmar.add(cuenta.sujeto)
        return cuenta.sujeto

    def cambiar_clave(self, sujeto: str, clave: str) -> None:
        with self._turno:
            correo, cuenta = self._de(sujeto)
            self._cuentas[correo] = (cuenta, clave)

    def es_la_actual(self, sujeto: str, clave: str) -> bool:
        return self._cuentas[self._de(sujeto)[0]][1] == clave

    def tiene_otros_medios(self, sujeto: str) -> bool:
        self._de(sujeto)
        return False

    def correo_confirmado(self, sujeto: str) -> bool:
        self._de(sujeto)
        return sujeto not in self.sin_confirmar

    def _de(self, sujeto: str) -> tuple[str, Cuenta]:
        for correo, (cuenta, _) in self._cuentas.items():
            if cuenta.sujeto == sujeto:
                return correo, cuenta
        raise CuentasNoDisponibles


def abrir_cuentas(emisor: str) -> Cuentas:
    """La clave se exige siempre, así un entorno mal preparado no arranca."""
    directorio = Path(os.environ.get("INMORURAL_CLERK_GESTION", DIRECTORIO))
    clave = leer_secreto(CLAVE_SECRETA, directorio)
    # Dominio reservado, que solo usa el entorno de ensayo: ahí no hay a quién llamar.
    if (urlsplit(emisor).hostname or "").endswith(".invalid"):
        registro.warning("Cuentas de ensayo: no se crean usuarios en Clerk")
        return CuentasDeEnsayo()
    if not FORMA_DE_CLAVE.fullmatch(clave):
        raise ValueError(f"{CLAVE_SECRETA} no tiene la forma esperada")
    return CuentasDeClerk(clave)
