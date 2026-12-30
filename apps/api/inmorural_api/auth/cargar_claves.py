"""Pasa las claves de Clerk a sus volúmenes: `python -m inmorural_api.auth.cargar_claves`.

Lee por la entrada estándar un archivo con `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY` y
`CLERK_SECRET_KEY`, deriva el emisor y baja una vez su clave pública. Si trae
`ESRI_API_KEY`, opcional, la deja para la web (imagen del recorrido 3D). No escribe
ningún valor en pantalla ni en registros. Lo llama `infra/cargar-claves-clerk.sh`.
"""

import base64
import binascii
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from jwt.algorithms import RSAAlgorithm

from inmorural_api.auth.administrador import USUARIO_DE_CLERK
from inmorural_api.auth.configuracion import CLAVE_PUBLICA, EMISOR

PUBLICABLE = "NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY"
SECRETA = "CLERK_SECRET_KEY"
CORREO_ADMIN = "INMORURAL_ADMIN_CORREO"
MAPA = "ESRI_API_KEY"
FORMA_DEL_MAPA = re.compile(r"[A-Za-z0-9._~+/=-]+")
# De prueba: Clerk no envía nada y acepta siempre el código 424242.
CORREO_ADMIN_DE_ENSAYO = "admin+clerk_test@example.com"
API_DE_CLERK = "https://api.clerk.com/v1/users"
FORMAS = {
    PUBLICABLE: re.compile(r"pk_(test|live)_[A-Za-z0-9+/=]+"),
    SECRETA: re.compile(r"sk_(test|live)_[A-Za-z0-9]+"),
}
DOMINIO = re.compile(r"[a-z0-9-]+(\.[a-z0-9-]+)+", re.IGNORECASE)
SEGUNDOS_DE_ESPERA = 10


class CargaFallida(RuntimeError):
    """El mensaje nombra qué falta o falló, nunca un valor."""


def leer_variables(contenido: str) -> dict[str, str]:
    """Solo las dos claves; lo demás del archivo se ignora."""
    halladas: dict[str, str] = {}
    for linea in contenido.splitlines():
        nombre, separador, valor = linea.strip().removeprefix("export ").partition("=")
        if separador and nombre.strip() in FORMAS:
            halladas[nombre.strip()] = valor.strip().strip("\"'")
    for nombre, forma in FORMAS.items():
        if not forma.fullmatch(halladas.get(nombre, "")):
            raise CargaFallida(f"Falta {nombre} en el archivo, o no tiene la forma esperada")
    return halladas


def correo_de_administracion(contenido: str) -> str:
    for linea in contenido.splitlines():
        nombre, separador, valor = linea.strip().removeprefix("export ").partition("=")
        if separador and nombre.strip() == CORREO_ADMIN:
            return valor.strip().strip("\"'") or CORREO_ADMIN_DE_ENSAYO
    return CORREO_ADMIN_DE_ENSAYO


def clave_del_mapa(contenido: str) -> str:
    """La de Esri, o nada: sin ella el recorrido usa fuentes abiertas."""
    for linea in contenido.splitlines():
        nombre, separador, valor = linea.strip().removeprefix("export ").partition("=")
        if separador and nombre.strip() == MAPA:
            clave = valor.strip().strip("\"'")
            if clave and not FORMA_DEL_MAPA.fullmatch(clave):
                raise CargaFallida(f"{MAPA} no tiene la forma esperada")
            return clave
    return ""


def asegurar_administrador(secreta: str, correo: str) -> str:
    """Busca el usuario de ese correo en Clerk y, si no está, lo crea sin contraseña."""
    cabeceras = {
        "Authorization": f"Bearer {secreta}",
        "Content-Type": "application/json",
        "User-Agent": "inmorural",
    }
    consulta = f"{API_DE_CLERK}?{urllib.parse.urlencode({'email_address': correo})}"
    halladas = _pedir(urllib.request.Request(consulta, headers=cabeceras))  # noqa: S310
    # Se comprueba el correo: la administración no se le da a quien no sea.
    for usuario in halladas if isinstance(halladas, list) else []:
        if correo in {e["email_address"] for e in usuario["email_addresses"]}:
            return str(usuario["id"])
    cuerpo = json.dumps({"email_address": [correo], "skip_password_requirement": True})
    nueva = _pedir(urllib.request.Request(API_DE_CLERK, data=cuerpo.encode(), headers=cabeceras))
    if not isinstance(nueva, dict):
        raise CargaFallida("Clerk no devolvió la cuenta de administración")
    return str(nueva["id"])


def _pedir(pedido: urllib.request.Request) -> object:
    with urllib.request.urlopen(pedido, timeout=SEGUNDOS_DE_ESPERA) as respuesta:  # noqa: S310
        datos: object = json.loads(respuesta.read(1_000_000))
    return datos


def emisor_de(publicable: str) -> str:
    """La dirección de la instancia viene codificada dentro de la clave publicable."""
    codificado = publicable.split("_", 2)[2]
    try:
        dominio = base64.b64decode(codificado + "=" * (-len(codificado) % 4)).decode().rstrip("$")
    except binascii.Error, UnicodeDecodeError:
        raise CargaFallida(f"{PUBLICABLE} no tiene la forma esperada") from None
    if not DOMINIO.fullmatch(dominio):
        raise CargaFallida(f"{PUBLICABLE} no tiene la forma esperada")
    return f"https://{dominio}"


def pem_de(jwks: bytes) -> str:
    """La única clave RSA de firma publicada, en formato PEM."""
    claves = [
        c
        for c in json.loads(jwks)["keys"]
        if c.get("kty") == "RSA" and c.get("use", "sig") == "sig"
    ]
    if len(claves) != 1:
        raise CargaFallida("Se esperaba una sola clave de firma publicada por Clerk")
    clave = RSAAlgorithm.from_jwk(claves[0])
    if not isinstance(clave, RSAPublicKey):
        raise CargaFallida("Clerk no publicó una clave pública")
    return clave.public_bytes(Encoding.PEM, PublicFormat.SubjectPublicKeyInfo).decode()


def bajar_jwks(emisor: str) -> bytes:
    # La dirección es siempre https: la arma `emisor_de`.
    pedido = urllib.request.Request(  # noqa: S310
        f"{emisor}/.well-known/jwks.json", headers={"User-Agent": "inmorural"}
    )
    with urllib.request.urlopen(pedido, timeout=SEGUNDOS_DE_ESPERA) as respuesta:  # noqa: S310
        contenido: bytes = respuesta.read(65_536)
    return contenido


def _escribir(ruta: Path, valor: str) -> None:
    nueva = ruta.with_name(f"{ruta.name}.nueva")
    nueva.unlink(missing_ok=True)
    nueva.write_text(valor, encoding="utf-8")
    # El servicio que la lee no usa root, y su número de usuario cambia según la imagen.
    nueva.chmod(0o444)
    nueva.replace(ruta)


def guardar(
    destino: Path,
    variables: dict[str, str],
    emisor: str,
    pem: str,
    administrador: str,
    mapa: str = "",
) -> None:
    """`destino` tiene una carpeta por volumen: api, gestion, web y ensayo."""
    _escribir(destino / "api" / EMISOR, emisor)
    _escribir(destino / "api" / CLAVE_PUBLICA, pem)
    _escribir(destino / "api" / USUARIO_DE_CLERK, administrador)
    _escribir(destino / "web" / "clerk_clave_publicable", variables[PUBLICABLE])
    for carpeta in ("web", "gestion"):
        _escribir(destino / carpeta / "clerk_clave_secreta", variables[SECRETA])
    if mapa:
        _escribir(destino / "web" / "esri_api_key", mapa)
    else:
        (destino / "web" / "esri_api_key").unlink(missing_ok=True)
    # Con claves reales, la privada de ensayo no sirve y no tiene que quedar.
    (destino / "ensayo" / "clerk_clave_privada").unlink(missing_ok=True)


def main(destino: Path = Path("/destino")) -> int:
    try:
        contenido = sys.stdin.read()
        variables = leer_variables(contenido)
        mapa = clave_del_mapa(contenido)
        emisor = emisor_de(variables[PUBLICABLE])
        pem = pem_de(bajar_jwks(emisor))
        correo = correo_de_administracion(contenido)
        administrador = asegurar_administrador(variables[SECRETA], correo)
        guardar(destino, variables, emisor, pem, administrador, mapa)
    except CargaFallida as error:
        sys.stderr.write(f"{error}. No se cambió nada.\n")
        return 1
    except Exception as error:
        # Solo la clase: el texto de un error puede traer parte de un valor.
        sys.stderr.write(f"No se pudieron cargar las claves ({type(error).__name__}).\n")
        return 1
    sys.stdout.write("Claves de Clerk cargadas.\n")
    sys.stdout.write("Clave de Esri cargada.\n" if mapa else f"Sin {MAPA}: fuentes abiertas.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
