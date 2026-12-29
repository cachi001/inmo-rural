"""Tokens como los de Clerk, firmados con una clave que se genera en la prueba."""

from dataclasses import dataclass, field
from pathlib import Path
from time import time

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey, generate_private_key
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

from inmorural_api.auth.configuracion import ConfiguracionClerk

EMISOR = "https://ensayo.invalid"
ORIGEN = "https://sitio.ensayo.invalid"


def _nueva() -> RSAPrivateKey:
    return generate_private_key(public_exponent=65537, key_size=2048)


@dataclass(frozen=True)
class Firmante:
    privada: RSAPrivateKey = field(default_factory=_nueva)

    @property
    def pem_publico(self) -> str:
        publica = self.privada.public_key()
        return publica.public_bytes(Encoding.PEM, PublicFormat.SubjectPublicKeyInfo).decode()

    def token(self, sujeto: str, **cambios: object) -> str:
        """Con `None` se quita un dato obligatorio."""
        ahora = int(time())
        datos: dict[str, object] = {
            "iss": EMISOR,
            "sub": sujeto,
            "azp": ORIGEN,
            "iat": ahora,
            "nbf": ahora - 10,
            "exp": ahora + 60,
        } | cambios
        limpios = {k: v for k, v in datos.items() if v is not None}
        return jwt.encode(limpios, self.privada, algorithm="RS256")

    def cabeceras(self, sujeto: str, **cambios: object) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.token(sujeto, **cambios)}"}

    def configuracion(self, *, exigir_segundo_factor: bool = False) -> ConfiguracionClerk:
        return ConfiguracionClerk(
            EMISOR, self.privada.public_key(), frozenset({ORIGEN}), exigir_segundo_factor
        )

    def instalar(self, directorio: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """Deja los archivos y las variables que la API lee al arrancar."""
        (directorio / "clerk_emisor").write_text(EMISOR, encoding="utf-8")
        (directorio / "clerk_clave_publica").write_text(self.pem_publico, encoding="utf-8")
        (directorio / "clerk_clave_secreta").write_text("sk_test_ensayo", encoding="utf-8")
        monkeypatch.setenv("INMORURAL_CLERK", str(directorio))
        monkeypatch.setenv("INMORURAL_CLERK_GESTION", str(directorio))
        monkeypatch.setenv("INMORURAL_CLERK_ORIGENES", ORIGEN)
