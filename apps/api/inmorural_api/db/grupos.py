"""Conexiones de la API, separadas por uso.

El presupuesto completo está en `infra/README.md`. Al cambiar un número hay que
revisar también el máximo de cada usuario en `usuarios.py`.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Self

from fastapi import Depends, Request
from sqlalchemy import Engine

from inmorural_comun.base import Grupo, crear_motor
from inmorural_comun.secretos import leer_secreto

USUARIO_DE_PLATAFORMA = "inmorural_plataforma"

CONEXIONES_DE_LECTURA = 5
CONEXIONES_DE_ESCRITURA = 3
CONEXIONES_DE_SONDA = 1
# Lo que se lee sin sesión. Aparte: un pico de visitas no puede dejar sin lecturas al panel.
CONEXIONES_PUBLICAS = 2
CONEXIONES_POR_REPLICA = (
    CONEXIONES_DE_LECTURA + CONEXIONES_DE_ESCRITURA + CONEXIONES_DE_SONDA + CONEXIONES_PUBLICAS
)
PEDIDOS_EN_ESPERA = 10
# Una galería pide hasta 30 fotos juntas (RN14) y el catálogo, una por tarjeta. Esperan turno sobre
# las conexiones públicas, sin ocupar los lugares de la ficha y del catálogo.
IMAGENES_EN_ESPERA = 40
# Con otro usuario de la base, así que no entran en el máximo del de la API.
CONEXIONES_DE_PLATAFORMA = 1


def clave_de(carpeta: str) -> str:
    """La clave de un usuario de la base que no es el propio del servicio."""
    raiz = Path(os.environ.get("INMORURAL_CLAVES", "/run/claves"))
    return leer_secreto("base_clave", raiz / carpeta)


@dataclass(frozen=True)
class Grupos:
    lectura: Grupo
    escritura: Grupo
    publica: Grupo
    imagenes: Grupo
    # Alta y estado de inmobiliarias. Ve su contacto, no su equipo ni su cartera.
    plataforma: Grupo
    # Aparte, para que un pico de consultas no haga parecer caída a la API.
    sonda: Engine

    @classmethod
    def abrir(
        cls, *, usuario: str | None = None, clave: str | None = None, base: str | None = None
    ) -> Self:
        def motor(conexiones: int) -> Engine:
            return crear_motor(conexiones=conexiones, usuario=usuario, clave=clave, base=base)

        # Un solo grupo de conexiones para lo público, con dos colas.
        publico = motor(CONEXIONES_PUBLICAS)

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
            imagenes=Grupo(
                publico,
                conexiones=CONEXIONES_PUBLICAS,
                cola=IMAGENES_EN_ESPERA,
                solo_lectura=True,
            ),
            publica=Grupo(
                publico,
                conexiones=CONEXIONES_PUBLICAS,
                cola=PEDIDOS_EN_ESPERA,
                solo_lectura=True,
            ),
            plataforma=Grupo(
                crear_motor(
                    conexiones=CONEXIONES_DE_PLATAFORMA,
                    usuario=USUARIO_DE_PLATAFORMA,
                    clave=clave_de("plataforma"),
                    base=base,
                ),
                conexiones=CONEXIONES_DE_PLATAFORMA,
                cola=PEDIDOS_EN_ESPERA,
                solo_lectura=False,
            ),
            sonda=motor(CONEXIONES_DE_SONDA),
        )

    def cerrar(self) -> None:
        for motor in (
            self.lectura.motor,
            self.escritura.motor,
            self.publica.motor,
            self.plataforma.motor,
            self.sonda,
        ):
            motor.dispose()


def _grupos(request: Request) -> Grupos:
    grupos: Grupos = request.app.state.grupos
    return grupos


def _lectura(request: Request) -> Grupo:
    return _grupos(request).lectura


def _escritura(request: Request) -> Grupo:
    return _grupos(request).escritura


def _publica(request: Request) -> Grupo:
    return _grupos(request).publica


def _imagenes(request: Request) -> Grupo:
    return _grupos(request).imagenes


def _plataforma(request: Request) -> Grupo:
    return _grupos(request).plataforma


def _sonda(request: Request) -> Engine:
    return _grupos(request).sonda


Lectura = Annotated[Grupo, Depends(_lectura)]
Escritura = Annotated[Grupo, Depends(_escritura)]
LecturaPublica = Annotated[Grupo, Depends(_publica)]
LecturaDeImagenes = Annotated[Grupo, Depends(_imagenes)]
# Solo después de `exigir_administrador`: este usuario ve a todas las inmobiliarias.
Plataforma = Annotated[Grupo, Depends(_plataforma)]
Sonda = Annotated[Engine, Depends(_sonda)]
