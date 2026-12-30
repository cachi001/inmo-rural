"""Punto de entrada: `python -m inmorural_worker`."""

import os
import signal
import sys
from threading import Event, Thread

from sqlalchemy import Engine
from sqlalchemy.exc import SQLAlchemyError

from inmorural_comun.almacen import AlmacenS3
from inmorural_comun.base import CupoAgotado, Grupo, base_responde, crear_motor
from inmorural_comun.telemetria import datos_del_error, iniciar, registro
from inmorural_worker.cola import Tareas, Vuelta, atender_la_siguiente
from inmorural_worker.cola.acceso import Revalidacion, desde_entorno
from inmorural_worker.estado import anotar
from inmorural_worker.fotos import PrepararCopia
from inmorural_worker.latido import Latido

SEGUNDOS_ENTRE_CONTROLES = 5.0
# Docker corta a los 10 s. Una tarea que no termine antes se retoma al vencer su plazo.
SEGUNDOS_PARA_TERMINAR = 5.0
# Cada tipo se suma cuando existe. El almacén lee sus claves recién en el primer uso.
TAREAS: Tareas = {"preparar_copia": PrepararCopia(AlmacenS3.desde_entorno())}


def procesar(
    motor: Engine,
    tareas: Tareas,
    detener: Event,
    espera: float,
    fallas: list[Exception],
    modo: Revalidacion,
    latido: Latido,
) -> None:
    """Atiende tareas hasta que se pida detener. Corre aparte del control de estado."""
    grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
    vuelta = Vuelta()
    try:
        while not detener.is_set():
            try:
                atender_la_siguiente(grupo, tareas, modo, vuelta)
                latido.vuelta()
                seguir = vuelta.encontro  # Puede haber otra lista, aunque esta no se haya tomado.
            except SQLAlchemyError, CupoAgotado:
                seguir = False  # El control de estado informa la caída.
            if not seguir:
                detener.wait(espera)
    except Exception as error:
        # La informa el hilo principal: un hilo que falla solo mostraría el texto del error.
        fallas.append(error)
        detener.set()


def ejecutar(
    motor: Engine,
    detener: Event,
    espera: float = SEGUNDOS_ENTRE_CONTROLES,
    tareas: Tareas = TAREAS,
    plazo: float = SEGUNDOS_PARA_TERMINAR,
    modo: Revalidacion = Revalidacion.SOMBRA,
) -> None:
    fallas: list[Exception] = []
    latido = Latido()
    hilo = None
    if tareas:
        argumentos = (motor, tareas, detener, espera, fallas, modo, latido)
        hilo = Thread(target=procesar, args=argumentos, daemon=True)
        hilo.start()
    anterior: bool | None = None
    while not detener.is_set():
        listo = base_responde(motor)
        if listo != anterior:
            registro.info("Base disponible" if listo else "Base no disponible")
            anterior = listo
        anotar(listo)
        latido.avisar()
        detener.wait(espera)
    if hilo:
        hilo.join(plazo)
    if fallas:
        raise fallas[0]


def main() -> int:
    telemetria = iniciar("inmorural-trabajador")
    try:
        modo = desde_entorno()
    except ValueError:
        registro.error("INMORURAL_REVALIDAR_ACCESO tiene que ser sombra o activa")
        telemetria.cerrar()
        return 1
    detener = Event()
    senales = [signal.SIGTERM, signal.SIGINT]
    if sys.platform == "win32":
        senales.append(signal.SIGBREAK)  # La única que otro proceso puede enviar en Windows.
    for senal in senales:
        signal.signal(senal, lambda *_: detener.set())
    motor = crear_motor()
    try:
        # La candidata de una entrega comprueba que arranca, sin tomar tareas reales.
        sin_tareas = os.environ.get("INMORURAL_TRABAJADOR_SIN_TAREAS") == "1"
        ejecutar(motor, detener, tareas={} if sin_tareas else TAREAS, modo=modo)
    except Exception as error:
        # Sin el detalle: puede llevar datos de la tarea. Docker lo vuelve a levantar.
        registro.error("El trabajador se detuvo por una falla", **datos_del_error(error))
        return 1
    finally:
        motor.dispose()
        registro.info("Trabajador detenido")
        telemetria.cerrar()
    return 0


if __name__ == "__main__":
    sys.exit(main())
