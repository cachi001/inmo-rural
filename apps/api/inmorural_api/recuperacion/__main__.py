"""Comando de operación: `python -m inmorural_api.recuperacion --help`.

Lo usan los guiones de `infra/recuperacion/`. Las listas entran por la entrada estándar y salen por
la salida: tienen nombres de personas y no pasan a los registros. Termina con 0 si pudo, 1 si falta
algo y 2 si está mal escrito.
"""

import argparse
import sys
from collections.abc import Sequence
from uuid import UUID

from alembic.runtime.migration import MigrationContext
from alembic.script import ScriptDirectory
from sqlalchemy import Engine, text

from inmorural_api import recuperacion as r
from inmorural_api.conciliacion import MARCA, carpeta, en_conciliacion
from inmorural_api.db.migrar import configuracion
from inmorural_comun.almacen import Almacen, AlmacenNoDisponible, AlmacenS3
from inmorural_comun.base import crear_motor

Anotados = dict[tuple[str, str, str], r.Renglon]


def _avisar(faltan: Sequence[str], que: str) -> int:
    for f in faltan:
        print(f"  - {f}", file=sys.stderr)
    if faltan:
        print(f"{que}: {len(faltan)} por resolver", file=sys.stderr)
    return 1 if faltan else 0


def _marcado(anotados: Anotados, renglon: r.Renglon) -> bool:
    """Una baja firmada: la ejecuta este mismo paso, no falta cargarla."""
    a = anotados.get(renglon.clave)
    return a is not None and a.decision == r.BAJA and bool(a.quien and a.cuando)


def panel(motor: Engine, anotados: Anotados) -> int:
    """Suspende lo marcado y deja listo el panel, con lo público todavía cerrado.

    No cambia nada hasta que estén decididas todas las inmobiliarias y todas las personas.
    """
    if not en_conciliacion():
        print("Este entorno no está en conciliación", file=sys.stderr)
        return 1
    actuales = r.inmobiliarias(motor)
    marcadas = [UUID(i.id) for i in actuales if _marcado(anotados, i)]
    siguen = [i for i in actuales if UUID(i.id) not in marcadas]
    faltan = r.diferencias(anotados, siguen)
    for i in siguen:
        accesos = [x for x in r.lista(motor, i.inmobiliaria, UUID(i.id)) if x.clase == r.ACCESO]
        quedan = [x for x in accesos if not _marcado(anotados, x)]
        faltan += r.diferencias(anotados, quedan)
        if not any(x.detalle == "encargado" for x in quedan):
            faltan.append(
                f"{i.inmobiliaria}: se quedaría sin encargado. Marcá la inmobiliaria como baja;"
                " después la reactiva la administración"
            )
    if _avisar(faltan, "No se puede abrir el panel"):
        return 1
    suspendidas = r.suspender_inmobiliarias(motor, marcadas)
    accesos_suspendidos = sum(
        r.suspender_accesos(motor, i.inmobiliaria, UUID(i.id), anotados) for i in siguen
    )
    print(f"Suspendidas: {suspendidas} inmobiliarias y {accesos_suspendidos} accesos")
    return 0


def _version(motor: Engine) -> list[str]:
    with motor.connect() as conexion:
        actual = MigrationContext.configure(conexion).get_current_revision()
    esperada = ScriptDirectory.from_config(configuracion()).get_current_head()
    if actual == esperada:
        return []
    return [f"la base está en la migración {actual} y esta versión espera la {esperada}"]


def comprobar(motor: Engine, almacen: Almacen, anotados: Anotados) -> int:
    faltan = _version(motor)
    for i in r.inmobiliarias(motor):
        agencia = UUID(i.id)
        faltan += r.diferencias(anotados, [i, *r.lista(motor, i.inmobiliaria, agencia)])
        faltan += r.sin_cargar(motor, i.inmobiliaria, agencia, anotados)
        faltan += r.fotos_ausentes(motor, almacen, i.inmobiliaria, agencia)
    return _avisar(faltan, "No se puede reabrir")


def leer(argumentos: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="python -m inmorural_api.recuperacion")
    acciones = parser.add_subparsers(dest="accion", required=True)
    for nombre, ayuda in (
        ("cerrar", "cierra lo público hasta conciliar"),
        ("inmobiliarias", "escribe la lista de inmobiliarias activas"),
        ("lista", "escribe la lista de una inmobiliaria"),
        ("panel", "lee las listas y suspende los accesos marcados"),
        ("comprobar", "lee las listas y dice qué falta para reabrir"),
        ("reabrir", "comprueba y, si no falta nada, abre lo público"),
        ("ultimo", "el momento del último cambio recuperado"),
    ):
        accion = acciones.add_parser(nombre, help=ayuda)
        if nombre == "lista":
            accion.add_argument("inmobiliaria", help="su nombre en la dirección web")
    return parser.parse_args(argumentos)


def atender(opciones: argparse.Namespace, motor: Engine, almacen: Almacen) -> int:
    accion: str = opciones.accion
    if accion == "cerrar":
        (carpeta() / MARCA).touch()
        print("Lo público queda cerrado hasta conciliar")
    elif accion == "inmobiliarias":
        sys.stdout.write(r.escribir(r.inmobiliarias(motor)))
    elif accion == "lista":
        for i in r.inmobiliarias(motor):
            if i.inmobiliaria == opciones.inmobiliaria:
                sys.stdout.write(r.escribir(r.lista(motor, i.inmobiliaria, UUID(i.id))))
                return 0
        print("No hay una inmobiliaria activa con ese nombre", file=sys.stderr)
        return 1
    elif accion == "ultimo":
        with motor.connect() as conexion:
            ultimo = conexion.scalar(
                text("SELECT coalesce(extract(epoch FROM max(creado_en))::bigint, 0) FROM comando")
            )
        print(ultimo)
    else:
        anotados = r.leer(sys.stdin.read())
        if accion == "panel":
            return panel(motor, anotados)
        if comprobar(motor, almacen, anotados):
            return 1
        if accion == "reabrir":
            (carpeta() / MARCA).unlink(missing_ok=True)
            print("Lo público volvió a abrir")
        else:
            print("Todo confirmado: se puede reabrir")
    return 0


def main(argumentos: Sequence[str] | None = None) -> int:
    opciones = leer(argumentos)
    # Los nombres llevan acentos y la consola puede no ser UTF-8.
    for flujo in (sys.stdin, sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    motor = crear_motor()
    try:
        return atender(opciones, motor, AlmacenS3.desde_entorno())
    except r.ListaInvalida as error:
        print(error, file=sys.stderr)
    except AlmacenNoDisponible:
        print("El almacén no responde: no se pudieron comprobar las fotos", file=sys.stderr)
    finally:
        motor.dispose()
    return 1


if __name__ == "__main__":
    sys.exit(main())
