"""Aplica las migraciones pendientes: `python -m inmorural_api.db.migrar`."""

import sys

from alembic import command
from alembic.config import Config
from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import Connection, Engine, text

from inmorural_comun.base import crear_motor
from inmorural_comun.telemetria import datos_del_error, iniciar, registro

# Número fijo y arbitrario: impide dos migraciones a la vez en la misma base.
CANDADO = 20_261_226
ESPERA_DEL_CANDADO = 30_000


class MigracionFallida(RuntimeError):
    """Nombra la migración y el tipo de error, sin los datos que lo causaron."""

    def __init__(self, mensaje: str, datos: dict[str, str] | None = None) -> None:
        super().__init__(mensaje)
        self.datos = datos or {}


def configuracion() -> Config:
    config = Config()
    config.set_main_option("script_location", "inmorural_api.db:migraciones")
    config.set_main_option("path_separator", "os")
    return config


def _version(conexion: Connection) -> str | None:
    with conexion.begin():
        return MigrationContext.configure(conexion).get_current_revision()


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
                registro.info(
                    "La base está adelantada", migracion=actual, **{"migracion.ultima": ultima}
                )
                return actual
            config.attributes["conexion"] = conexion
            try:
                command.upgrade(config, "head")
            except Exception as error:
                conexion.rollback()
                hecha = _version(conexion)
                pendientes = [g.revision for g in guiones.iterate_revisions(ultima, hecha)]
                causa = datos_del_error(error)
                raise MigracionFallida(
                    f"Falló la migración {pendientes[-1]} ({' '.join(causa.values())});"
                    f" la base quedó en {hecha or 'cero'}",
                    {"migracion": pendientes[-1], **causa},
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
    iniciar("inmorural-migraciones")
    motor = crear_motor(limite_de_consulta=0, limite_de_bloqueo=ESPERA_DEL_CANDADO)
    try:
        registro.info("Base al día", migracion=migrar(motor))
    except MigracionFallida as error:
        registro.error("Falló una migración", **error.datos)
        return 1
    finally:
        motor.dispose()
    return 0


if __name__ == "__main__":
    sys.exit(main())
