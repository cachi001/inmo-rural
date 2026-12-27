"""Punto de entrada: `python -m coevo_worker`."""

import signal
from threading import Event

from sqlalchemy import Engine

from coevo_comun.base import base_responde, crear_motor
from coevo_comun.telemetria import iniciar, registro
from coevo_worker.estado import anotar

SEGUNDOS_ENTRE_CONTROLES = 5.0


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
    telemetria = iniciar("coevo-trabajador")
    detener = Event()
    for senal in (signal.SIGTERM, signal.SIGINT):
        signal.signal(senal, lambda *_: detener.set())
    motor = crear_motor()
    ejecutar(motor, detener)
    motor.dispose()
    registro.info("Trabajador detenido")
    telemetria.cerrar()


if __name__ == "__main__":
    main()
