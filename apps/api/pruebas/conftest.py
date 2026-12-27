import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from coevo_api.principal import app

RAIZ = Path(__file__).parents[3]


@pytest.fixture(scope="session")
def contrato() -> dict[str, Any]:
    ruta = RAIZ / "Definitiva/anexos/openapi.json"
    datos: dict[str, Any] = json.loads(ruta.read_text(encoding="utf-8"))
    return datos


@pytest.fixture
def cliente_sin_base(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    """La API en marcha con una base inalcanzable."""
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    monkeypatch.setenv("COEVO_SECRETOS", str(tmp_path))
    monkeypatch.setenv("COEVO_BASE_SERVIDOR", "127.0.0.1")
    monkeypatch.setenv("COEVO_BASE_PUERTO", "1")
    with TestClient(app) as cliente:
        yield cliente
