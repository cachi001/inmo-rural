"""Incorpora las rutas de cada módulo sin una lista central.

Un módulo es un paquete dentro de `inmorural_api` con un archivo `rutas.py` que
define `router`. Alcanza con crear la carpeta para publicarlo.
"""

import importlib
import importlib.util
import pkgutil
from types import ModuleType

from fastapi import APIRouter, FastAPI
from fastapi.routing import APIRoute

from inmorural_api.conciliacion import ABIERTO
from inmorural_api.limites.entrada import TURNO

PREFIJO = "/api/v1"


class ModuloInvalido(RuntimeError):
    def __init__(self, modulo: str, motivo: str) -> None:
        super().__init__(f"No se puede registrar el módulo «{modulo}»: {motivo}")
        self.modulo = modulo


def _cargar_router(paquete: str, modulo: str) -> APIRouter | None:
    nombre = f"{paquete}.{modulo}.rutas"
    try:
        if importlib.util.find_spec(nombre) is None:
            return None
        rutas = importlib.import_module(nombre)
    except Exception as error:
        raise ModuloInvalido(modulo, f"falla al cargar ({type(error).__name__})") from error
    router = getattr(rutas, "router", None)
    if not isinstance(router, APIRouter):
        raise ModuloInvalido(modulo, "rutas.py no define un `router`")
    return router


def registrar_modulos(app: FastAPI, paquete: ModuleType) -> list[str]:
    registrados: list[str] = []
    rutas_vistas: set[tuple[str, str]] = set()
    operaciones_vistas: set[str] = set()
    modulos = sorted(m.name for m in pkgutil.iter_modules(paquete.__path__) if m.ispkg)
    for modulo in modulos:
        router = _cargar_router(paquete.__name__, modulo)
        if router is None:
            continue
        for ruta in router.routes:
            if not isinstance(ruta, APIRoute):
                raise ModuloInvalido(modulo, "solo se admiten operaciones directas en `router`")
            if ruta.operation_id is None:
                raise ModuloInvalido(modulo, f"{ruta.path} no declara `operation_id`")
            claves = {(metodo, ruta.path) for metodo in ruta.methods or ()}
            if claves & rutas_vistas or ruta.operation_id in operaciones_vistas:
                raise ModuloInvalido(modulo, f"la operación {ruta.operation_id} está repetida")
            rutas_vistas |= claves
            operaciones_vistas.add(ruta.operation_id)
        # El turno va antes que los controles de cada operación.
        app.include_router(router, prefix=PREFIJO, dependencies=[TURNO, ABIERTO])
        registrados.append(modulo)
    return registrados
