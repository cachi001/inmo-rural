"""C-22c: las inmobiliarias con tareas listas se turnan en la cola."""

import time
from collections.abc import Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event
from uuid import UUID, uuid4

import pytest
from alembic import command
from sqlalchemy import Connection, Engine, text
from sqlalchemy.exc import DBAPIError

from ensayo import CrearBase, abrir, sembrar
from inmorural_api.db.migrar import configuracion, migrar
from inmorural_api.db.usuarios import MIGRACIONES, TRABAJADOR
from inmorural_comun.base import Grupo, crear_motor
from inmorural_worker import __main__ as principal
from inmorural_worker.cola import (
    MAXIMO_DE_INTENTOS,
    SEGUNDOS_DE_ESPERA_PARA_AVISAR,
    Trabajo,
    Vuelta,
    atender_la_siguiente,
)

pytestmark = pytest.mark.integracion

SIN_PERMISO = "42501"
ENCOLAR = text(
    "INSERT INTO trabajo (agencia_id, id, comando_id, tipo, recurso_id, disponible_en)"
    " SELECT :a, gen_random_uuid(), :c, 'preparar_copia', gen_random_uuid(),"
    " now() - interval '1 hour' + n * interval '1 millisecond' FROM generate_series(1, :n) n"
)


class Orden:
    """Tarea de ensayo: anota de qué agencia es cada una, en orden."""

    def __init__(self, fallan: UUID | None = None) -> None:
        self.agencias: list[UUID] = []
        self.recursos: list[UUID] = []
        self.fallan = fallan

    def preparar(self, trabajo: Trabajo) -> None:
        self.agencias.append(trabajo.agencia)
        self.recursos.append(trabajo.recurso)
        if trabajo.agencia == self.fallan:
            raise RuntimeError("Falla de ensayo")

    def confirmar(self, conexion: Connection, trabajo: Trabajo, resultado: None) -> None:
        pass


@pytest.fixture(scope="module")
def trabajadores(base: str, claves: dict[str, str]) -> Iterator[tuple[Grupo, Grupo]]:
    def uno() -> Grupo:
        motor = crear_motor(usuario=TRABAJADOR, clave=claves[TRABAJADOR], base=base)
        return Grupo(motor, conexiones=1, cola=0, solo_lectura=False)

    dos = uno(), uno()
    yield dos
    for grupo in dos:
        grupo.motor.dispose()


@pytest.fixture
def tres(administrador: Engine) -> list[UUID]:
    """Tres agencias en el orden de la vuelta, con la cola vacía."""
    with administrador.begin() as conexion:
        conexion.execute(text("DELETE FROM trabajo"))
        return sorted(sembrar(conexion).id for _ in range(3))


def encolar(administrador: Engine, agencia: UUID, cuantas: int) -> None:
    with administrador.begin() as conexion:
        comando = conexion.scalar(
            text("SELECT id FROM comando WHERE agencia_id = :a"), {"a": agencia}
        )
        conexion.execute(ENCOLAR, {"a": agencia, "c": comando, "n": cuantas})


def atender(grupo: Grupo, tarea: Orden, veces: int, vuelta: Vuelta) -> None:
    for _ in range(veces):
        atender_la_siguiente(grupo, {"preparar_copia": tarea}, vuelta=vuelta)


def letras(tarea: Orden, agencias: Sequence[UUID]) -> str:
    return "".join("ABC"[agencias.index(a)] for a in tarea.agencias)


def test_lo_que_acumula_una_no_demora_a_otra(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    a, b, _ = tres
    tarea, vuelta = Orden(), Vuelta()
    encolar(administrador, a, 300)
    atender(trabajadores[0], tarea, 3, vuelta)
    encolar(administrador, b, 1)
    atender(trabajadores[0], tarea, 3, vuelta)
    assert letras(tarea, tres) == "AAABAA"


def test_una_tercera_entra_en_la_misma_vuelta(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    a, b, c = tres
    tarea, vuelta = Orden(), Vuelta()
    encolar(administrador, a, 50)
    encolar(administrador, b, 50)
    atender(trabajadores[0], tarea, 4, vuelta)
    encolar(administrador, c, 2)
    atender(trabajadores[0], tarea, 8, vuelta)
    assert letras(tarea, tres) == "ABAB" + "CABCABAB"


def test_dentro_de_una_agencia_va_primero_la_mas_antigua(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    encolar(administrador, tres[0], 5)
    with administrador.connect() as conexion:
        esperado = list(
            conexion.scalars(text("SELECT recurso_id FROM trabajo ORDER BY disponible_en"))
        )
    tarea = Orden()
    atender(trabajadores[0], tarea, 5, Vuelta())
    assert tarea.recursos == esperado


def test_las_que_fallan_tambien_gastan_su_turno(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    a, b, _ = tres
    tarea = Orden(fallan=a)
    encolar(administrador, a, 20)
    encolar(administrador, b, 3)
    atender(trabajadores[0], tarea, 6, Vuelta())
    assert letras(tarea, tres) == "ABABAB"


def test_una_suspendida_no_ocupa_turno(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    for agencia in tres:
        encolar(administrador, agencia, 3)
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'suspendida' WHERE id = :a"), {"a": tres[1]}
        )
    tarea = Orden()
    atender(trabajadores[0], tarea, 5, Vuelta())
    assert letras(tarea, tres) == "ACACA"


def test_las_agotadas_no_hacen_esperar_a_otra(
    tres: list[UUID],
    trabajadores: tuple[Grupo, Grupo],
    administrador: Engine,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """El trabajador real, con esperas de 60 s: si una agotada lo detuviera, B no llegaría."""
    monkeypatch.setenv("INMORURAL_WORKER_ESTADO", str(tmp_path / "estado"))
    a, b, _ = tres
    encolar(administrador, a, 5)
    with administrador.begin() as conexion:
        conexion.execute(text("UPDATE trabajo SET intentos = :n"), {"n": MAXIMO_DE_INTENTOS})
    encolar(administrador, b, 2)
    tarea, detener = Orden(), Event()
    with ThreadPoolExecutor(1) as hilos:
        corriendo = hilos.submit(
            principal.ejecutar, trabajadores[0].motor, detener, 60, {"preparar_copia": tarea}
        )
        limite = time.monotonic() + 15
        while len(tarea.agencias) < 2 and time.monotonic() < limite:
            time.sleep(0.05)
        detener.set()
        corriendo.result(timeout=15)
    assert letras(tarea, tres) == "BB"


@pytest.mark.parametrize(
    ("lista_hace", "avisos"), [(0, 0), (SEGUNDOS_DE_ESPERA_PARA_AVISAR + 5, 1)]
)
def test_avisa_la_tarea_que_espero_demasiado(
    lista_hace: int,
    avisos: int,
    tres: list[UUID],
    trabajadores: tuple[Grupo, Grupo],
    administrador: Engine,
    capsys: pytest.CaptureFixture[str],
) -> None:
    encolar(administrador, tres[0], 1)
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE trabajo SET disponible_en = now() - make_interval(secs => :s)"),
            {"s": lista_hace},
        )
    tarea = Orden()
    atender(trabajadores[0], tarea, 1, Vuelta())
    assert len(tarea.agencias) == 1
    assert capsys.readouterr().out.count("Una tarea esperó demasiado") == avisos


def test_conviven_las_dos_versiones_del_trabajador(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    """El anterior busca con la función sin argumentos. Cada tarea se hace una sola vez."""
    from inmorural_worker.cola import atender as atender_una
    from inmorural_worker.cola import tomar

    for agencia in tres[:2]:
        encolar(administrador, agencia, 20)
    tarea = Orden()
    nuevo, anterior = trabajadores

    def con_la_anterior() -> None:
        while True:
            with anterior.transaccion() as conexion:
                fila = conexion.execute(text("SELECT * FROM proximo_trabajo()")).one_or_none()
            if fila is None:
                return
            trabajo = tomar(anterior, fila.agencia, fila.trabajo)
            if trabajo:
                atender_una(anterior, trabajo, {"preparar_copia": tarea})

    def con_la_nueva() -> None:
        vuelta = Vuelta(encontro=True)
        while vuelta.encontro:
            atender_la_siguiente(nuevo, {"preparar_copia": tarea}, vuelta=vuelta)

    with ThreadPoolExecutor(2) as hilos:
        for hilo in [hilos.submit(con_la_anterior), hilos.submit(con_la_nueva)]:
            hilo.result(timeout=30)
    assert len(tarea.recursos) == len(set(tarea.recursos)) == 40
    with administrador.connect() as conexion:
        estados = conexion.execute(
            text("SELECT estado, intentos, count(*) FROM trabajo GROUP BY 1, 2")
        ).all()
    assert [tuple(e) for e in estados] == [("completo", 1, 40)]


def test_la_funcion_entrega_dos_identificadores_y_solo_al_trabajador(
    tres: list[UUID], trabajadores: tuple[Grupo, Grupo], administrador: Engine
) -> None:
    encolar(administrador, tres[0], 1)
    proximo = text("SELECT * FROM proximo_trabajo(CAST(:u AS uuid))")
    with trabajadores[0].transaccion() as conexion:
        fila = conexion.execute(proximo, {"u": uuid4()}).mappings().one()
    assert set(fila) == {"agencia", "trabajo"} and fila["agencia"] == tres[0]
    for rol in ("inmorural_api", "inmorural_plataforma"):
        with pytest.raises(DBAPIError) as error, administrador.begin() as conexion:
            conexion.execute(text(f"SET LOCAL ROLE {rol}"))
            conexion.execute(proximo, {"u": None})
        assert getattr(error.value.orig, "sqlstate", None) == SIN_PERMISO
    with administrador.connect() as conexion:
        funciones = conexion.execute(
            text(
                "SELECT pg_get_userbyid(proowner), prosecdef, provolatile FROM pg_proc"
                " WHERE proname = 'proximo_trabajo'"
            )
        ).all()
    # Las dos: la de la versión anterior sigue disponible.
    assert [tuple(f) for f in funciones] == [("inmorural_funciones", True, "s")] * 2


def test_la_migracion_se_deshace_sin_tocar_las_tareas(
    crear_base: CrearBase, claves: dict[str, str]
) -> None:
    base = crear_base()
    administrador = crear_motor(usuario="inmorural", base=base)
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        migrar(motor)
        with administrador.begin() as conexion:
            agencia = sembrar(conexion).id
        encolar(administrador, agencia, 3)
        for paso, funciones in (("0022", 1), ("0023", 2)):
            with motor.connect() as conexion:
                config = configuracion()
                config.attributes["conexion"] = conexion
                (command.downgrade if paso == "0022" else command.upgrade)(config, paso)
                conexion.commit()
            with administrador.connect() as conexion:
                cuenta = text("SELECT count(*) FROM pg_proc WHERE proname = 'proximo_trabajo'")
                assert conexion.scalar(cuenta) == funciones
                assert conexion.scalar(text("SELECT count(*) FROM trabajo")) == 3
    administrador.dispose()
