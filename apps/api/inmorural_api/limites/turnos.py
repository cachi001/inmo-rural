"""Turnos por inmobiliaria, en la memoria del proceso.

Se espera sin ocupar un hilo. Al liberarse un lugar pasa la inmobiliaria con menos pedidos en
curso y, a igualdad, la que hace más que no pasa; dentro de ella, lo mismo entre personas.
"""

import asyncio
from collections import Counter
from collections.abc import AsyncIterator, Callable, Iterator
from contextlib import asynccontextmanager, contextmanager
from dataclasses import dataclass
from itertools import count
from threading import Event, Lock
from uuid import UUID

from sqlalchemy import Connection, Engine

from inmorural_api.limites.tipos import TIPOS, Tipo
from inmorural_comun.base import CupoAgotado, Grupo

Persona = tuple[str, str]


@dataclass(eq=False)
class _Pedido:
    agencia: str
    persona: Persona | None
    avisar: Callable[[], object]
    en_curso: bool = False


class Turnos:
    """Los pedidos de un tipo. Admite llamadas desde más de un bucle: las pruebas usan varios."""

    def __init__(self, tipo: Tipo) -> None:
        self.tipo = tipo
        self._candado = Lock()
        self._orden = count(1)
        self._esperan: list[_Pedido] = []
        self._en_curso: Counter[str] = Counter()
        self._presentes: Counter[str | Persona] = Counter()
        # Cuándo pasó cada una por última vez. Se olvida cuando no le quedan pedidos.
        self._paso: dict[str | Persona, int] = {}

    @property
    def presentes(self) -> int:
        """En curso y en espera."""
        with self._candado:
            return self._en_curso.total() + len(self._esperan)

    @asynccontextmanager
    async def tomar(self, agencia: str, persona: str | None = None) -> AsyncIterator[None]:
        """Un lugar para este pedido. Si no hay, o vence el plazo, `CupoAgotado`."""
        llamado, bucle = asyncio.Event(), asyncio.get_running_loop()
        pedido = _Pedido(
            agencia,
            None if persona is None else (agencia, persona),
            lambda: bucle.call_soon_threadsafe(llamado.set),
        )
        self._entrar(pedido)
        try:
            try:
                async with asyncio.timeout(self.tipo.plazo):
                    await llamado.wait()
            except TimeoutError:
                # Pudo recibir el lugar justo al vencer: en ese caso lo usa.
                if not pedido.en_curso:
                    raise CupoAgotado from None
            yield
        finally:
            self._salir(pedido)

    @contextmanager
    def tomar_en_hilo(self, agencia: str) -> Iterator[None]:
        """Lo mismo para quien ya ocupa un hilo."""
        llamado = Event()
        pedido = _Pedido(agencia, None, llamado.set)
        self._entrar(pedido)
        try:
            if not llamado.wait(self.tipo.plazo) and not pedido.en_curso:
                raise CupoAgotado
            yield
        finally:
            self._salir(pedido)

    def _entrar(self, pedido: _Pedido) -> None:
        tipo = self.tipo
        with self._candado:
            lleno = len(self._esperan) + self._en_curso.total() >= tipo.en_curso + tipo.en_espera
            if (
                lleno
                or self._presentes[pedido.agencia] >= tipo.por_agencia
                or (
                    pedido.persona is not None
                    and self._presentes[pedido.persona] >= tipo.por_persona
                )
            ):
                raise CupoAgotado
            for quien in self._quienes(pedido):
                self._presentes[quien] += 1
            self._esperan.append(pedido)
            self._llamar()

    def _salir(self, pedido: _Pedido) -> None:
        with self._candado:
            if pedido.en_curso:
                self._en_curso[pedido.agencia] -= 1
                if not self._en_curso[pedido.agencia]:
                    del self._en_curso[pedido.agencia]
            else:
                self._esperan.remove(pedido)
            for quien in self._quienes(pedido):
                self._presentes[quien] -= 1
                if not self._presentes[quien]:
                    del self._presentes[quien]
                    self._paso.pop(quien, None)
            self._llamar()

    @staticmethod
    def _quienes(pedido: _Pedido) -> list[str | Persona]:
        return [pedido.agencia] if pedido.persona is None else [pedido.agencia, pedido.persona]

    def _llamar(self) -> None:
        """Con el candado tomado: reparte los lugares libres."""
        while self._en_curso.total() < self.tipo.en_curso:
            candidatos = [
                p
                for p in self._esperan
                if self._en_curso[p.agencia] < self.tipo.en_curso_por_agencia
            ]
            if not candidatos:
                return
            # `min` conserva el orden de llegada entre iguales.
            elegido = min(
                candidatos,
                key=lambda p: (
                    self._en_curso[p.agencia],
                    self._paso.get(p.agencia, 0),
                    0 if p.persona is None else self._paso.get(p.persona, 0),
                ),
            )
            self._esperan.remove(elegido)
            elegido.en_curso = True
            self._en_curso[elegido.agencia] += 1
            vez = next(self._orden)
            for quien in self._quienes(elegido):
                self._paso[quien] = vez
            elegido.avisar()


class GrupoConTurno(Grupo):
    """Conexiones de otro tipo de pedido: cada transacción pide antes su turno en ese tipo.

    Lo usan las cargas de fotos y las cuentas, que guardan con las conexiones de los guardados.
    Así, entre todos, una inmobiliaria tampoco pasa de la mitad.
    """

    def __init__(
        self, motor: Engine, turnos: Turnos, *, conexiones: int, cola: int, solo_lectura: bool
    ) -> None:
        super().__init__(motor, conexiones=conexiones, cola=cola, solo_lectura=solo_lectura)
        self._turnos = turnos

    @contextmanager
    def transaccion(
        self, *, agencia: UUID | None = None, persona: UUID | None = None
    ) -> Iterator[Connection]:
        with (
            self._turnos.tomar_en_hilo("sin agencia" if agencia is None else str(agencia)),
            super().transaccion(agencia=agencia, persona=persona) as conexion,
        ):
            yield conexion


def abrir_turnos() -> dict[str, Turnos]:
    return {tipo.nombre: Turnos(tipo) for tipo in TIPOS}
