"""Crea o actualiza los usuarios de la base: `python -m inmorural_api.db.usuarios`.

Es el único paso que entra con el superusuario. Se puede repetir: también sirve
para una base que ya existía y para aplicar claves nuevas.
"""

from sqlalchemy import Connection, text

from inmorural_api.db.grupos import (
    CONEXIONES_DE_PLATAFORMA,
    CONEXIONES_POR_REPLICA,
    USUARIO_DE_PLATAFORMA,
    clave_de,
)
from inmorural_comun.base import crear_motor
from inmorural_comun.telemetria import iniciar, registro

MIGRACIONES = "inmorural_migraciones"
API = "inmorural_api"
TRABAJADOR = "inmorural_trabajador"
# Lo usa la API para las operaciones de quien administra InmoRural.
PLATAFORMA = USUARIO_DE_PLATAFORMA
# Dueño de las funciones que cruzan agencias. No inicia sesión.
FUNCIONES = "inmorural_funciones"

# Durante un cambio de versión conviven dos réplicas.
MAXIMO_DE_CONEXIONES = {
    MIGRACIONES: 3,
    API: 2 * CONEXIONES_POR_REPLICA,
    TRABAJADOR: 2,
    PLATAFORMA: 2 * CONEXIONES_DE_PLATAFORMA,
}
CARPETAS = {
    MIGRACIONES: "migraciones",
    API: "api",
    TRABAJADOR: "trabajador",
    PLATAFORMA: "plataforma",
}

SIN_PRIVILEGIOS = "NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS"


def leer_claves() -> dict[str, str]:
    return {usuario: clave_de(carpeta) for usuario, carpeta in CARPETAS.items()}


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
    # Solo el superusuario la puede instalar. La imagen la trae en la base inicial, no en otras.
    # Instalarla tarda más que el límite de una consulta.
    conexion.exec_driver_sql("SET LOCAL statement_timeout = '60s'")
    conexion.exec_driver_sql("CREATE EXTENSION IF NOT EXISTS postgis WITH SCHEMA public")
    for usuario, maximo in MAXIMO_DE_CONEXIONES.items():
        if usuario not in existentes:
            conexion.exec_driver_sql(f"CREATE ROLE {usuario}")
        huella = _huella(conexion, usuario, claves[usuario])
        conexion.exec_driver_sql(
            f"ALTER ROLE {usuario} LOGIN {SIN_PRIVILEGIOS} CONNECTION LIMIT {maximo}"
            f" PASSWORD '{huella}'"
        )
        conexion.exec_driver_sql(f"GRANT CONNECT ON DATABASE {base} TO {usuario}")
    if FUNCIONES not in existentes:
        conexion.exec_driver_sql(f"CREATE ROLE {FUNCIONES}")
    conexion.exec_driver_sql(f"ALTER ROLE {FUNCIONES} NOLOGIN {SIN_PRIVILEGIOS}")
    # Para entregarle una función hay que poder tomar su rol, sin heredar sus políticas.
    conexion.exec_driver_sql(f"GRANT {FUNCIONES} TO {MIGRACIONES} WITH INHERIT FALSE, SET TRUE")
    conexion.exec_driver_sql(f"GRANT CREATE ON SCHEMA public TO {MIGRACIONES}, {FUNCIONES}")


def main() -> None:
    iniciar("inmorural-usuarios")
    claves = leer_claves()
    motor = crear_motor()
    with motor.begin() as conexion:
        aplicar(conexion, claves)
    motor.dispose()
    registro.info("Usuarios de la base al día")


if __name__ == "__main__":
    main()
