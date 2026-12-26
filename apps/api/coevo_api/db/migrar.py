"""Aplica las migraciones pendientes: `python -m coevo_api.db.migrar`."""

import logging
import sys

from alembic import command
from alembic.config import Config
from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import Connection, Engine, text
from sqlalchemy.exc import DBAPIError

from coevo_comun.base import crear_motor

# Número fijo y arbitrario: impide dos migraciones a la vez en la misma base.
CANDADO = 20_261_226
ESPERA_DEL_CANDADO = 30_000
registro = logging.getLogger("coevo.db")


class MigracionFallida(RuntimeError):
    """Nombra la migración y el tipo de error, sin los datos que lo causaron."""


def configuracion() -> Config:
    config = Config()
    config.set_main_option("script_location", "coevo_api.db:migraciones")
    config.set_main_option("path_separator", "os")
    return config


def _version(conexion: Connection) -> str | None:
    with conexion.begin():
        return MigrationContext.configure(conexion).get_current_revision()


def _causa(error: Exception) -> str:
    codigo = getattr(error.orig, "sqlstate", None) if isinstance(error, DBAPIError) else None
    return f"{type(error).__name__} {codigo}" if codigo else type(error).__name__


def migrar(motor: Engine, config: Config | None = None) -> str:
    """Lleva la base a la última migración conocida y devuelve su número."""
    config = config or configuracion()
    guiones = ScriptDirectory.from_config(config)
    ultima = guiones.get_current_head()
    if ultima is None:
        raise MigracionFallida("No hay migraciones")
    with motor.connect() as conexion:
        with conexion.begin():
            conexion.execute(text("SELECT pg_advisory_lock(:candado)"), {"candado": CANDADO})
        try:
            actual = _version(conexion)
            # Al volver a una versión anterior, la base queda adelantada a propósito.
            if actual is not None and int(actual) > int(ultima):
                registro.info("La base está en %s, posterior a %s", actual, ultima)
                return actual
            config.attributes["conexion"] = conexion
            try:
                command.upgrade(config, "head")
            except Exception as error:
                conexion.rollback()
                hecha = _version(conexion)
                pendientes = [g.revision for g in guiones.iterate_revisions(ultima, hecha)]
                raise MigracionFallida(
                    f"Falló la migración {pendientes[-1]} ({_causa(error)});"
                    f" la base quedó en {hecha or 'cero'}"
                ) from error
        finally:
            if not conexion.invalidated:
                conexion.rollback()  # Alembic puede dejar abierta su última lectura.
                with conexion.begin():
                    conexion.execute(
                        text("SELECT pg_advisory_unlock(:candado)"), {"candado": CANDADO}
                    )
    return ultima


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    motor = crear_motor(limite_de_consulta=0, limite_de_bloqueo=ESPERA_DEL_CANDADO)
    try:
        registro.info("Base en la migración %s", migrar(motor))
    except MigracionFallida as error:
        registro.error("%s", error)
        return 1
    finally:
        motor.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(main())
