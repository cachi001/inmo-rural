"""Señal de estado que el trabajador deja en un archivo para su control de salud."""

import os
import sys
import time
from pathlib import Path

VIGENCIA_EN_SEGUNDOS = 20.0


def archivo_de_estado() -> Path:
    return Path(os.environ.get("INMORURAL_WORKER_ESTADO", "/tmp/inmorural-worker"))  # noqa: S108


def anotar(listo: bool) -> None:
    destino = archivo_de_estado()
    temporal = destino.with_suffix(".nuevo")
    temporal.write_text("listo" if listo else "sin_base", encoding="utf-8")
    temporal.replace(destino)


def esta_listo(ahora: float | None = None) -> bool:
    destino = archivo_de_estado()
    try:
        antiguedad = (time.time() if ahora is None else ahora) - destino.stat().st_mtime
        return antiguedad < VIGENCIA_EN_SEGUNDOS and destino.read_text(encoding="utf-8") == "listo"
    except OSError:
        return False


if __name__ == "__main__":
    sys.exit(0 if esta_listo() else 1)
