"""Valida el token de sesión con la clave pública, sin llamar a Clerk."""

from collections.abc import Mapping
from dataclasses import dataclass

import jwt

from inmorural_api.auth.configuracion import ConfiguracionClerk

# Diferencia de reloj tolerada entre Clerk y el servidor.
SEGUNDOS_DE_MARGEN = 5
OBLIGATORIOS = ["exp", "nbf", "iss", "sub", "azp"]


class TokenInvalido(Exception):
    """Sin detalle a propósito: no se informa ni se registra qué falló."""


@dataclass(frozen=True)
class Identidad:
    emisor: str
    sujeto: str
    segundo_factor: bool


def _verifico_segundo_factor(datos: Mapping[str, object]) -> bool:
    """`fva` son los minutos desde cada factor; -1 significa que no se verificó."""
    edades = datos.get("fva")
    if not isinstance(edades, list) or len(edades) != 2:
        return False
    segundo = edades[1]
    return type(segundo) is int and segundo >= 0


def verificar(token: str, configuracion: ConfiguracionClerk) -> Identidad:
    try:
        datos = jwt.decode(
            token,
            configuracion.clave_publica,
            # Lista cerrada: el token no elige cómo se lo verifica.
            algorithms=["RS256"],
            issuer=configuracion.emisor,
            leeway=SEGUNDOS_DE_MARGEN,
            options={"require": OBLIGATORIOS},
        )
    except jwt.InvalidTokenError:
        raise TokenInvalido from None
    origen, sujeto = datos["azp"], datos["sub"]
    if not isinstance(origen, str) or origen not in configuracion.origenes or not sujeto:
        raise TokenInvalido
    # Clerk marca así una sesión a la que le falta un paso para quedar iniciada.
    if datos.get("sts") == "pending":
        raise TokenInvalido
    return Identidad(configuracion.emisor, sujeto, _verifico_segundo_factor(datos))
