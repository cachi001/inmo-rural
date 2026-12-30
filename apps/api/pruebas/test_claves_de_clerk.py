"""Carga de las claves de Clerk, sin red: la publicada se arma en la prueba."""

import base64
import io
import json
from pathlib import Path

import pytest
from jwt.algorithms import RSAAlgorithm

from firma import Firmante
from inmorural_api.auth import cargar_claves

DOMINIO = "identidad.ensayo.invalid"
PUBLICABLE = "pk_test_" + base64.b64encode(f"{DOMINIO}$".encode()).decode()
SECRETA = "sk_test_" + "a1" * 12
ARCHIVO = f"""# comentario
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY={PUBLICABLE}
export CLERK_SECRET_KEY="{SECRETA}"
OTRA=valor
"""


def publicadas(*firmantes: Firmante) -> bytes:
    claves = [
        json.loads(RSAAlgorithm.to_jwk(f.privada.public_key())) | {"use": "sig"} for f in firmantes
    ]
    return json.dumps({"keys": claves}).encode()


def preparar(destino: Path) -> None:
    for carpeta in ("api", "gestion", "web", "ensayo"):
        (destino / carpeta).mkdir()
    (destino / "ensayo" / "clerk_clave_privada").write_text("de ensayo", encoding="utf-8")


def cargar(
    contenido: str, jwks: bytes, destino: Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[int, list[str]]:
    pedidos: list[str] = []

    def bajar(emisor: str) -> bytes:
        pedidos.append(emisor)
        return jwks

    monkeypatch.setattr(cargar_claves, "bajar_jwks", bajar)
    monkeypatch.setattr(cargar_claves, "asegurar_administrador", lambda _s, _c: "user_admin")
    monkeypatch.setattr("sys.stdin", io.StringIO(contenido))
    return cargar_claves.main(destino), pedidos


def test_deja_cada_dato_en_su_volumen_sin_mostrarlo(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    firmante = Firmante()
    preparar(tmp_path)
    codigo, pedidos = cargar(ARCHIVO, publicadas(firmante), tmp_path, monkeypatch)
    assert (codigo, pedidos) == (0, [f"https://{DOMINIO}"])
    archivos = {
        str(r.relative_to(tmp_path).as_posix()): r.read_text(encoding="utf-8")
        for r in tmp_path.rglob("*")
        if r.is_file()
    }
    assert archivos == {
        "api/clerk_emisor": f"https://{DOMINIO}",
        "api/clerk_clave_publica": firmante.pem_publico,
        "api/clerk_administrador": "user_admin",
        "web/clerk_clave_publicable": PUBLICABLE,
        "web/clerk_clave_secreta": SECRETA,
        "gestion/clerk_clave_secreta": SECRETA,
    }
    salida = capsys.readouterr()
    assert PUBLICABLE not in salida.out + salida.err
    assert SECRETA not in salida.out + salida.err


@pytest.mark.parametrize(
    ("contenido", "cantidad"),
    [
        (f"NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY={PUBLICABLE}\n", 1),
        (f"CLERK_SECRET_KEY={SECRETA}\n", 1),
        (ARCHIVO.replace(PUBLICABLE, "pk_test_bm8tZXM="), 1),
        (ARCHIVO.replace(SECRETA, "otra-cosa-secreta"), 1),
        (ARCHIVO, 0),
        (ARCHIVO, 2),
    ],
)
def test_si_algo_falta_no_cambia_nada_ni_muestra_valores(
    contenido: str,
    cantidad: int,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    preparar(tmp_path)
    jwks = publicadas(*(Firmante() for _ in range(cantidad)))
    codigo, _ = cargar(contenido, jwks, tmp_path, monkeypatch)
    assert codigo == 1
    assert [r.name for r in tmp_path.rglob("*") if r.is_file()] == ["clerk_clave_privada"]
    salida = capsys.readouterr()
    for valor in (PUBLICABLE, SECRETA, "otra-cosa-secreta"):
        assert valor not in salida.out + salida.err


@pytest.mark.parametrize(
    ("linea", "correo"),
    [
        ("", "admin+clerk_test@example.com"),
        ("INMORURAL_ADMIN_CORREO=quien@ejemplo.invalid", "quien@ejemplo.invalid"),
    ],
)
def test_el_correo_de_administracion_tiene_uno_de_ensayo(linea: str, correo: str) -> None:
    assert cargar_claves.correo_de_administracion(f"{ARCHIVO}{linea}\n") == correo


@pytest.mark.parametrize(
    ("de_quien", "elegido"),
    [("admin+clerk_test@example.com", "user_ya"), ("otra@ejemplo.invalid", "user_nuevo")],
)
def test_solo_reutiliza_la_cuenta_de_ese_correo(
    de_quien: str, elegido: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    hallado = {"id": "user_ya", "email_addresses": [{"email_address": de_quien}]}
    respuestas = iter([[hallado], {"id": "user_nuevo"}])
    monkeypatch.setattr(cargar_claves, "_pedir", lambda _: next(respuestas))
    correo = "admin+clerk_test@example.com"
    assert cargar_claves.asegurar_administrador(SECRETA, correo) == elegido


# Inventada: no es una clave de nadie.
ESRI = "clave-de-mapa.inventada_123"


@pytest.mark.parametrize(
    "linea", [f"ESRI_API_KEY={ESRI}", f'export ESRI_API_KEY="{ESRI}"'], ids=["simple", "export"]
)
def test_la_clave_del_mapa_va_solo_a_la_web_sin_mostrarla(
    linea: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    preparar(tmp_path)
    jwks = publicadas(Firmante())
    assert cargar(f"{ARCHIVO}{linea}\n", jwks, tmp_path, monkeypatch)[0] == 0
    donde = [r.relative_to(tmp_path).as_posix() for r in tmp_path.rglob("esri*")]
    assert donde == ["web/esri_api_key"]
    assert (tmp_path / "web" / "esri_api_key").read_text(encoding="utf-8") == ESRI
    salida = capsys.readouterr()
    assert ESRI not in salida.out + salida.err
    assert "Esri" in salida.out


@pytest.mark.parametrize("linea", ["", "ESRI_API_KEY="], ids=["sin-linea", "vacia"])
def test_sin_clave_del_mapa_se_carga_igual_y_se_quita_la_anterior(
    linea: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    preparar(tmp_path)
    (tmp_path / "web" / "esri_api_key").write_text("vieja", encoding="utf-8")
    jwks = publicadas(Firmante())
    assert cargar(f"{ARCHIVO}{linea}\n", jwks, tmp_path, monkeypatch)[0] == 0
    assert not (tmp_path / "web" / "esri_api_key").exists()


def test_una_clave_del_mapa_mal_escrita_no_cambia_nada(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    preparar(tmp_path)
    jwks = publicadas(Firmante())
    contenido = f"{ARCHIVO}ESRI_API_KEY=con espacios adentro\n"
    assert cargar(contenido, jwks, tmp_path, monkeypatch)[0] == 1
    assert [r.name for r in tmp_path.rglob("*") if r.is_file()] == ["clerk_clave_privada"]
    salida = capsys.readouterr()
    assert "ESRI_API_KEY" in salida.err
    assert "espacios" not in salida.out + salida.err
