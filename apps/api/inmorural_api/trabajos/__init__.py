"""Alta de tareas en segundo plano. Las atiende `inmorural_worker.cola`."""

from typing import Literal
from uuid import UUID, uuid4

from sqlalchemy import Connection, text

from inmorural_comun.telemetria import registro

ENCOLAR = text("""
INSERT INTO trabajo (agencia_id, id, comando_id, tipo, recurso_id)
VALUES (:agencia, :id, :comando, :tipo, :recurso)
ON CONFLICT (agencia_id, comando_id, tipo, recurso_id) DO NOTHING
""")


def encolar(
    conexion: Connection,
    *,
    agencia: UUID,
    comando: UUID,
    tipo: Literal["preparar_copia"],
    recurso: UUID,
) -> None:
    """Agrega una tarea en la transacción del cambio que la origina: se guardan juntos o ninguno.

    Repetirla para el mismo comando y recurso no agrega otra.
    """
    conexion.execute(
        ENCOLAR,
        {"agencia": agencia, "id": uuid4(), "comando": comando, "tipo": tipo, "recurso": recurso},
    )
    # Si después se deshace la transacción, este registro queda sin tarea.
    registro.info("Tarea pedida", agencia=agencia, comando=comando)
