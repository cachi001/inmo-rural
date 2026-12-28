from typing import Any

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict

from comparacion import validador
from inmorural_api.errores import FALLOS, instalar_errores
from inmorural_comun.base import CupoAgotado


class Entrada(BaseModel):
    model_config = ConfigDict(extra="forbid")
    nombre: str


@pytest.fixture
def cliente() -> TestClient:
    app = FastAPI()
    instalar_errores(app)

    @app.post("/entrada")
    def entrada(datos: Entrada) -> None: ...

    @app.get("/roto")
    def roto() -> None:
        raise RuntimeError("clave=secreta en 10.0.0.1")

    @app.get("/estado/{codigo}")
    def estado(codigo: int) -> None:
        raise HTTPException(codigo, detail="detalle interno")

    return TestClient(app)


def test_campo_no_declarado_da_400_y_lo_nombra(
    cliente: TestClient, contrato: dict[str, Any]
) -> None:
    respuesta = cliente.post("/entrada", json={"nombre": "a", "extra": 1})
    assert respuesta.status_code == 400
    assert respuesta.json()["campos"] == ["extra"]
    validador(contrato, "Fallo").validate(respuesta.json())


def test_error_inesperado_no_revela_detalles(
    cliente: TestClient, contrato: dict[str, Any], caplog: pytest.LogCaptureFixture
) -> None:
    respuesta = cliente.get("/roto")
    assert respuesta.status_code == 500
    validador(contrato, "Fallo").validate(respuesta.json())
    assert "secreta" not in respuesta.text + caplog.text


@pytest.mark.parametrize("codigo", sorted(FALLOS))
def test_cada_fallo_cumple_el_contrato(
    codigo: int, cliente: TestClient, contrato: dict[str, Any]
) -> None:
    respuesta = cliente.get(f"/estado/{codigo}")
    assert respuesta.status_code == codigo
    assert "detalle interno" not in respuesta.text
    validador(contrato, "Fallo").validate(respuesta.json())


def test_cupo_agotado_pide_esperar() -> None:
    app = FastAPI()
    instalar_errores(app)

    @app.get("/saturada")
    def saturada() -> None:
        raise CupoAgotado

    respuesta = TestClient(app).get("/saturada")
    assert respuesta.status_code == 429
    assert respuesta.headers["retry-after"] == "1"
    assert respuesta.json()["code"] == "demasiados_pedidos"
