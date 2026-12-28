from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from firma import Firmante
from inmorural_api.principal import app, origenes_permitidos
from inmorural_comun.secretos import SecretoFaltante


def test_vivo_aunque_la_base_no_responda(cliente_sin_base: TestClient) -> None:
    respuesta = cliente_sin_base.get("/salud/vivo")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "vivo"}


def test_no_listo_sin_revelar_detalles(cliente_sin_base: TestClient) -> None:
    respuesta = cliente_sin_base.get("/salud/listo")
    assert respuesta.status_code == 503
    assert respuesta.json()["code"] == "no_disponible"
    for dato in ("127.0.0.1", "inmorural@", "clave-de-prueba", "psycopg"):
        assert dato not in respuesta.text


def test_ruta_desconocida_da_404_con_formato(cliente_sin_base: TestClient) -> None:
    respuesta = cliente_sin_base.get("/api/v1/no-existe")
    assert respuesta.status_code == 404
    assert respuesta.json()["code"] == "no_encontrado"


def test_origen_ajeno_sin_autorizacion(cliente_sin_base: TestClient) -> None:
    respuesta = cliente_sin_base.get("/salud/vivo", headers={"Origin": "https://ajeno.example"})
    assert "access-control-allow-origin" not in respuesta.headers


def test_no_admite_cualquier_origen(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("INMORURAL_ORIGENES", "https://a.example, *")
    with pytest.raises(ValueError, match="INMORURAL_ORIGENES"):
        origenes_permitidos()


def test_sin_secreto_no_arranca(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setenv("INMORURAL_BASE_USUARIO", "inmorural_api")
    monkeypatch.setenv("INMORURAL_SECRETOS", str(tmp_path))
    with pytest.raises(SecretoFaltante, match="base_clave"), TestClient(app):
        pass
    # El texto del error no llega al registro: el nombre va como dato.
    assert '"secreto": "base_clave"' in capsys.readouterr().out


@pytest.mark.parametrize("falta", ["clerk_emisor", "clerk_clave_secreta"])
def test_sin_una_clave_de_clerk_no_arranca(
    falta: str,
    firmante: Firmante,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    firmante.instalar(tmp_path, monkeypatch)
    (tmp_path / falta).unlink()
    (tmp_path / "plataforma").mkdir()
    for clave in ("base_clave", "plataforma/base_clave"):
        (tmp_path / clave).write_text("clave-de-prueba", encoding="utf-8")
    monkeypatch.setenv("INMORURAL_BASE_USUARIO", "inmorural_api")
    monkeypatch.setenv("INMORURAL_SECRETOS", str(tmp_path))
    monkeypatch.setenv("INMORURAL_CLAVES", str(tmp_path))
    with pytest.raises(SecretoFaltante, match=falta), TestClient(app):
        pass
    assert f'"secreto": "{falta}"' in capsys.readouterr().out


def test_sin_identidad_no_consulta_datos(cliente_sin_base: TestClient) -> None:
    # La base es inalcanzable: cualquier consulta daría otra respuesta.
    respuesta = cliente_sin_base.get("/api/v1/me")
    assert respuesta.status_code == 401
    assert respuesta.headers["www-authenticate"] == "Bearer"


def test_con_identidad_y_sin_base_pide_esperar(
    cliente_sin_base: TestClient, clerk: Firmante
) -> None:
    respuesta = cliente_sin_base.get("/api/v1/me", headers=clerk.cabeceras("user_ensayo"))
    assert respuesta.status_code == 503
    assert "psycopg" not in respuesta.text


def test_no_publica_la_documentacion(cliente_sin_base: TestClient) -> None:
    for ruta in ("/docs", "/redoc", "/openapi.json"):
        assert cliente_sin_base.get(ruta).status_code == 404


@pytest.mark.integracion
def test_listo_con_la_base_real(clerk: Firmante) -> None:
    with TestClient(app) as cliente:
        respuesta = cliente.get("/salud/listo")
    esperado: dict[str, Any] = {"estado": "listo"}
    assert (respuesta.status_code, respuesta.json()) == (200, esperado)
