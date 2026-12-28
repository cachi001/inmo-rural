"""Lecturas antes de elegir agencia, permisos de plataforma y quién ve a cada persona."""

from collections.abc import Iterator
from contextlib import contextmanager
from uuid import UUID, uuid4

import pytest
from sqlalchemy import Connection, Engine, text
from sqlalchemy.exc import DBAPIError

from ensayo import Agencia, DosAgencias
from inmorural_api.db.grupos import Grupos

pytestmark = pytest.mark.integracion

SIN_PERMISO = "42501"
VINCULOS = text("SELECT agencia_id FROM membresia")
AGENCIAS = text("SELECT id FROM agencia")
PERSONAS = text("SELECT id FROM persona")
POR_SLUG = text("SELECT agencia_por_slug(:slug)")
POR_IDENTIDAD = text("SELECT persona_por_identidad(:emisor, :sujeto)")


def codigo(error: DBAPIError) -> str | None:
    estado: str | None = getattr(error.orig, "sqlstate", None)
    return estado


def vincular(administrador: Engine, agencia: Agencia, persona: UUID, estado: str) -> None:
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :id, :p, 'vendedor', :estado, :p)"
            ),
            {"a": agencia.id, "id": uuid4(), "p": persona, "estado": estado},
        )


@pytest.mark.parametrize("estado", ["revocada", "suspendida", "pendiente"])
def test_solo_ve_sus_vinculos_activos(
    estado: str, grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    vincular(administrador, b, a.persona, estado)
    with grupos.lectura.transaccion(persona=a.persona) as conexion:
        assert list(conexion.scalars(VINCULOS)) == [a.id]
        assert list(conexion.scalars(AGENCIAS)) == [a.id]


def test_con_agencia_fijada_no_ve_sus_otros_vinculos(
    grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    vincular(administrador, b, a.persona, "activa")
    with grupos.lectura.transaccion(persona=a.persona) as conexion:
        assert set(conexion.scalars(VINCULOS)) == {a.id, b.id}
    with grupos.lectura.transaccion(agencia=a.id, persona=a.persona) as conexion:
        assert set(conexion.scalars(VINCULOS)) == {a.id}
        assert list(conexion.scalars(AGENCIAS)) == [a.id]


def test_leer_los_propios_no_permite_cambiarlos(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    with grupos.escritura.transaccion(persona=a.persona) as conexion:
        cambios = ("UPDATE membresia SET perfil = 'colaborador'", "UPDATE agencia SET nombre = 'x'")
        for orden in cambios:
            assert conexion.execute(text(orden)).rowcount == 0


def test_resuelve_el_slug_solo_de_una_agencia_activa(
    grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'suspendida' WHERE id = :b"), {"b": b.id}
        )
    with grupos.lectura.transaccion() as conexion:
        assert conexion.scalar(POR_SLUG, {"slug": f"ensayo-{a.id.hex[:12]}"}) == a.id
        assert conexion.scalar(POR_SLUG, {"slug": f"ensayo-{b.id.hex[:12]}"}) is None
        assert conexion.scalar(POR_SLUG, {"slug": "no-existe"}) is None
        # Resolver una dirección no permite listar agencias.
        assert list(conexion.scalars(AGENCIAS)) == []


@contextmanager
def como_plataforma(administrador: Engine, agencia: UUID) -> Iterator[Connection]:
    """Plataforma todavía no inicia sesión: se toma su rol, con sus permisos y políticas."""
    with administrador.connect() as conexion, conexion.begin():
        conexion.execute(text("SET LOCAL ROLE inmorural_plataforma"))
        conexion.execute(
            text("SELECT set_config('inmorural.agencia', :a, true)"), {"a": str(agencia)}
        )
        yield conexion


def test_plataforma_da_de_alta_y_cambia_el_estado(administrador: Engine) -> None:
    agencia = uuid4()
    valores: dict[str, object] = {"a": agencia, "p": uuid4(), "m": uuid4(), "c": uuid4()}
    valores["slug"] = f"alta-{uuid4().hex[:12]}"
    with como_plataforma(administrador, agencia) as conexion:
        for orden in (
            "INSERT INTO agencia (id, slug, nombre, contacto, estado, zona_horaria)"
            " VALUES (:a, :slug, 'Alta', 'canal', 'activa', 'America/Argentina/Cordoba')",
            "INSERT INTO persona (id, emisor, sujeto, nombre)"
            " VALUES (:p, 'https://ensayo.invalid', CAST(:p AS text), 'Persona')",
            "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
            " VALUES (:a, :m, :p, 'encargado', 'activa', :p)",
            "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado)"
            " VALUES (:a, :c, :p, :c, 'alta', 'firma', 'pendiente')",
        ):
            conexion.execute(text(orden), valores)
    with como_plataforma(administrador, agencia) as conexion:
        cambio = conexion.execute(
            text(
                "UPDATE agencia SET estado = 'suspendida', motivo_estado = 'ensayo',"
                " version = version + 1 WHERE id = :a AND version = 1"
            ),
            valores,
        )
        assert cambio.rowcount == 1
        estado = conexion.execute(text("SELECT estado, version FROM agencia")).one()
        assert tuple(estado) == ("suspendida", 2)


@pytest.mark.parametrize(
    "orden",
    [
        "SELECT * FROM inmueble",
        "SELECT * FROM oferta",
        "SELECT * FROM revision",
        "SELECT * FROM membresia",
        "SELECT nombre FROM agencia",
        "SELECT nombre FROM persona",
        "UPDATE agencia SET nombre = 'x'",
        "DELETE FROM agencia",
    ],
)
def test_plataforma_no_lee_la_cartera(
    orden: str, agencias: DosAgencias, administrador: Engine
) -> None:
    with (
        pytest.raises(DBAPIError) as error,
        como_plataforma(administrador, agencias[0].id) as conexion,
    ):
        conexion.execute(text(orden))
    assert codigo(error.value) == SIN_PERMISO


def test_cada_persona_se_ve_a_si_misma(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    with grupos.lectura.transaccion(persona=a.persona) as conexion:
        assert list(conexion.scalars(PERSONAS)) == [a.persona]
    with grupos.lectura.transaccion() as conexion:
        assert list(conexion.scalars(PERSONAS)) == []


def test_una_agencia_ve_a_quienes_tuvieron_vinculo(
    grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    with grupos.lectura.transaccion(agencia=a.id) as conexion:
        assert list(conexion.scalars(PERSONAS)) == [a.persona]
    vincular(administrador, a, b.persona, "revocada")
    with grupos.lectura.transaccion(agencia=a.id) as conexion:
        assert set(conexion.scalars(PERSONAS)) == {a.persona, b.persona}
    with grupos.lectura.transaccion(agencia=b.id) as conexion:
        assert list(conexion.scalars(PERSONAS)) == [b.persona]


def identidad(persona: UUID) -> dict[str, str]:
    """La identidad con la que `sembrar` registra a cada persona."""
    return {"emisor": "https://ensayo.invalid", "sujeto": str(persona)}


def test_la_api_encuentra_a_quien_inicio_sesion(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    with grupos.lectura.transaccion() as conexion:
        assert conexion.scalar(POR_IDENTIDAD, identidad(a.persona)) == a.persona
        otro_emisor = identidad(a.persona) | {"emisor": "https://otro.invalid"}
        assert conexion.scalar(POR_IDENTIDAD, otro_emisor) is None
        assert conexion.scalar(POR_IDENTIDAD, identidad(uuid4())) is None
        # Encontrar a una persona no permite listarlas.
        assert list(conexion.scalars(PERSONAS)) == []


def test_plataforma_reutiliza_una_persona_registrada(
    agencias: DosAgencias, administrador: Engine
) -> None:
    conocida = agencias[0].persona
    agencia = uuid4()
    valores: dict[str, object] = {"a": agencia, "m": uuid4()}
    valores["slug"] = f"alta-{uuid4().hex[:12]}"
    with como_plataforma(administrador, agencia) as conexion:
        valores["p"] = conexion.scalar(POR_IDENTIDAD, identidad(conocida))
        assert valores["p"] == conocida
        for orden in (
            "INSERT INTO agencia (id, slug, nombre, contacto, estado, zona_horaria)"
            " VALUES (:a, :slug, 'Alta', 'canal', 'activa', 'America/Argentina/Cordoba')",
            "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
            " VALUES (:a, :m, :p, 'encargado', 'activa', :p)",
        ):
            conexion.execute(text(orden), valores)
