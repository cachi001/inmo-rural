"""Carga los datos de ensayo: `python -m datos_sinteticos.cargar`."""

import logging
import sys

from sqlalchemy import Connection, Engine, text

from datos_sinteticos.juego import AGENCIAS, PERSONAS, Fila
from inmorural_comun.base import Grupo, crear_motor

registro = logging.getLogger("inmorural.datos")


class BaseConOtrosDatos(RuntimeError):
    """La base tiene agencias que no son de este juego."""


def _agregar(conexion: Connection, tabla: str, fila: Fila) -> int:
    columnas = ", ".join(fila)
    valores = ", ".join(f":{columna}" for columna in fila)
    clave = "agencia_id, id" if "agencia_id" in fila else "id"
    # Tabla y columnas salen de `juego.py`, nunca de una entrada.
    orden = f"INSERT INTO {tabla} ({columnas}) VALUES ({valores}) ON CONFLICT ({clave}) DO NOTHING"  # noqa: S608
    return conexion.execute(text(orden), fila).rowcount


def cargar(motor: Engine) -> int:
    """Agrega lo que falte y devuelve cuántas filas creó. Lo existente no se modifica."""
    grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
    propias = {agencia.id for agencia in AGENCIAS}
    creadas = 0
    with grupo.transaccion() as conexion:
        if set(conexion.scalars(text("SELECT id FROM agencia"))) - propias:
            raise BaseConOtrosDatos(
                "La base tiene agencias que no son de ensayo. No se cargó nada."
            )
        creadas += sum(_agregar(conexion, "persona", persona) for persona in PERSONAS)
    for agencia in AGENCIAS:
        with grupo.transaccion(agencia=agencia.id) as conexion:
            creadas += sum(_agregar(conexion, tabla, fila) for tabla, fila in agencia.filas)
            conexion.execute(
                text(
                    "UPDATE oferta o SET revision_publica_id = r.id FROM revision r"
                    " WHERE r.agencia_id = o.agencia_id AND r.oferta_id = o.id"
                    " AND r.estado = 'aprobada' AND o.revision_publica_id IS NULL"
                )
            )
    return creadas


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    motor = crear_motor()
    try:
        registro.info("Datos de ensayo listos: %s filas nuevas", cargar(motor))
    except BaseConOtrosDatos as error:
        registro.error("%s", error)
        return 1
    finally:
        motor.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(main())
