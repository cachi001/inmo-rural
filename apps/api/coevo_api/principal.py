"""Punto de entrada: `uvicorn coevo_api.principal:app`."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import coevo_api
from coevo_api import salud
from coevo_api.db.grupos import Grupos
from coevo_api.errores import instalar_errores
from coevo_api.registro import registrar_modulos
from coevo_api.telemetria import TrazarPedidos
from coevo_comun.secretos import SecretoFaltante
from coevo_comun.telemetria import iniciar, registro


def origenes_permitidos() -> list[str]:
    """Lista cerrada, separada por comas. Vacía por defecto: web y API comparten origen."""
    origenes = [o.strip() for o in os.environ.get("COEVO_ORIGENES", "").split(",") if o.strip()]
    if "*" in origenes:
        raise ValueError("COEVO_ORIGENES no admite «*»: declará cada origen")
    return origenes


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI) -> AsyncIterator[None]:
    telemetria = iniciar("coevo-api")
    try:
        try:
            app.state.grupos = Grupos.abrir()
        except SecretoFaltante as error:
            # El registro descarta el texto del error: sin esto no se sabe cuál falta.
            registro.error("Falta un secreto obligatorio", secreto=error.nombre)
            raise
        yield
        app.state.grupos.cerrar()
    finally:
        telemetria.cerrar()


app = FastAPI(
    title="Coevo Inmobiliarias",
    lifespan=ciclo_de_vida,
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)
instalar_errores(app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=origenes_permitidos(),
    allow_methods=["GET", "POST", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
)
# Se agrega último para quedar por fuera de los demás y abarcar todo el pedido.
app.add_middleware(TrazarPedidos)
app.include_router(salud.router)
registrar_modulos(app, coevo_api)
