"""El reparto de turnos, sin base: topes, alternancia y que ningún lugar se pierda."""

import asyncio
from contextlib import AsyncExitStack

import pytest

from inmorural_api.db import grupos as g
from inmorural_api.limites.tipos import DE_CADA_OPERACION, TIPOS, Tipo, tipo_de
from inmorural_api.limites.turnos import Turnos
from inmorural_comun.base import CupoAgotado

CORTO = Tipo("ensayo", en_curso=2, en_espera=8, plazo=0.05)
LARGO = Tipo("ensayo", en_curso=1, en_espera=8, plazo=5)


async def _anotar(turnos: Turnos, agencia: str, persona: str | None, paso: list[str]) -> None:
    async with turnos.tomar(agencia, persona):
        paso.append(persona or agencia)
        await asyncio.sleep(0)


def test_ninguna_inmobiliaria_pasa_de_la_mitad() -> None:
    for tipo in TIPOS:
        assert tipo.en_curso_por_agencia <= max(1, tipo.en_curso / 2)
        assert tipo.por_agencia <= max(1, tipo.en_curso / 2) + tipo.en_espera / 2
        assert tipo.por_persona <= (tipo.por_agencia + 1) / 2


def test_las_conexiones_por_replica_no_cambian() -> None:
    assert g.CONEXIONES_POR_REPLICA == 11


def test_los_que_corren_a_la_vez_entran_en_los_hilos() -> None:
    # El servidor atiende las operaciones con 40 hilos. Tiene que sobrar lugar.
    assert sum(tipo.en_curso for tipo in TIPOS) <= 30


def test_una_galeria_entera_tiene_lugar() -> None:
    assert DE_CADA_OPERACION["E04_03"].por_agencia >= 30
    assert tipo_de("E07_04", "GET").por_persona >= 30


def test_el_exceso_se_rechaza_y_la_otra_entra() -> None:
    async def ensayar() -> None:
        turnos = Turnos(CORTO)
        async with AsyncExitStack() as pila:
            await pila.enter_async_context(turnos.tomar("a"))
            esperan = [asyncio.create_task(_anotar(turnos, "a", None, [])) for _ in range(4)]
            await asyncio.sleep(0)
            with pytest.raises(CupoAgotado):
                await pila.enter_async_context(turnos.tomar("a"))
            await pila.enter_async_context(turnos.tomar("b"))
            # Los que esperaban vencieron su plazo sin pasar.
            resultados = await asyncio.gather(*esperan, return_exceptions=True)
            assert [type(r) for r in resultados] == [CupoAgotado] * 4
            assert turnos.presentes == 2
        assert turnos.presentes == 0

    asyncio.run(ensayar())


def test_los_turnos_se_alternan() -> None:
    async def ensayar() -> list[str]:
        turnos, paso = Turnos(LARGO), list[str]()
        async with asyncio.TaskGroup() as tareas:
            async with turnos.tomar("a"):
                for agencia in ("a", "a", "a", "a", "b", "b"):
                    tareas.create_task(_anotar(turnos, agencia, None, paso))
                await asyncio.sleep(0)
        assert turnos.presentes == 0
        return paso

    assert asyncio.run(ensayar()) == ["b", "a", "b", "a", "a", "a"]


def test_una_persona_no_ocupa_todo_ni_pasa_siempre_primero() -> None:
    async def ensayar() -> None:
        turnos, paso = Turnos(LARGO), list[str]()
        async with asyncio.TaskGroup() as tareas:
            async with turnos.tomar("a", "ajena"):
                for _ in range(LARGO.por_persona - 1):
                    tareas.create_task(_anotar(turnos, "a", "ajena", paso))
                await asyncio.sleep(0)
                with pytest.raises(CupoAgotado):
                    async with turnos.tomar("a", "ajena"):
                        pass
                tareas.create_task(_anotar(turnos, "a", "propia", paso))
                await asyncio.sleep(0)
        assert paso == ["propia", "ajena", "ajena"]
        assert turnos.presentes == 0

    asyncio.run(ensayar())


def test_un_error_o_una_cancelacion_devuelven_el_lugar() -> None:
    async def fallar(turnos: Turnos) -> None:
        async with turnos.tomar("a"):
            raise ValueError

    async def ensayar() -> None:
        turnos = Turnos(LARGO)
        with pytest.raises(ValueError):
            await fallar(turnos)
        assert turnos.presentes == 0
        async with turnos.tomar("a"):
            espera = asyncio.create_task(_anotar(turnos, "a", None, []))
            await asyncio.sleep(0)
            assert turnos.presentes == 2
            espera.cancel()
            await asyncio.wait([espera])
            assert turnos.presentes == 1
        # Cancelada justo cuando ya le habían dado el lugar.
        async with turnos.tomar("a"):
            espera = asyncio.create_task(_anotar(turnos, "a", None, []))
            await asyncio.sleep(0)
        espera.cancel()
        await asyncio.wait([espera])
        assert turnos.presentes == 0

    asyncio.run(ensayar())


def test_no_guarda_a_quien_ya_termino() -> None:
    async def ensayar() -> None:
        turnos = Turnos(LARGO)
        for numero in range(50):
            async with turnos.tomar(f"a-{numero}", f"p-{numero}"):
                pass
        assert not turnos._paso
        assert not turnos._presentes

    asyncio.run(ensayar())
