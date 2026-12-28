"""Vincula un usuario de Clerk con una persona inventada:
`python -m datos_sinteticos.vincular <user_...> <persona>`.
"""

import argparse
import logging
import re
import sys

from sqlalchemy import Engine, text

from datos_sinteticos.juego import EMISOR, PERSONAS
from inmorural_api.auth.configuracion import EMISOR as ARCHIVO_DEL_EMISOR
from inmorural_api.auth.configuracion import directorio_de_clerk
from inmorural_comun.base import Grupo, crear_motor
from inmorural_comun.secretos import leer_secreto

registro = logging.getLogger("inmorural.datos")

USUARIO = re.compile(r"user_[A-Za-z0-9]+")
# Clave de ensayo de cada persona inventada, por su identificador.
CLAVES = {persona["id"]: str(persona["sujeto"]) for persona in PERSONAS}
ELEGIBLES = {clave: identificador for identificador, clave in CLAVES.items()}

CAMBIAR = text("UPDATE persona SET emisor = :emisor, sujeto = :sujeto WHERE id = :id")


class VinculoRechazado(RuntimeError):
    pass


def vincular(motor: Engine, *, emisor: str, usuario: str, persona: str) -> None:
    """Si el usuario ya estaba en otra persona inventada, esa vuelve a su identidad de ensayo."""
    if not USUARIO.fullmatch(usuario):
        raise VinculoRechazado("El usuario de Clerk tiene la forma user_...")
    if persona not in ELEGIBLES:
        raise VinculoRechazado(f"Personas inventadas: {', '.join(sorted(ELEGIBLES))}")
    elegida = ELEGIBLES[persona]
    grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
    with grupo.transaccion() as conexion:
        anterior = conexion.scalar(
            text("SELECT id FROM persona WHERE emisor = :emisor AND sujeto = :sujeto"),
            {"emisor": emisor, "sujeto": usuario},
        )
        if anterior is not None and anterior != elegida:
            # Nunca se toca a una persona que no sea de este juego.
            if anterior not in CLAVES:
                raise VinculoRechazado("Ese usuario ya es de una persona que no es de ensayo")
            conexion.execute(
                CAMBIAR, {"emisor": EMISOR, "sujeto": CLAVES[anterior], "id": anterior}
            )
        cambio = conexion.execute(CAMBIAR, {"emisor": emisor, "sujeto": usuario, "id": elegida})
        if cambio.rowcount != 1:
            raise VinculoRechazado("Esa persona no está en la base: cargá antes los datos")


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    opciones = argparse.ArgumentParser(prog="python -m datos_sinteticos.vincular")
    opciones.add_argument("usuario", help="identificador del usuario en Clerk (user_...)")
    opciones.add_argument("persona", choices=sorted(ELEGIBLES))
    pedido = opciones.parse_args()
    emisor = leer_secreto(ARCHIVO_DEL_EMISOR, directorio_de_clerk())
    motor = crear_motor()
    try:
        vincular(motor, emisor=emisor, usuario=pedido.usuario, persona=pedido.persona)
    except VinculoRechazado as error:
        registro.error("%s", error)
        return 1
    finally:
        motor.dispose()
    registro.info("Usuario vinculado con la persona inventada «%s»", pedido.persona)
    return 0


if __name__ == "__main__":
    sys.exit(main())
