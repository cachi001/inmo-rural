"""Cerrado hasta conciliar (C-23): después de restaurar, nada sale al público ni se copia.

La copia puede ser anterior a una baja. Mientras exista la marca, el catálogo, las fichas, las
fotos públicas y las respuestas dan 503; el panel sigue, para cargar las bajas que falten. La marca
la deja la restauración y la saca `python -m inmorural_api.recuperacion reabrir`. Vive en un volumen
y no en una variable: volver a levantar los servicios no la pierde.
"""

import os
from pathlib import Path

from fastapi import Depends, HTTPException, Request

from inmorural_api.limites.tipos import SIN_SESION

MARCA = "cerrado"
# Lo único sin sesión que no muestra nada publicado: el pedido de alta. Una operación pública
# nueva queda cerrada mientras no se la sume acá.
SIGUEN_ABIERTAS = frozenset({"E01_14"})
RESPUESTAS = frozenset({"E04_04", "E04_05", "E04_06"})
CERRADAS = (SIN_SESION - SIGUEN_ABIERTAS) | RESPUESTAS


def carpeta() -> Path:
    return Path(os.environ.get("INMORURAL_CONCILIACION", "/run/conciliacion"))


def en_conciliacion() -> bool:
    try:
        (carpeta() / MARCA).stat()
    except FileNotFoundError:
        return False
    except OSError:
        # No se puede saber: ante la duda, cerrado.
        return True
    return True


def _abierto(request: Request) -> None:
    operacion = getattr(request.scope.get("route"), "operation_id", None)
    if operacion in CERRADAS and en_conciliacion():
        raise HTTPException(503, headers={"Retry-After": "60", "Cache-Control": "no-store"})


ABIERTO = Depends(_abierto)
