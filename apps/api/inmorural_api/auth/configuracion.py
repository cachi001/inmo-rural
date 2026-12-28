"""Lo que hace falta para validar una sesión de Clerk, leído una sola vez al arrancar.

El emisor y la clave pública son archivos, como los demás secretos. Las claves las
carga `infra/cargar-claves-clerk.sh`; sin eso, el entorno usa las de ensayo.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Self
from urllib.parse import urlsplit

from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey
from cryptography.hazmat.primitives.serialization import load_pem_public_key

from inmorural_comun.secretos import leer_secreto

DIRECTORIO_DE_CLERK = "/run/clerk"
EMISOR = "clerk_emisor"
CLAVE_PUBLICA = "clerk_clave_publica"


def directorio_de_clerk() -> Path:
    return Path(os.environ.get("INMORURAL_CLERK", DIRECTORIO_DE_CLERK))


def _origen(valor: str) -> str:
    partes = urlsplit(valor)
    if partes.scheme not in {"http", "https"} or not partes.netloc or partes.path not in {"", "/"}:
        raise ValueError("INMORURAL_CLERK_ORIGENES admite solo orígenes, como https://sitio")
    # El navegador no escribe el puerto habitual.
    habitual = ":443" if partes.scheme == "https" else ":80"
    return f"{partes.scheme}://{partes.netloc.lower().removesuffix(habitual)}"


def _origenes() -> frozenset[str]:
    declarados = os.environ.get("INMORURAL_CLERK_ORIGENES", "").split(",")
    origenes = frozenset(_origen(o.strip()) for o in declarados if o.strip())
    if not origenes:
        raise ValueError("Falta INMORURAL_CLERK_ORIGENES")
    return origenes


def _exigir_segundo_factor() -> bool:
    valor = os.environ.get("INMORURAL_EXIGIR_SEGUNDO_FACTOR", "").strip().lower() or "no"
    # Un valor mal escrito no puede dejar el control apagado sin aviso.
    if valor not in {"si", "no"}:
        raise ValueError("INMORURAL_EXIGIR_SEGUNDO_FACTOR admite «si» o «no»")
    return valor == "si"


@dataclass(frozen=True)
class ConfiguracionClerk:
    emisor: str
    clave_publica: RSAPublicKey
    origenes: frozenset[str]
    exigir_segundo_factor: bool = False

    @classmethod
    def leer(cls) -> Self:
        directorio = directorio_de_clerk()
        emisor = leer_secreto(EMISOR, directorio)
        clave = load_pem_public_key(leer_secreto(CLAVE_PUBLICA, directorio).encode())
        if not isinstance(clave, RSAPublicKey):
            raise ValueError("La clave pública de Clerk tiene que ser RSA")
        return cls(emisor, clave, _origenes(), _exigir_segundo_factor())
