"""Comando de operación: `python -m inmorural_worker.recuperacion --help`.

Termina con 0 si pudo, 1 si no pudo y 2 si está mal escrito.
"""

import argparse
import sys
from collections.abc import Sequence
from uuid import UUID

from sqlalchemy.exc import SQLAlchemyError

from inmorural_comun.almacen import Almacen, AlmacenNoDisponible, AlmacenS3
from inmorural_comun.base import CupoAgotado, Grupo, crear_motor
from inmorural_comun.telemetria import iniciar
from inmorural_worker.recuperacion import (
    AgenciaInexistente,
    en_revision,
    fotos_a_medias,
    reintentar,
)


def leer(argumentos: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="python -m inmorural_worker.recuperacion")
    acciones = parser.add_subparsers(dest="accion", required=True)
    for nombre, ayuda in (
        ("tareas", "lista las tareas en revisión"),
        ("reintentar", "devuelve una tarea a la cola"),
        ("fotos", "lista las fotos fallidas y los objetos sin registro"),
    ):
        accion = acciones.add_parser(nombre, help=ayuda)
        accion.add_argument("agencia", type=UUID)
        if nombre == "reintentar":
            accion.add_argument("tarea", type=UUID)
    return parser.parse_args(argumentos)


def atender(opciones: argparse.Namespace, grupo: Grupo, almacen: Almacen) -> int:
    agencia: UUID = opciones.agencia
    if opciones.accion == "tareas":
        tareas = en_revision(grupo, agencia)
        for t in tareas:
            print(
                f"{t.id}  {t.tipo}  recurso {t.recurso}  comando {t.comando}"
                f"  {t.intentos} intentos  desde {t.creada:%Y-%m-%d %H:%M} UTC"
            )
        print(f"Tareas en revisión: {len(tareas)}")
    elif opciones.accion == "reintentar":
        if not reintentar(grupo, agencia, opciones.tarea):
            print("No se hizo nada: esa tarea no está en revisión en esa agencia", file=sys.stderr)
            return 1
        print("La tarea volvió a la cola")
    else:
        fotos = fotos_a_medias(grupo, almacen, agencia)
        for id_ in fotos.fallidas:
            print(f"fallida   {id_}")
        for clave in fotos.huerfanas:
            print(f"huérfana  {clave}")
        print(f"Fallidas: {len(fotos.fallidas)}. Huérfanas: {len(fotos.huerfanas)}")
    return 0


def main(argumentos: Sequence[str] | None = None) -> int:
    opciones = leer(argumentos)
    telemetria = iniciar("inmorural-trabajador")
    motor = crear_motor()
    try:
        grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
        return atender(opciones, grupo, AlmacenS3.desde_entorno())
    except AgenciaInexistente:
        print("No existe esa agencia", file=sys.stderr)
    except AlmacenNoDisponible:
        print("El almacén no responde: la lista no está completa", file=sys.stderr)
    except SQLAlchemyError, CupoAgotado:
        # El usuario del trabajador admite dos conexiones: durante una entrega no queda lugar.
        print("La base no responde o no tiene lugar. Probá en unos minutos", file=sys.stderr)
    finally:
        motor.dispose()
        telemetria.cerrar()
    return 1


if __name__ == "__main__":
    sys.exit(main())
