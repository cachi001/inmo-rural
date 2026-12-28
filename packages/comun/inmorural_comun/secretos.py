"""Lectura de secretos entregados como archivos al ejecutar el servicio."""

import os
from pathlib import Path

DIRECTORIO_POR_DEFECTO = "/run/secrets"


class SecretoFaltante(RuntimeError):
    """Falta un secreto obligatorio. El mensaje nombra el secreto, nunca su valor."""

    def __init__(self, nombre: str) -> None:
        super().__init__(f"Falta el secreto obligatorio «{nombre}»")
        self.nombre = nombre


def leer_secreto(nombre: str, directorio: Path | None = None) -> str:
    directorio = directorio or Path(os.environ.get("INMORURAL_SECRETOS", DIRECTORIO_POR_DEFECTO))
    try:
        valor = (directorio / nombre).read_text(encoding="utf-8").strip()
    except OSError:
        raise SecretoFaltante(nombre) from None
    if not valor:
        raise SecretoFaltante(nombre)
    return valor
