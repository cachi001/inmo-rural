"""La matriz del código es la del anexo aprobado."""

import csv
from pathlib import Path

import pytest

from inmorural_api.auth.dependencias import exigir
from inmorural_api.auth.matriz import PERMISOS

ANEXO = Path(__file__).parents[3] / "Definitiva/anexos/permisos.csv"
COLUMNAS = {"R": "responsable", "O": "operador", "S": "soporte"}
VALORES = {"Sí": "si", "Condicional": "condicional"}


def del_anexo() -> dict[str, dict[str, str]]:
    with ANEXO.open(encoding="utf-8-sig", newline="") as archivo:
        filas = list(csv.DictReader(archivo, delimiter=";"))
    assert {fila[c] for fila in filas for c in COLUMNAS} == {*VALORES, "No"}
    matriz = {
        fila["ID"]: {p: VALORES[fila[c]] for c, p in COLUMNAS.items() if fila[c] != "No"}
        for fila in filas
    }
    return {operacion: perfiles for operacion, perfiles in matriz.items() if perfiles}


def test_coincide_con_el_anexo() -> None:
    assert PERMISOS == del_anexo()


@pytest.mark.parametrize("operacion", ["E01_01", "E01_02", "E04_01", "E06_01", "X99_01"])
def test_lo_que_no_es_de_una_agencia_no_se_puede_exigir(operacion: str) -> None:
    with pytest.raises(KeyError):
        exigir(operacion)
