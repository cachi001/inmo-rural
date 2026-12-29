"""Provincias y localidades de la copia de Georef que está en `packages/georef`."""

import json
from pathlib import Path

__all__ = ["existe"]


def _leer() -> dict[str, frozenset[str]]:
    # El paquete instalado trae su copia (ver `force-include` en pyproject.toml).
    # Desde el repositorio se lee el original.
    archivo = Path(__file__).with_name("georef.json")
    if not archivo.is_file():
        archivo = Path(__file__).parents[4] / "packages" / "georef" / "datos.json"
    provincias = json.loads(archivo.read_text(encoding="utf-8"))
    return {
        provincia["id"]: frozenset(localidad["id"] for localidad in provincia["localidades"])
        for provincia in provincias
    }


_LOCALIDADES = _leer()


def existe(provincia_id: str, localidad_id: str) -> bool:
    """Si la localidad existe y es de esa provincia."""
    return localidad_id in _LOCALIDADES.get(provincia_id, frozenset())
