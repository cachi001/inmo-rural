"""RN08 contra los casos, la tabla y los esquemas del laboratorio de ZEN."""

import json
from itertools import product
from pathlib import Path
from typing import Any

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from jsonschema import Draft202012Validator
from pydantic import ValidationError

from comparacion import validador
from inmorural_api.errores import instalar_errores
from inmorural_api.reglas.rn08 import VERSION, Hechos, Motor, ReglaNoDisponible, Tipo, evaluar

LABORATORIO = Path(__file__).parents[3] / "Definitiva/laboratorio-zen/vigente-S6"


def leer(nombre: str) -> Any:  # noqa: ANN401
    return json.loads((LABORATORIO / nombre).read_text(encoding="utf-8"))


CASOS = leer("Casos-18.json")


def resolver(entrada: dict[str, Any]) -> dict[str, Any]:
    return evaluar(
        entrada["tipo"],
        medida_apta=entrada["medidaApta"],
        fraccion_confirmada=entrada["fraccionConfirmada"],
    ).model_dump()


def test_estan_los_nueve_casos_de_cada_agencia() -> None:
    esperados = {(a, f"Z0{n}") for a in "AB" for n in range(1, 10)}
    assert len(CASOS) == 18
    assert {(c["agencia"], c["caso"]) for c in CASOS} == esperados


@pytest.mark.parametrize("caso", CASOS, ids=lambda c: f"{c['agencia']}-{c['caso']}")
def test_cada_caso_da_lo_mismo_que_zen(caso: dict[str, Any]) -> None:
    assert resolver(caso["entrada"]) == caso["esperado"]


def test_coincide_con_la_tabla_de_zen_en_todas_las_entradas_validas() -> None:
    tabla = next(n for n in leer("RN08.json")["nodes"] if n["id"] == "RN08")
    reglas = {
        (r["tipo"].strip("'"), r["medidaApta"] == "true", r["fraccionConfirmada"] == "true"): {
            "decision": r["decision"].strip("'"),
            "faltantes": json.loads(r["faltantes"].replace("'", '"')),
        }
        for r in tabla["content"]["rules"]
    }
    admite = Draft202012Validator(leer("Entrada.json"))
    salida = Draft202012Validator(leer("Salida.json"))
    vistas = {}
    for tipo, medida, fraccion in product(("campo", "casa", "lote"), (True, False), (True, False)):
        entrada = {"tipo": tipo, "medidaApta": medida, "fraccionConfirmada": fraccion}
        if admite.is_valid(entrada):
            vistas[tipo, medida, fraccion] = resolver(entrada)
            salida.validate(vistas[tipo, medida, fraccion])
        else:
            with pytest.raises(ReglaNoDisponible):
                resolver(entrada)
    assert vistas == reglas


def test_la_version_es_la_del_manifiesto() -> None:
    assert leer("Manifiesto.json")["versionPropuesta"] == VERSION


@pytest.mark.parametrize(
    "cambio",
    [
        {"tipo": "galpon"},
        {"tipo": "Campo"},
        {"medidaApta": None},
        {"medidaApta": 1},
        {"medidaApta": "true"},
        {"fraccionConfirmada": True},
        {"foto": "f1"},
    ],
    ids=str,
)
def test_rechaza_lo_mismo_que_el_esquema_de_entrada(cambio: dict[str, Any]) -> None:
    entrada = {"tipo": "campo", "medidaApta": True, "fraccionConfirmada": False} | cambio
    assert not Draft202012Validator(leer("Entrada.json")).is_valid(entrada)
    with pytest.raises(ValidationError):
        Hechos.model_validate(entrada)


def con_salida(salida: object) -> Motor:
    return lambda _: salida


def roto(_: Hechos) -> object:
    raise RuntimeError("clave=secreta en 10.0.0.1")


INCOHERENTES: list[object] = [
    None,
    {},
    {"decision": "CONFORME"},
    {"decision": "CONFORME", "faltantes": ["ofrecida_m2"]},
    {"decision": "COMPLETAR", "faltantes": []},
    {"decision": "conforme", "faltantes": []},
    {"decision": "COMPLETAR", "faltantes": ["OFRECIDA_M2"]},
    {"decision": "COMPLETAR", "faltantes": ["ofrecida_m2", "ofrecida_m2"]},
    {"decision": "COMPLETAR", "faltantes": ["fraccion_confirmada", "ofrecida_m2", "cubierta_m2"]},
    {"decision": "CONFORME", "faltantes": [], "aprobada": True},
]


@pytest.mark.parametrize("salida", INCOHERENTES, ids=str)
def test_una_salida_incoherente_no_se_usa(salida: object) -> None:
    assert not Draft202012Validator(leer("Salida.json")).is_valid(salida)
    with pytest.raises(ReglaNoDisponible):
        evaluar("campo", medida_apta=True, fraccion_confirmada=False, motor=con_salida(salida))


# Cumplen el esquema de salida, pero no corresponden a lo que se preguntó.
AJENAS: list[tuple[Tipo, bool, bool, list[str]]] = [
    ("campo", False, False, []),
    ("campo", False, False, ["cubierta_m2"]),
    ("campo", True, False, ["ofrecida_m2"]),
    ("casa", False, False, ["ofrecida_m2"]),
    ("casa", True, False, ["fraccion_confirmada"]),
    ("lote", False, False, ["ofrecida_m2"]),
    ("lote", False, False, ["ofrecida_m2", "fraccion_confirmada"]),
]


@pytest.mark.parametrize(("tipo", "medida", "fraccion", "faltantes"), AJENAS, ids=str)
def test_una_salida_que_contradice_los_hechos_no_se_usa(
    tipo: Tipo, medida: bool, fraccion: bool, faltantes: list[str]
) -> None:
    salida = {"decision": "COMPLETAR" if faltantes else "CONFORME", "faltantes": faltantes}
    assert Draft202012Validator(leer("Salida.json")).is_valid(salida)
    with pytest.raises(ReglaNoDisponible):
        evaluar(tipo, medida_apta=medida, fraccion_confirmada=fraccion, motor=con_salida(salida))


@pytest.mark.parametrize("motor", [roto, con_salida(None)], ids=["error", "incoherente"])
def test_la_falla_da_503_solo_en_la_accion_que_usa_la_regla(
    motor: Motor, contrato: dict[str, Any], capsys: pytest.CaptureFixture[str]
) -> None:
    app = FastAPI()
    instalar_errores(app)

    @app.post("/mostrar")
    def mostrar() -> None:
        evaluar("campo", medida_apta=True, fraccion_confirmada=False, motor=motor)

    @app.post("/ocultar")
    def ocultar() -> None: ...

    cliente = TestClient(app)
    respuesta = cliente.post("/mostrar")
    assert respuesta.status_code == 503
    assert respuesta.headers["Retry-After"] == "1"
    validador(contrato, "Fallo").validate(respuesta.json())
    assert cliente.post("/ocultar").status_code == 200

    salida = capsys.readouterr()
    assert "secreta" not in respuesta.text + salida.out + salida.err
    assert VERSION in salida.out
