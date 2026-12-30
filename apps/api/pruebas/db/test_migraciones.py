"""Migraciones repetidas, cortadas, simultáneas, defectuosas y adelantadas."""

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from alembic import command
from sqlalchemy import Engine, text

import inmorural_api.db
from ensayo import CrearBase, abrir, sembrar
from inmorural_api.catalogo.filtros import valores
from inmorural_api.catalogo.modelos import Busqueda
from inmorural_api.catalogo.rutas import CATALOGO
from inmorural_api.db.migrar import MigracionFallida, configuracion, migrar
from inmorural_api.db.usuarios import API, MIGRACIONES
from inmorural_comun.base import crear_motor

pytestmark = pytest.mark.integracion

RECUENTO = text("""
SELECT string_agg(relname || '=' || (xpath('/row/n/text()',
  query_to_xml(format('SELECT count(*) AS n FROM %I', relname), false, true, '')))[1]::text,
  ',' ORDER BY relname)
FROM pg_class WHERE relkind = 'r' AND relnamespace = 'public'::regnamespace
""")
ESQUEMA = text("""
SELECT md5(string_agg(linea, '|' ORDER BY linea)) FROM (
  SELECT table_name || column_name || data_type || is_nullable AS linea
    FROM information_schema.columns WHERE table_schema = 'public'
  UNION ALL SELECT indexdef FROM pg_indexes WHERE schemaname = 'public'
  UNION ALL SELECT conname || pg_get_constraintdef(oid) FROM pg_constraint
    WHERE connamespace = 'public'::regnamespace
  UNION ALL SELECT tablename || policyname || coalesce(qual, '') FROM pg_policies
) t
""")


def tablas(motor: Engine) -> list[str]:
    with motor.connect() as conexion:
        return list(
            conexion.scalars(
                text(
                    "SELECT tablename FROM pg_tables WHERE schemaname = 'public'"
                    # Es de PostGIS, no de una migración.
                    " AND tablename <> 'spatial_ref_sys'"
                )
            )
        )


def test_repetir_no_cambia_nada(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()
    administrador = crear_motor(usuario="inmorural", base=base)
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        assert migrar(motor) == "0022"
        with administrador.begin() as conexion:
            sembrar(conexion)
            antes = (conexion.scalar(ESQUEMA), conexion.scalar(RECUENTO))
        assert migrar(motor) == "0022"
    with administrador.connect() as conexion:
        assert (conexion.scalar(ESQUEMA), conexion.scalar(RECUENTO)) == antes
    administrador.dispose()


def test_un_corte_no_deja_tablas_a_medias(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()
    administrador = crear_motor(usuario="inmorural", base=base)
    entorno = os.environ | {"INMORURAL_BASE_USUARIO": MIGRACIONES, "INMORURAL_BASE_NOMBRE": base}
    entorno["INMORURAL_SECRETOS"] = str(
        Path(os.environ.get("INMORURAL_CLAVES", "/run/claves")) / "migraciones"
    )
    esperando = text(
        "SELECT count(*) FROM pg_stat_activity WHERE datname = :b AND usename = :u"
        " AND wait_event_type = 'Lock'"
    )
    # Una tabla homónima sin confirmar detiene la migración después de crear las anteriores.
    bloqueador = crear_motor(usuario="inmorural", base=base)
    with bloqueador.connect() as traba:
        traba.execute(text("SET idle_in_transaction_session_timeout = 0"))
        traba.execute(text("CREATE TABLE oferta (id int)"))
        proceso = subprocess.Popen([sys.executable, "-m", "inmorural_api.db.migrar"], env=entorno)
        limite = time.monotonic() + 20
        detenida = 0
        while not detenida and time.monotonic() < limite:
            time.sleep(0.1)
            with administrador.connect() as conexion:
                detenida = conexion.scalar(esperando, {"b": base, "u": MIGRACIONES}) or 0
        assert detenida == 1
        proceso.kill()
        proceso.wait(timeout=10)
        traba.rollback()
    bloqueador.dispose()
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        # El candado se toma cuando la base termina de descartar la sesión cortada.
        limite = time.monotonic() + 20
        activas = text("SELECT count(*) FROM pg_stat_activity WHERE datname = :b AND usename = :u")
        with administrador.connect() as conexion:
            while conexion.scalar(activas, {"b": base, "u": MIGRACIONES}):
                assert time.monotonic() < limite
                conexion.rollback()
                time.sleep(0.1)
        assert tablas(administrador) in ([], ["alembic_version"])
        assert migrar(motor) == "0022"
    assert len(tablas(administrador)) == 26
    administrador.dispose()


def test_dos_a_la_vez(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()

    def una(_: int) -> str:
        with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
            return migrar(motor)

    with ThreadPoolExecutor(2) as hilos:
        assert list(hilos.map(una, range(2))) == ["0022", "0022"]


def test_una_defectuosa_se_nombra_y_no_deja_rastro(
    crear_base: CrearBase, claves: dict[str, str], tmp_path: Path
) -> None:
    base = crear_base()
    (tmp_path / "v0023_rota.py").write_text(
        'from alembic import op\nrevision = "0023"\ndown_revision = "0022"\n'
        'def upgrade():\n    op.execute("CREATE TABLE a_medias (id int)")\n'
        "    op.execute(\"SELECT 'dato-privado'::int\")\n",
        encoding="utf-8",
    )
    config = configuracion()
    propias = Path(inmorural_api.db.__file__).parent / "migraciones/versions"
    config.set_main_option("version_locations", f"{propias}:{tmp_path}")
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        with pytest.raises(MigracionFallida) as error:
            migrar(motor, config)
        assert "0022" in str(error.value)
        assert "22P02" in str(error.value)
        assert "dato-privado" not in str(error.value)
        assert "a_medias" not in tablas(motor)
        assert migrar(motor) == "0022"


def test_una_version_anterior_acepta_la_base_adelantada(
    crear_base: CrearBase, claves: dict[str, str]
) -> None:
    base = crear_base()
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        migrar(motor)
        with motor.begin() as conexion:
            conexion.execute(text("UPDATE alembic_version SET version_num = '0099'"))
        assert migrar(motor) == "0099"


def test_la_version_anterior_sigue_leyendo_lo_publico(
    crear_base: CrearBase, claves: dict[str, str]
) -> None:
    """Durante una entrega la API anterior sigue atendiendo, con sus consultas ya preparadas."""
    base = crear_base()
    ficha = text("SELECT * FROM ficha_publica_completa('no-existe', 'campo-1')")
    # Con los parámetros aparte, como la consulta de la API.
    catalogo = valores("no-existe", Busqueda())
    with (
        abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor,
        abrir(API, claves[API], base) as api,
        api.connect() as conexion,
    ):
        config = configuracion()
        with motor.connect() as propia:
            config.attributes["conexion"] = propia
            command.upgrade(config, "0015")
        for _ in range(10):  # Desde la sexta, psycopg la deja preparada.
            assert conexion.execute(ficha).all() == []
            assert conexion.execute(CATALOGO, catalogo).all() == []
            conexion.commit()
        assert migrar(motor) == "0022"
        assert conexion.execute(ficha).all() == []
        assert conexion.execute(CATALOGO, catalogo).all() == []


def test_bajar_no_deja_restos(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()
    administrador = crear_motor(usuario="inmorural", base=base)
    propias = text(
        "SELECT count(*) FROM pg_proc WHERE proname IN ('foto_revision_asociable',"
        " 'foto_revision_congelada', 'foto_revision_sin_reordenar',"
        " 'imagenes_publicas', 'imagen_publica', 'portadas_publicas',"
        " 'oferta_deja_de_ofrecerse')"
    )
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        assert migrar(motor) == "0022"
        with administrador.begin() as conexion:
            sembrar(conexion)
            antes = conexion.scalar(ESQUEMA)
        config = configuracion()
        with motor.connect() as conexion:
            config.attributes["conexion"] = conexion
            command.downgrade(config, "0015")
        assert not {"foto_revision", "canal", "baja_canal"} & set(tablas(administrador))
        with administrador.connect() as conexion:
            assert conexion.scalar(propias) == 0
        # Volver a subir deja el mismo esquema y los datos que ya estaban.
        assert migrar(motor) == "0022"
    with administrador.connect() as conexion:
        assert conexion.scalar(propias) == 7
        assert conexion.scalar(ESQUEMA) == antes
        assert conexion.scalar(text("SELECT count(*) FROM oferta")) == 1
    administrador.dispose()
