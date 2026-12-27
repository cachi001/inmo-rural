"""Crea o actualiza los usuarios de la base: `python -m coevo_api.db.usuarios`.

Es el único paso que entra con el superusuario. Se puede repetir: también sirve
para una base que ya existía y para aplicar claves nuevas.
"""

import logging
import os
from pathlib import Path

from sqlalchemy import Connection, text

from coevo_api.db.grupos import CONEXIONES_POR_REPLICA
from coevo_comun.base import crear_motor
from coevo_comun.secretos import leer_secreto

MIGRACIONES = "coevo_migraciones"
API = "coevo_api"
TRABAJADOR = "coevo_trabajador"
# No inician sesión. Plataforma la habilita la ficha que implemente sus operaciones.
PLATAFORMA = "coevo_plataforma"
# Dueño de las funciones que cruzan agencias.
FUNCIONES = "coevo_funciones"

# Durante un cambio de versión conviven dos réplicas.
MAXIMO_DE_CONEXIONES = {MIGRACIONES: 3, API: 2 * CONEXIONES_POR_REPLICA, TRABAJADOR: 2}
CARPETAS = {MIGRACIONES: "migraciones", API: "api", TRABAJADOR: "trabajador"}

SIN_PRIVILEGIOS = "NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS"
registro = logging.getLogger("coevo.db")


def leer_claves() -> dict[str, str]:
    raiz = Path(os.environ.get("COEVO_CLAVES", "/run/claves"))
    return {u: leer_secreto("base_clave", raiz / carpeta) for u, carpeta in CARPETAS.items()}


def _huella(conexion: Connection, usuario: str, clave: str) -> str:
    """Huella SCRAM calculada acá: la clave no viaja ni puede quedar en un registro."""
    psycopg = conexion.connection.driver_connection
    if psycopg is None:
        raise RuntimeError("La conexión a la base se cerró")
    huella: bytes = psycopg.pgconn.encrypt_password(
        clave.encode(), usuario.encode(), b"scram-sha-256"
    )
    return huella.decode()


def aplicar(conexion: Connection, claves: dict[str, str]) -> None:
    existentes = set(conexion.scalars(text("SELECT rolname FROM pg_roles")))
    base = conexion.scalar(text("SELECT quote_ident(current_database())"))
    conexion.exec_driver_sql(f"REVOKE ALL ON DATABASE {base} FROM PUBLIC")
    conexion.exec_driver_sql("REVOKE CREATE ON SCHEMA public FROM PUBLIC")
    for usuario, maximo in MAXIMO_DE_CONEXIONES.items():
        if usuario not in existentes:
            conexion.exec_driver_sql(f"CREATE ROLE {usuario}")
        huella = _huella(conexion, usuario, claves[usuario])
        conexion.exec_driver_sql(
            f"ALTER ROLE {usuario} LOGIN {SIN_PRIVILEGIOS} CONNECTION LIMIT {maximo}"
            f" PASSWORD '{huella}'"
        )
        conexion.exec_driver_sql(f"GRANT CONNECT ON DATABASE {base} TO {usuario}")
    for rol in (PLATAFORMA, FUNCIONES):
        if rol not in existentes:
            conexion.exec_driver_sql(f"CREATE ROLE {rol}")
        conexion.exec_driver_sql(f"ALTER ROLE {rol} NOLOGIN {SIN_PRIVILEGIOS}")
    # Para entregarle una función hay que poder tomar su rol, sin heredar sus políticas.
    conexion.exec_driver_sql(f"GRANT {FUNCIONES} TO {MIGRACIONES} WITH INHERIT FALSE, SET TRUE")
    conexion.exec_driver_sql(f"GRANT CREATE ON SCHEMA public TO {MIGRACIONES}, {FUNCIONES}")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    claves = leer_claves()
    motor = crear_motor()
    with motor.begin() as conexion:
        aplicar(conexion, claves)
    motor.dispose()
    registro.info("Usuarios de la base al día: %s", ", ".join(MAXIMO_DE_CONEXIONES))


if __name__ == "__main__":
    main()
