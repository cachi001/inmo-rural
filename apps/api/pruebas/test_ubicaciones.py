"""La copia de Georef y la validación de provincia con localidad."""

import json
import re
from pathlib import Path

import pytest

from inmorural_api.agencias.ubicaciones import existe

DATOS = json.loads(
    (Path(__file__).parents[3] / "packages/georef/datos.json").read_text(encoding="utf-8")
)


@pytest.mark.parametrize(
    ("provincia", "localidad"),
    [("06", "06280040"), ("14", "14042170"), ("02", "0209801001")],
)
def test_localidad_de_su_provincia(provincia: str, localidad: str) -> None:
    assert existe(provincia, localidad)


@pytest.mark.parametrize(
    ("provincia", "localidad"),
    [
        ("14", "06280040"),  # Miramar de Buenos Aires, pedida en Córdoba
        ("06", "06999999"),
        ("99", "06280040"),
        ("6", "06280040"),
        ("06", "6280040"),
        ("06", "06"),
        ("", ""),
    ],
)
def test_localidad_ajena_o_desconocida(provincia: str, localidad: str) -> None:
    assert not existe(provincia, localidad)


def test_son_las_24_provincias() -> None:
    ids = [provincia["id"] for provincia in DATOS]
    assert len(ids) == len(set(ids)) == 24
    assert all(re.fullmatch("[0-9]{2}", id_) for id_ in ids)


def test_identificadores_y_nombres_de_localidades() -> None:
    vistos: set[str] = set()
    for provincia in DATOS:
        localidades = provincia["localidades"]
        assert localidades
        for localidad in localidades:
            assert re.fullmatch("[0-9]{8,11}", localidad["id"])
            assert localidad["id"].startswith(provincia["id"])
            assert existe(provincia["id"], localidad["id"])
            assert localidad["id"] not in vistos
            vistos.add(localidad["id"])
        nombres = {localidad["nombre"].casefold() for localidad in localidades}
        assert len(nombres) == len(localidades), provincia["nombre"]
