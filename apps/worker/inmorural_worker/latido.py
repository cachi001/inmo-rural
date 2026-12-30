"""Señal de que la cola avanza. El proceso puede seguir vivo con la cola trabada."""

import time
from collections.abc import Callable

from inmorural_comun.telemetria import registro
from inmorural_worker.cola import SEGUNDOS_POR_INTENTO

SEGUNDOS_ENTRE_LATIDOS = 60.0
# Una tarea puede usar todo su plazo sin que la cola esté trabada.
VIGENCIA_DE_UNA_VUELTA = SEGUNDOS_POR_INTENTO + 60.0


class Latido:
    """La cola anota cada vuelta, desde su hilo; el control de estado la informa, desde el suyo."""

    def __init__(self, reloj: Callable[[], float] = time.monotonic) -> None:
        self._reloj = reloj
        self._vuelta: float | None = None
        self._aviso: float | None = None

    def vuelta(self) -> None:
        self._vuelta = self._reloj()

    def avisar(self) -> None:
        ahora = self._reloj()
        if self._vuelta is None or ahora - self._vuelta >= VIGENCIA_DE_UNA_VUELTA:
            return
        if self._aviso is None or ahora - self._aviso >= SEGUNDOS_ENTRE_LATIDOS:
            self._aviso = ahora
            registro.info("La cola avanza")
