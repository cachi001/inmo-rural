from pathlib import Path

import pytest
from sqlalchemy import text

from inmorural_comun.base import base_responde, crear_motor
from inmorural_comun.secretos import SecretoFaltante, leer_secreto


def test_lee_el_secreto_sin_saltos(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "base_clave").write_text("valor\n", encoding="utf-8")
    monkeypatch.setenv("INMORURAL_SECRETOS", str(tmp_path))
    assert leer_secreto("base_clave") == "valor"


@pytest.mark.parametrize("contenido", [None, "", "\n"])
def test_nombra_el_secreto_faltante(
    contenido: str | None, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    if contenido is not None:
        (tmp_path / "base_clave").write_text(contenido, encoding="utf-8")
    monkeypatch.setenv("INMORURAL_SECRETOS", str(tmp_path))
    with pytest.raises(SecretoFaltante, match="base_clave"):
        leer_secreto("base_clave")


@pytest.mark.integracion
def test_postgis_disponible() -> None:
    motor = crear_motor()
    assert base_responde(motor)
    with motor.connect() as conexion:
        version = conexion.execute(text("SELECT postgis_lib_version()")).scalar_one()
    motor.dispose()
    assert version.startswith("3.6")
