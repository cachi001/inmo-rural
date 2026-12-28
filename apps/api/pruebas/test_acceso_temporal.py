"""Generación de la contraseña temporal y preparación de la cuenta, sin base."""

import re
from uuid import uuid4

import pytest

from inmorural_api.auth.acceso_temporal import Acceso, CuentaLista, generar_clave

FORMA = re.compile(r"([2-9A-HJ-NP-Za-km-np-z]{4}-){4}[2-9A-HJ-NP-Za-km-np-z]{4}")


def test_la_clave_es_larga_al_azar_y_sin_simbolos_confundibles() -> None:
    claves = {generar_clave() for _ in range(500)}
    assert len(claves) == 500
    for clave in claves:
        assert FORMA.fullmatch(clave)
        assert not set(clave) & set("0Oo1lI")
        assert re.search("[A-Z]", clave)
        assert re.search("[a-z]", clave)
        assert re.search("[0-9]", clave)


@pytest.mark.parametrize("con_clave", [Acceso, CuentaLista])
def test_no_se_muestra_por_accidente(con_clave: type) -> None:
    clave = generar_clave()
    datos = {"tipo": "clave_temporal"} if con_clave is Acceso else {"sujeto": f"user_{uuid4().hex}"}
    assert clave not in repr(con_clave(**datos, clave=clave))
