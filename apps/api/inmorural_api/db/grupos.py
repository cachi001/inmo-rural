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

from inmorural_api.limites.entrada import tipo_del_pedido
from inmorural_api.limites.tipos import BAJAS, CARGAS, CUENTAS, GUARDADOS
from inmorural_api.limites.turnos import GrupoConTurno, Turnos, abrir_turnos
from inmorural_comun.base import Grupo, crear_motor
from inmorural_comun.secretos import leer_secreto

USUARIO_DE_PLATAFORMA = "inmorural_plataforma"

CONEXIONES_DE_LECTURA = 4
CONEXIONES_DE_ESCRITURA = 2
CONEXIONES_DE_SONDA = 1
# Lo que se lee sin sesión. Aparte: un pico de visitas no puede dejar sin lecturas al panel.
CONEXIONES_PUBLICAS = 2
CONEXIONES_DE_IMAGENES = 1
# Ocultar, proteger, retirar, reservar, cerrar y revocar una foto, con su control de permiso.
# No la usa nada más.
CONEXIONES_DE_BAJAS = 1
CONEXIONES_POR_REPLICA = (
    CONEXIONES_DE_LECTURA
    + CONEXIONES_DE_ESCRITURA
    + CONEXIONES_DE_SONDA
    + CONEXIONES_PUBLICAS
    + CONEXIONES_DE_IMAGENES
    + CONEXIONES_DE_BAJAS
)
# Los turnos de `limites` ya acotan cada tipo sin ocupar hilos. Esto es la segunda barrera.
PEDIDOS_EN_ESPERA = 10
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
    bajas: Grupo
    # Para comprobar el permiso con las conexiones del mismo tipo de pedido.
    lectura_de_guardados: Grupo
    lectura_de_bajas: Grupo
    # Las de guardados, para cargas de fotos y cuentas.
    escritura_con_turno: Grupo
    lectura_con_turno: Grupo
    # Alta y estado de inmobiliarias. Ve su contacto, no su equipo ni su cartera.
    plataforma: Grupo
    # Aparte, para que un pico de consultas no haga parecer caída a la API.
    sonda: Engine
    turnos: dict[str, Turnos]

    @classmethod
    def abrir(
        cls, *, usuario: str | None = None, clave: str | None = None, base: str | None = None
    ) -> Self:
        def motor(conexiones: int) -> Engine:
            return crear_motor(conexiones=conexiones, usuario=usuario, clave=clave, base=base)

        def grupo(motor: Engine, conexiones: int, *, solo_lectura: bool) -> Grupo:
            return Grupo(
                motor, conexiones=conexiones, cola=PEDIDOS_EN_ESPERA, solo_lectura=solo_lectura
            )

        turnos = abrir_turnos()

        def con_turno(*, solo_lectura: bool) -> Grupo:
            return GrupoConTurno(
                guardados,
                turnos[GUARDADOS.nombre],
                conexiones=CONEXIONES_DE_ESCRITURA,
                cola=PEDIDOS_EN_ESPERA,
                solo_lectura=solo_lectura,
            )

        guardados, bajas = motor(CONEXIONES_DE_ESCRITURA), motor(CONEXIONES_DE_BAJAS)

        return cls(
            turnos=turnos,
            escritura_con_turno=con_turno(solo_lectura=False),
            lectura_con_turno=con_turno(solo_lectura=True),
            lectura=grupo(motor(CONEXIONES_DE_LECTURA), CONEXIONES_DE_LECTURA, solo_lectura=True),
            escritura=grupo(guardados, CONEXIONES_DE_ESCRITURA, solo_lectura=False),
            lectura_de_guardados=grupo(guardados, CONEXIONES_DE_ESCRITURA, solo_lectura=True),
            bajas=grupo(bajas, CONEXIONES_DE_BAJAS, solo_lectura=False),
            lectura_de_bajas=grupo(bajas, CONEXIONES_DE_BAJAS, solo_lectura=True),
            publica=grupo(motor(CONEXIONES_PUBLICAS), CONEXIONES_PUBLICAS, solo_lectura=True),
            imagenes=grupo(
                motor(CONEXIONES_DE_IMAGENES), CONEXIONES_DE_IMAGENES, solo_lectura=True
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
            self.imagenes.motor,
            self.bajas.motor,
            self.plataforma.motor,
            self.sonda,
        ):
            motor.dispose()


def _grupos(request: Request) -> Grupos:
    grupos: Grupos = request.app.state.grupos
    return grupos


def _lectura(request: Request) -> Grupo:
    """La del tipo de pedido: el permiso de una baja no espera detrás de las consultas."""
    grupos, tipo = _grupos(request), tipo_del_pedido(request)
    if tipo is BAJAS:
        return grupos.lectura_de_bajas
    if tipo in (CARGAS, CUENTAS):
        return grupos.lectura_con_turno
    if tipo is GUARDADOS:
        return grupos.lectura_de_guardados
    return grupos.lectura


def _escritura(request: Request) -> Grupo:
    grupos, tipo = _grupos(request), tipo_del_pedido(request)
    if tipo is BAJAS:
        return grupos.bajas
    return grupos.escritura_con_turno if tipo in (CARGAS, CUENTAS) else grupos.escritura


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
