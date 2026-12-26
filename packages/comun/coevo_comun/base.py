"""Conexión a PostgreSQL."""

import os

from sqlalchemy import URL, Engine, create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from coevo_comun.secretos import leer_secreto

SEGUNDOS_DE_CONEXION = 2
MILISEGUNDOS_DE_CONSULTA = 2000


def crear_motor() -> Engine:
    url = URL.create(
        "postgresql+psycopg",
        username=os.environ.get("COEVO_BASE_USUARIO", "coevo"),
        password=leer_secreto("base_clave"),
        host=os.environ.get("COEVO_BASE_SERVIDOR", "base"),
        port=int(os.environ.get("COEVO_BASE_PUERTO", "5432")),
        database=os.environ.get("COEVO_BASE_NOMBRE", "coevo"),
    )
    return create_engine(
        url,
        pool_pre_ping=True,
        pool_timeout=SEGUNDOS_DE_CONEXION,
        hide_parameters=True,
        connect_args={
            "connect_timeout": SEGUNDOS_DE_CONEXION,
            "options": f"-c statement_timeout={MILISEGUNDOS_DE_CONSULTA}",
        },
    )


def base_responde(motor: Engine) -> bool:
    """Indica si la base atiende consultas, sin propagar detalles de la falla."""
    try:
        with motor.connect() as conexion:
            conexion.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return False
    return True
