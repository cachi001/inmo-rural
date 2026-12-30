"""Encargado y vendedor son las columnas R y O del anexo; colaborador, la lista del cambio M13."""

import csv
from pathlib import Path

import pytest

from inmorural_api.auth.dependencias import exigir, exigir_administrador
from inmorural_api.auth.matriz import DE_PLATAFORMA, PERMISOS

ANEXO = Path(__file__).parents[3] / "Definitiva/anexos/permisos.csv"
VALORES = {"Sí": "si", "Condicional": "condicional"}
# Envío a revisión, publicación, equipo, respuestas, reservas y ventas.
VEDADAS_AL_COLABORADOR = (
    "E01_05",
    "E01_11",
    "E01_18",
    "E01_19",
    "E02_10",
    "E02_12",
    "E02_13",
    "E04_04",
    "E04_06",
    "E05_01",
    "E05_02",
    "E05_05",
    "E07_05",
    "E09_02",
    "E09_04",
    "E09_05",
    "E09_06",
)


def del_anexo(columna: str) -> dict[str, str]:
    with ANEXO.open(encoding="utf-8-sig", newline="") as archivo:
        filas = list(csv.DictReader(archivo, delimiter=";"))
    return {f["ID"]: VALORES[f[columna]] for f in filas if f[columna] != "No"}


@pytest.mark.parametrize(("perfil", "columna"), [("encargado", "R"), ("vendedor", "O")])
def test_coincide_con_el_anexo(perfil: str, columna: str) -> None:
    propias = {op: p[perfil] for op, p in PERMISOS.items() if perfil in p}
    assert propias == del_anexo(columna)


def test_el_colaborador_carga_y_consulta_pero_no_cierra_nada() -> None:
    propias = {op for op, p in PERMISOS.items() if "colaborador" in p}
    assert {"E02_01", "E02_06", "E02_08", "E07_01"} <= propias
    assert not propias.intersection(VEDADAS_AL_COLABORADOR)
    assert propias <= {op for op, p in PERMISOS.items() if "vendedor" in p}


def test_la_plataforma_coincide_con_el_anexo() -> None:
    # E01_01 es la sesión propia y no se exige como operación de plataforma.
    assert DE_PLATAFORMA == set(del_anexo("P"))


@pytest.mark.parametrize(
    "operacion", ["E01_01", "E01_02", "E01_14", "E01_20", "E04_01", "E06_01", "X99_01"]
)
def test_lo_que_no_es_de_una_agencia_no_se_puede_exigir(operacion: str) -> None:
    with pytest.raises(KeyError):
        exigir(operacion)


def test_la_administracion_no_entra_a_la_cartera() -> None:
    with pytest.raises(KeyError):
        exigir_administrador("E02_01")
