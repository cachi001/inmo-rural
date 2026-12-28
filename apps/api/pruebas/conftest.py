import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine

from ensayo import CrearBase, DosAgencias, abrir, sembrar
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.migrar import migrar
from inmorural_api.db.usuarios import API, MIGRACIONES, aplicar, leer_claves
from inmorural_api.principal import app
from inmorural_comun.base import crear_motor

RAIZ = Path(__file__).parents[3]


@pytest.fixture(scope="session")
def contrato() -> dict[str, Any]:
    ruta = RAIZ / "Definitiva/anexos/openapi.json"
    datos: dict[str, Any] = json.loads(ruta.read_text(encoding="utf-8"))
    return datos


@pytest.fixture(scope="session")
def firmante() -> Firmante:
    return Firmante()


@pytest.fixture
def clerk(firmante: Firmante, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Firmante:
    firmante.instalar(tmp_path, monkeypatch)
    return firmante


@pytest.fixture
def cliente_sin_base(
    clerk: Firmante, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[TestClient]:
    """La API en marcha con una base inalcanzable."""
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    (tmp_path / "plataforma").mkdir()
    (tmp_path / "plataforma" / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    monkeypatch.setenv("INMORURAL_SECRETOS", str(tmp_path))
    monkeypatch.setenv("INMORURAL_CLAVES", str(tmp_path))
    monkeypatch.setenv("INMORURAL_BASE_USUARIO", "inmorural_api")
    monkeypatch.setenv("INMORURAL_BASE_SERVIDOR", "127.0.0.1")
    monkeypatch.setenv("INMORURAL_BASE_PUERTO", "1")
    with TestClient(app) as cliente:
        yield cliente


# Bases temporales en un PostgreSQL real. Cada una se borra al terminar.


@pytest.fixture(scope="session")
def claves() -> dict[str, str]:
    return leer_claves()


@pytest.fixture(scope="session")
def crear_base(claves: dict[str, str]) -> Iterator[CrearBase]:
    creadas: list[str] = []
    administrador = crear_motor(usuario="inmorural", limite_de_consulta=0)
    autonomo = administrador.execution_options(isolation_level="AUTOCOMMIT")

    def crear() -> str:
        nombre = f"prueba_{uuid4().hex}"
        with autonomo.connect() as conexion:
            conexion.exec_driver_sql(f"CREATE DATABASE {nombre} TEMPLATE template0")
        creadas.append(nombre)
        motor = crear_motor(usuario="inmorural", base=nombre)
        with motor.begin() as conexion:
            aplicar(conexion, claves)
        motor.dispose()
        return nombre

    yield crear
    with autonomo.connect() as conexion:
        for nombre in creadas:
            conexion.exec_driver_sql(f"DROP DATABASE {nombre} WITH (FORCE)")
    administrador.dispose()


@pytest.fixture(scope="session")
def base(crear_base: CrearBase, claves: dict[str, str]) -> str:
    """Una base migrada, compartida por las pruebas que no cambian el esquema."""
    nombre = crear_base()
    with abrir(MIGRACIONES, claves[MIGRACIONES], nombre) as motor:
        migrar(motor)
    return nombre


@pytest.fixture(scope="session")
def grupos(base: str, claves: dict[str, str]) -> Iterator[Grupos]:
    abiertos = Grupos.abrir(usuario=API, clave=claves[API], base=base)
    yield abiertos
    abiertos.cerrar()


@pytest.fixture(scope="session")
def administrador(base: str) -> Iterator[Engine]:
    motor = crear_motor(usuario="inmorural", base=base, conexiones=2)
    yield motor
    motor.dispose()


@pytest.fixture
def agencias(administrador: Engine) -> DosAgencias:
    """Dos agencias nuevas con la misma referencia."""
    with administrador.begin() as conexion:
        return sembrar(conexion), sembrar(conexion)
