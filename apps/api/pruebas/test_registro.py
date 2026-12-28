import importlib
import sys
from collections.abc import Callable, Iterator
from pathlib import Path
from types import ModuleType

import pytest
from fastapi import FastAPI

from inmorural_api.registro import ModuloInvalido, registrar_modulos

VALIDO = """
from fastapi import APIRouter
router = APIRouter()
@router.get("/{ruta}", operation_id="{operacion}")
def leer() -> None: ...
"""

Crear = Callable[[dict[str, str | None]], ModuleType]


def rutas(ruta: str, operacion: str) -> str:
    return VALIDO.replace("{ruta}", ruta).replace("{operacion}", operacion)


@pytest.fixture
def crear(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[Crear]:
    def _crear(modulos: dict[str, str | None]) -> ModuleType:
        paquete = tmp_path / "paquete_de_prueba"
        paquete.mkdir()
        (paquete / "__init__.py").touch()
        for nombre, contenido in modulos.items():
            (paquete / nombre).mkdir()
            (paquete / nombre / "__init__.py").touch()
            if contenido is not None:
                (paquete / nombre / "rutas.py").write_text(contenido, encoding="utf-8")
        monkeypatch.syspath_prepend(tmp_path)
        return importlib.import_module("paquete_de_prueba")

    yield _crear
    for nombre in [n for n in sys.modules if n.startswith("paquete_de_prueba")]:
        del sys.modules[nombre]


def test_publica_un_modulo_por_su_carpeta(crear: Crear) -> None:
    app = FastAPI()
    paquete = crear({"b": rutas("b", "B"), "a": rutas("a", "A"), "sin_rutas": None})
    assert registrar_modulos(app, paquete) == ["a", "b"]
    assert set(app.openapi()["paths"]) == {"/api/v1/a", "/api/v1/b"}


@pytest.mark.parametrize(
    "contenido",
    [
        "import no_existe_este_paquete",
        "router = 1",
        rutas("a", "A").replace("operation_id", "name"),
    ],
)
def test_nombra_el_modulo_defectuoso(contenido: str, crear: Crear) -> None:
    with pytest.raises(ModuloInvalido, match="averiado"):
        registrar_modulos(FastAPI(), crear({"averiado": contenido}))


@pytest.mark.parametrize("repetida", [rutas("a", "B"), rutas("b", "A")])
def test_rechaza_una_operacion_repetida(repetida: str, crear: Crear) -> None:
    with pytest.raises(ModuloInvalido, match=r"segundo.*repetida"):
        registrar_modulos(FastAPI(), crear({"primero": rutas("a", "A"), "segundo": repetida}))
