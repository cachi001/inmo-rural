"""Conexiones de la API, separadas por uso.

El presupuesto completo está en `infra/README.md`. Al cambiar un número hay que
revisar también el máximo de cada usuario en `usuarios.py`.
"""

from dataclasses import dataclass
from typing import Annotated, Self

from fastapi import Depends, Request
from sqlalchemy import Engine

from inmorural_comun.base import Grupo, crear_motor

CONEXIONES_DE_LECTURA = 5
CONEXIONES_DE_ESCRITURA = 3
CONEXIONES_DE_SONDA = 1
CONEXIONES_POR_REPLICA = CONEXIONES_DE_LECTURA + CONEXIONES_DE_ESCRITURA + CONEXIONES_DE_SONDA
PEDIDOS_EN_ESPERA = 10


@dataclass(frozen=True)
class Grupos:
    lectura: Grupo
    escritura: Grupo
    # Aparte, para que un pico de consultas no haga parecer caída a la API.
    sonda: Engine

    @classmethod
    def abrir(
        cls, *, usuario: str | None = None, clave: str | None = None, base: str | None = None
    ) -> Self:
        def motor(conexiones: int) -> Engine:
            return crear_motor(conexiones=conexiones, usuario=usuario, clave=clave, base=base)

        return cls(
            lectura=Grupo(
                motor(CONEXIONES_DE_LECTURA),
                conexiones=CONEXIONES_DE_LECTURA,
                cola=PEDIDOS_EN_ESPERA,
                solo_lectura=True,
            ),
            escritura=Grupo(
                motor(CONEXIONES_DE_ESCRITURA),
                conexiones=CONEXIONES_DE_ESCRITURA,
                cola=PEDIDOS_EN_ESPERA,
                solo_lectura=False,
            ),
            sonda=motor(CONEXIONES_DE_SONDA),
        )

    def cerrar(self) -> None:
        for motor in (self.lectura.motor, self.escritura.motor, self.sonda):
            motor.dispose()


def _grupos(request: Request) -> Grupos:
    grupos: Grupos = request.app.state.grupos
    return grupos


def _lectura(request: Request) -> Grupo:
    return _grupos(request).lectura


def _escritura(request: Request) -> Grupo:
    return _grupos(request).escritura


def _sonda(request: Request) -> Engine:
    return _grupos(request).sonda


Lectura = Annotated[Grupo, Depends(_lectura)]
Escritura = Annotated[Grupo, Depends(_escritura)]
Sonda = Annotated[Engine, Depends(_sonda)]
