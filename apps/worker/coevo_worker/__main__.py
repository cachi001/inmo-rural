"""Punto de entrada: `python -m coevo_worker`."""

import logging
import signal
from threading import Event

from sqlalchemy import Engine

from coevo_comun.base import base_responde, crear_motor
from coevo_worker.estado import anotar

SEGUNDOS_ENTRE_CONTROLES = 5.0
registro = logging.getLogger("coevo.worker")


def ejecutar(motor: Engine, detener: Event, espera: float = SEGUNDOS_ENTRE_CONTROLES) -> None:
    anterior: bool | None = None
    while not detener.is_set():
        listo = base_responde(motor)
        if listo != anterior:
            registro.info("Base disponible" if listo else "Base no disponible")
            anterior = listo
        anotar(listo)
        detener.wait(espera)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    detener = Event()
    for senal in (signal.SIGTERM, signal.SIGINT):
        signal.signal(senal, lambda *_: detener.set())
    motor = crear_motor()
    ejecutar(motor, detener)
    motor.dispose()
    registro.info("Trabajador detenido")


if __name__ == "__main__":
    main()
