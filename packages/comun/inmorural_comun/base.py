"""Conexión a PostgreSQL y transacciones limitadas a una agencia."""

import os
from collections.abc import Iterator
from contextlib import contextmanager
from threading import BoundedSemaphore
from uuid import UUID

from sqlalchemy import URL, Connection, Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.exc import TimeoutError as EsperaVencida

from inmorural_comun.secretos import leer_secreto
from inmorural_comun.telemetria import tramo

SEGUNDOS_DE_CONEXION = 2
MILISEGUNDOS_DE_CONSULTA = 2000
MILISEGUNDOS_SIN_USO = 5000


class CupoAgotado(RuntimeError):
    """No hay lugar para otra transacción de este grupo."""


def crear_motor(
    *,
    conexiones: int = 1,
    usuario: str | None = None,
    clave: str | None = None,
    base: str | None = None,
    limite_de_consulta: int = MILISEGUNDOS_DE_CONSULTA,
    limite_de_bloqueo: int = MILISEGUNDOS_DE_CONSULTA,
) -> Engine:
    """Crea un grupo de hasta `conexiones`. Los límites van en milisegundos; 0 los desactiva."""
    url = URL.create(
        "postgresql+psycopg",
        # Sin valor por defecto: cada servicio declara con qué usuario entra.
        username=usuario or os.environ["INMORURAL_BASE_USUARIO"],
        password=clave or leer_secreto("base_clave"),
        host=os.environ.get("INMORURAL_BASE_SERVIDOR", "base"),
        port=int(os.environ.get("INMORURAL_BASE_PUERTO", "5432")),
        database=base or os.environ.get("INMORURAL_BASE_NOMBRE", "inmorural"),
    )
    opciones = {
        "statement_timeout": limite_de_consulta,
        "lock_timeout": limite_de_bloqueo,
        "idle_in_transaction_session_timeout": MILISEGUNDOS_SIN_USO,
    }
    return create_engine(
        url,
        pool_size=conexiones,
        max_overflow=0,
        pool_pre_ping=True,
        pool_timeout=SEGUNDOS_DE_CONEXION,
        hide_parameters=True,
        connect_args={
            "connect_timeout": SEGUNDOS_DE_CONEXION,
            "options": " ".join(f"-c {nombre}={valor}" for nombre, valor in opciones.items()),
        },
    )


class Grupo:
    """Conexiones de un mismo uso, con un máximo de pedidos en espera."""

    def __init__(self, motor: Engine, *, conexiones: int, cola: int, solo_lectura: bool) -> None:
        self.motor = motor
        self._solo_lectura = solo_lectura
        self._lugares = BoundedSemaphore(conexiones + cola)

    @contextmanager
    def transaccion(
        self, *, agencia: UUID | None = None, persona: UUID | None = None
    ) -> Iterator[Connection]:
        """Abre una transacción que solo alcanza los datos de `agencia`.

        La agencia y la persona se borran al terminar, así la conexión puede reutilizarse.
        Tienen que estar ya autorizadas: la base separa agencias, no decide permisos.
        """
        if not self._lugares.acquire(blocking=False):
            raise CupoAgotado
        try:
            with tramo("base.espera"):
                try:
                    conexion = self.motor.connect()
                except EsperaVencida:
                    raise CupoAgotado from None
            acceso = "lectura" if self._solo_lectura else "escritura"
            with (
                conexion,
                tramo("base.transaccion", acceso=acceso, agencia=agencia),
                conexion.begin(),
            ):
                if self._solo_lectura:
                    conexion.execute(text("SET TRANSACTION READ ONLY"))
                conexion.execute(
                    text(
                        "SELECT set_config('inmorural.agencia', :agencia, true),"
                        " set_config('inmorural.persona', :persona, true)"
                    ),
                    {
                        "agencia": "" if agencia is None else str(agencia),
                        "persona": "" if persona is None else str(persona),
                    },
                )
                yield conexion
        finally:
            self._lugares.release()


def base_responde(motor: Engine) -> bool:
    """Indica si la base atiende consultas, sin propagar detalles de la falla."""
    try:
        with tramo("base.control"), motor.connect() as conexion:
            conexion.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return False
    return True
