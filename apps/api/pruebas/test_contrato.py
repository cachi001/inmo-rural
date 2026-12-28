import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI

from comparacion import fuera_del_contrato, validador
from inmorural_api.principal import app

RAIZ = Path(__file__).parents[3]


def test_lo_publicado_esta_en_el_contrato(contrato: dict[str, Any]) -> None:
    assert fuera_del_contrato(app.openapi(), contrato) == set()


def test_detecta_una_operacion_no_declarada(contrato: dict[str, Any]) -> None:
    ajena = FastAPI()

    @ajena.get("/api/v1/me", operation_id="E01_01")
    def declarada() -> None: ...

    @ajena.get("/api/v1/inventada", operation_id="X99_01")
    def inventada() -> None: ...

    @ajena.post("/api/v1/agencias", operation_id="otro_nombre")
    def renombrada() -> None: ...

    assert fuera_del_contrato(ajena.openapi(), contrato) == {
        ("get", "/api/v1/inventada", "X99_01"),
        ("post", "/api/v1/agencias", "otro_nombre"),
    }


def test_los_casos_de_contrato_dan_lo_declarado(contrato: dict[str, Any]) -> None:
    ruta = RAIZ / "Definitiva/anexos/casos-contrato.json"
    casos = json.loads(ruta.read_text(encoding="utf-8"))
    assert len(casos) == 208
    distintos = [
        (indice, caso["esquema"], caso["motivo"])
        for indice, caso in enumerate(casos)
        if validador(contrato, caso["esquema"]).is_valid(caso["ejemplo"]) != caso["valido"]
    ]
    assert distintos == []
