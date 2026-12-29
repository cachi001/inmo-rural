"""Punto de entrada: `uvicorn inmorural_api.principal:app`."""

import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import inmorural_api
from inmorural_api import salud
from inmorural_api.auth.configuracion import ConfiguracionClerk
from inmorural_api.auth.cuentas import abrir_cuentas
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos
from inmorural_api.telemetria import TrazarPedidos
from inmorural_comun.almacen import AlmacenS3
from inmorural_comun.secretos import SecretoFaltante
from inmorural_comun.telemetria import iniciar, registro


def origenes_permitidos() -> list[str]:
    """Lista cerrada, separada por comas. Vacía por defecto: web y API comparten origen."""
    origenes = [o.strip() for o in os.environ.get("INMORURAL_ORIGENES", "").split(",") if o.strip()]
    if "*" in origenes:
        raise ValueError("INMORURAL_ORIGENES no admite «*»: declará cada origen")
    return origenes


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI) -> AsyncIterator[None]:
    telemetria = iniciar("inmorural-api")
    try:
        try:
            app.state.grupos = Grupos.abrir()
            app.state.clerk = ConfiguracionClerk.leer()
            app.state.cuentas = abrir_cuentas(app.state.clerk.emisor)
            # Lee sus claves en el primer uso: sin almacén, la API atiende lo demás.
            app.state.almacen = AlmacenS3.desde_entorno()
        except SecretoFaltante as error:
            # El registro descarta el texto del error: sin esto no se sabe cuál falta.
            registro.error("Falta un secreto obligatorio", secreto=error.nombre)
            raise
        yield
        app.state.grupos.cerrar()
    finally:
        telemetria.cerrar()


app = FastAPI(
    title="InmoRural",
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
registrar_modulos(app, inmorural_api)
