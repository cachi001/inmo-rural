"""Antes de confirmar, ¿quien pidió la tarea sigue teniendo acceso a la agencia?

Empieza en sombra: anota lo que habría frenado y no cambia el resultado.
"""

import os
from enum import StrEnum
from uuid import UUID

from sqlalchemy import Connection, text
from sqlalchemy.exc import SQLAlchemyError

from inmorural_comun.telemetria import datos_del_error, registro

VARIABLE = "INMORURAL_REVALIDAR_ACCESO"


class Revalidacion(StrEnum):
    SOMBRA = "sombra"
    ACTIVA = "activa"


class SinAcceso(Exception):
    """Quien pidió la tarea perdió su acceso: no se confirma ni se reintenta sola."""


TIENE_ACCESO = text("""
SELECT EXISTS (
  SELECT FROM comando c
  JOIN membresia m ON m.agencia_id = c.agencia_id AND m.persona_id = c.persona_id
  WHERE c.agencia_id = :agencia AND c.id = :comando AND m.estado = 'activa'
)
""")


def desde_entorno() -> Revalidacion:
    """El modo configurado. Si no es uno de los previstos, `ValueError`."""
    return Revalidacion(os.environ.get(VARIABLE) or Revalidacion.SOMBRA)


def revalidar(
    conexion: Connection, modo: Revalidacion, *, agencia: UUID, comando: UUID, intento: int
) -> None:
    """Comprueba el acceso dentro de la transacción que confirma la tarea."""
    valores = {"agencia": agencia, "comando": comando}
    if modo is Revalidacion.ACTIVA:
        if not conexion.scalar(TIENE_ACCESO, valores):
            raise SinAcceso
        return
    try:
        # Sin el punto de guardado, un error acá arruinaría la transacción de la tarea.
        with conexion.begin_nested():
            tiene = conexion.scalar(TIENE_ACCESO, valores)
    except SQLAlchemyError as error:
        registro.warning(
            "No se pudo revalidar el acceso en sombra",
            agencia=agencia,
            comando=comando,
            intento=intento,
            **datos_del_error(error),
        )
        return
    if not tiene:
        registro.warning(
            "La revalidación en sombra habría frenado una tarea",
            agencia=agencia,
            comando=comando,
            intento=intento,
        )
