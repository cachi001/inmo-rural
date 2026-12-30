"""Aislamiento entre agencias con el usuario real de la API."""

from uuid import uuid4

import pytest
from sqlalchemy import Engine, text
from sqlalchemy.exc import DBAPIError, IntegrityError, ProgrammingError

from ensayo import DosAgencias
from inmorural_api.db.grupos import Grupos

pytestmark = pytest.mark.integracion

DE_AGENCIA = (
    "agencia",
    "membresia",
    "inmueble",
    "oferta",
    "revision",
    "comando",
    "actividad",
    "ubicacion",
    "permiso_precision",
    "canal",
    "baja_canal",
)
SIN_PERMISO = "42501"

# Tablas propias, sin las que instalan las extensiones ni la de control de Alembic.
SIN_PROTECCION = text("""
SELECT c.relname FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE c.relkind IN ('r', 'p') AND n.nspname NOT LIKE 'pg\\_%' AND n.nspname <> 'information_schema'
  AND c.relname <> 'alembic_version'
  AND NOT (c.relrowsecurity AND c.relforcerowsecurity)
  AND NOT EXISTS (SELECT FROM pg_depend d WHERE d.objid = c.oid AND d.deptype = 'e')
ORDER BY 1
""")


def codigo(error: DBAPIError) -> str | None:
    estado: str | None = getattr(error.orig, "sqlstate", None)
    return estado


def test_sin_filtro_solo_ve_su_agencia(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    for propia, ajena in ((a, b), (b, a)):
        with grupos.lectura.transaccion(agencia=propia.id) as conexion:
            for tabla in DE_AGENCIA:
                columna = "id" if tabla == "agencia" else "agencia_id"
                vistas = set(conexion.scalars(text(f"SELECT {columna} FROM {tabla}")))  # noqa: S608
                assert vistas <= {propia.id}, tabla
                assert ajena.id not in vistas
            ofertas = conexion.scalars(text("SELECT id FROM oferta WHERE referencia = 'campo-1'"))
            assert list(ofertas) == [propia.oferta]


def test_sin_agencia_no_hay_datos(grupos: Grupos, agencias: DosAgencias) -> None:
    with grupos.escritura.transaccion() as conexion:
        for tabla in DE_AGENCIA:
            assert conexion.scalar(text(f"SELECT count(*) FROM {tabla}")) == 0, tabla  # noqa: S608
    with pytest.raises(ProgrammingError) as error, grupos.escritura.transaccion() as conexion:
        conexion.execute(
            text(
                "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
                " VALUES (:a, :id, 'campo', 'X', 'f')"
            ),
            {"a": agencias[0].id, "id": uuid4()},
        )
    assert codigo(error.value) == SIN_PERMISO


def test_no_escribe_en_otra_agencia(
    grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    for orden in (
        "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
        " VALUES (:b, :nuevo, 'campo', 'X', 'f')",
        "UPDATE inmueble SET agencia_id = :b WHERE codigo = 'C-1'",
    ):
        with (
            pytest.raises(DBAPIError) as error,
            grupos.escritura.transaccion(agencia=a.id) as conexion,
        ):
            conexion.execute(text(orden), {"b": b.id, "nuevo": uuid4()})
        assert codigo(error.value) == SIN_PERMISO
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        cambio = conexion.execute(
            text("UPDATE oferta SET visibilidad = 'oculta' WHERE id = :o"), {"o": b.oferta}
        )
        assert cambio.rowcount == 0
    with administrador.connect() as conexion:
        total = conexion.scalar(
            text("SELECT count(*) FROM inmueble WHERE agencia_id = :b"), {"b": b.id}
        )
        assert total == 1


def test_la_conexion_reutilizada_no_conserva_nada(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    ajustes = text(
        "SELECT pg_backend_pid(), nullif(current_setting('inmorural.agencia', true), ''),"
        " nullif(current_setting('inmorural.persona', true), '')"
    )
    with grupos.sonda.connect() as primera, primera.begin():
        primera.execute(text("SELECT set_config('inmorural.agencia', :a, true)"), {"a": str(a.id)})
        proceso = primera.scalar(text("SELECT pg_backend_pid()"))
    # Tras confirmar.
    with grupos.sonda.connect() as segunda:
        assert tuple(segunda.execute(ajustes).one()) == (proceso, None, None)
        assert segunda.scalar(text("SELECT count(*) FROM oferta")) == 0

    for _ in range(6):  # Más vueltas que conexiones: alguna se reutiliza.
        with (
            pytest.raises(RuntimeError, match="falla"),
            grupos.escritura.transaccion(agencia=a.id, persona=a.persona),
        ):
            raise RuntimeError("falla de ensayo")
        with grupos.escritura.motor.connect() as conexion:
            assert tuple(conexion.execute(ajustes).one())[1:] == (None, None)
        with grupos.escritura.transaccion(agencia=b.id) as conexion:
            assert list(conexion.scalars(text("SELECT id FROM oferta"))) == [b.oferta]


def test_una_relacion_no_cruza_agencias(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        conexion.execute(
            text(
                "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion,"
                " visibilidad, disponibilidad)"
                " VALUES (:a, :id, :ajeno, 'x', 'venta', 'borrador', 'disponible')"
            ),
            {"a": a.id, "id": uuid4(), "ajeno": b.inmueble},
        )
    assert codigo(error.value) == "23503"


@pytest.mark.parametrize(
    "orden",
    [
        "UPDATE actividad SET tipo = 'otro'",
        "DELETE FROM actividad",
        "DELETE FROM oferta",
        "TRUNCATE oferta",
        "UPDATE agencia SET estado = 'suspendida'",
        "UPDATE persona SET nombre = 'x'",
        "SELECT * FROM invitacion",
        "SELECT * FROM solicitud_alta",
        "UPDATE solicitud_alta SET estado = 'aprobada'",
        "SET ROLE inmorural_plataforma",
        "SET ROLE inmorural_funciones",
        "ALTER TABLE oferta DISABLE ROW LEVEL SECURITY",
        "ALTER TABLE oferta NO FORCE ROW LEVEL SECURITY",
        "DROP POLICY oferta_de_agencia ON oferta",
        "CREATE TABLE intrusa (id int)",
        "CREATE TEMP TABLE intrusa (id int)",
        "SET ROLE inmorural_migraciones",
        "SET ROLE inmorural",
        "ALTER ROLE inmorural_api BYPASSRLS",
    ],
)
def test_la_api_no_tiene_privilegios_de_mas(
    orden: str, grupos: Grupos, agencias: DosAgencias
) -> None:
    with (
        pytest.raises(DBAPIError) as error,
        grupos.escritura.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text(orden))
    assert codigo(error.value) == SIN_PERMISO


def test_lectura_no_escribe(grupos: Grupos, agencias: DosAgencias) -> None:
    with (
        pytest.raises(DBAPIError) as error,
        grupos.lectura.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text("UPDATE oferta SET visibilidad = 'oculta'"))
    assert codigo(error.value) == "25006"


def test_agrega_actividad(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        conexion.execute(
            text(
                "INSERT INTO actividad (agencia_id, id, comando_id, secuencia, tipo, recurso,"
                " recurso_id, ocurrido_en) VALUES (:a, :id, :c, 1, 't', 'oferta', :o, now())"
            ),
            {"a": a.id, "id": uuid4(), "c": a.comando, "o": a.oferta},
        )
        assert conexion.scalar(text("SELECT count(*) FROM actividad")) == 2


def test_usuarios_sin_privilegios(administrador: Engine) -> None:
    with administrador.connect() as conexion:
        privilegiados = conexion.scalars(
            text(
                "SELECT rolname FROM pg_roles WHERE rolname LIKE 'inmorural\\_%'"
                " AND (rolsuper OR rolbypassrls OR rolcreaterole OR rolcreatedb OR rolreplication)"
            )
        )
        assert list(privilegiados) == []
        dueños = conexion.scalars(
            text("SELECT DISTINCT tableowner FROM pg_tables WHERE tablename = ANY(:t)"),
            {"t": [*DE_AGENCIA, "persona"]},
        )
        assert list(dueños) == ["inmorural_migraciones"]


def test_toda_tabla_esta_protegida(administrador: Engine) -> None:
    with administrador.connect() as conexion, conexion.begin() as transaccion:
        assert list(conexion.scalars(SIN_PROTECCION)) == []
        conexion.execute(text("CREATE TABLE sin_politica (id int)"))
        assert list(conexion.scalars(SIN_PROTECCION)) == ["sin_politica"]
        transaccion.rollback()
