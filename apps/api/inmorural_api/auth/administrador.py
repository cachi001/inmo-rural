"""Deja creada la cuenta de administración al arrancar.

Se ejecuta como `python -m inmorural_api.auth.administrador`.

La corre el arranque con el usuario de migraciones. Ninguna pantalla ni operación de la
API da este permiso. El usuario de Clerk lo deja `cargar_claves`; sin claves reales se
registra una identidad de ensayo, con la que nadie puede ingresar.
"""

import logging
import sys
from uuid import uuid4

from sqlalchemy import Engine, text

from inmorural_api.auth.configuracion import EMISOR, directorio_de_clerk
from inmorural_comun.base import Grupo, crear_motor
from inmorural_comun.secretos import SecretoFaltante, leer_secreto

registro = logging.getLogger("inmorural.administrador")

USUARIO_DE_CLERK = "clerk_administrador"
USUARIO_DE_ENSAYO = "administracion"
NOMBRE = "Administración de InmoRural"


def crear(motor: Engine, *, emisor: str, usuario: str) -> None:
    """Repetirlo no cambia nada; una persona ya registrada se reutiliza."""
    identidad = {"emisor": emisor, "sujeto": usuario}
    grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
    with grupo.transaccion() as conexion:
        conexion.execute(
            text(
                "INSERT INTO persona (id, emisor, sujeto, nombre)"
                " VALUES (:id, :emisor, :sujeto, :nombre) ON CONFLICT (emisor, sujeto) DO NOTHING"
            ),
            {**identidad, "id": uuid4(), "nombre": NOMBRE},
        )
        conexion.execute(
            text(
                "INSERT INTO administrador (persona_id)"
                " SELECT id FROM persona WHERE emisor = :emisor AND sujeto = :sujeto"
                " ON CONFLICT (persona_id) DO NOTHING"
            ),
            identidad,
        )


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    directorio = directorio_de_clerk()
    emisor = leer_secreto(EMISOR, directorio)
    try:
        usuario = leer_secreto(USUARIO_DE_CLERK, directorio)
    except SecretoFaltante:
        usuario = USUARIO_DE_ENSAYO
    motor = crear_motor()
    try:
        crear(motor, emisor=emisor, usuario=usuario)
    finally:
        motor.dispose()
    registro.info("Cuenta de administración lista")
    return 0


if __name__ == "__main__":
    sys.exit(main())
