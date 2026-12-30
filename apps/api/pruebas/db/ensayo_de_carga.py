"""Ensayo de carga del catálogo: 20 visitantes, dos inmobiliarias desiguales y una encargada.

No es una prueba de cada PR: el tiempo depende de la máquina. Crea una base temporal con datos
inventados, levanta la API real contra ella, mide y borra todo. Desde el contenedor de pruebas:

    PYTHONPATH=apps/api/pruebas python apps/api/pruebas/db/ensayo_de_carga.py

Con `--migracion 0016` mide la base anterior, y con `--juntos` arrancan todos en el mismo instante.

Termina con error si alguna inmobiliaria pasa los 800 ms en el percentil 95, si las escrituras
pasan 1,5 s o si falla el 1 % de los pedidos. Un 429 cuenta como falla.

Con `--general` los visitantes piden el catálogo de todas las inmobiliarias (E04_07).
"""

import argparse
import json
import math
import os
import random
import subprocess
import sys
import tempfile
import time
from collections import Counter
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, cast
from uuid import uuid4

import httpx2
from alembic import command
from carteras import analizar, cargar, slug_de
from fastapi.testclient import TestClient
from sesion import Sesion, lista_para_enviar
from sqlalchemy import text

from ensayo import Agencia, abrir
from firma import EMISOR, ORIGEN, Firmante
from inmorural_api.db.migrar import configuracion
from inmorural_api.db.usuarios import MIGRACIONES, aplicar, leer_claves
from inmorural_comun.base import crear_motor

PUERTO = 8099
VISITANTES = 20
PAUSA = 1.0
LECTURA_MS, ESCRITURA_MS, FALLAS = 800, 1500, 0.01
PAGINAS_SEGUIDAS = 5
BUSQUEDAS: tuple[dict[str, str], ...] = (
    {},
    {"zona": "cordoba"},
    {"medida": "ofrecida", "min_m2": "500000.0000", "minimo_exclusivo": "true", "tipo": "campo"},
    {"moneda": "USD", "max_total": "900000.00"},
    {"bbox": "-61.5,-36.5,-61,-36"},
    {"bbox": "-65,-39,-57,-31"},
    {"zona": "no existe"},
)


@dataclass
class Medidas:
    tiempos: list[float] = field(default_factory=list)
    estados: Counter[int] = field(default_factory=Counter)
    filas: int = 0

    def pedir(
        self,
        hacer: Callable[..., Any],
        *partes: object,
        **opciones: object,
    ) -> Any:  # noqa: ANN401
        """Hace un pedido y anota cuánto tardó. Sin respuesta, cuenta como falla y da None."""
        inicio = time.perf_counter()
        try:
            r = hacer(*partes, **opciones)
        except httpx2.HTTPError:
            self.estados[0] += 1
            return None
        finally:
            self.tiempos.append((time.perf_counter() - inicio) * 1000)
        self.estados[r.status_code] += 1
        return r

    def sumar(self, otra: Medidas) -> None:
        self.tiempos += otra.tiempos
        self.estados += otra.estados
        self.filas += otra.filas

    def percentil(self, p: int) -> float:
        """El menor valor que cubre el `p` % de los pedidos, sin interpolar."""
        return sorted(self.tiempos)[math.ceil(len(self.tiempos) * p / 100) - 1]

    @property
    def fallas(self) -> int:
        return sum(n for estado, n in self.estados.items() if estado not in (200, 201))

    def informe(self) -> dict[str, Any]:
        return {
            "pedidos": len(self.tiempos),
            **{f"p{p}_ms": round(self.percentil(p), 1) for p in (50, 95, 99)},
            "filas": self.filas,
            "fallas": self.fallas,
            "429": self.estados[429],
            "estados": dict(self.estados),
        }

    def cumple(self, tope: int) -> bool:
        return self.percentil(95) <= tope and self.fallas < len(self.tiempos) * FALLAS


@contextmanager
def base_temporal(migracion: str) -> Iterator[str]:
    claves, nombre = leer_claves(), f"carga_{uuid4().hex}"
    raiz = crear_motor(usuario="inmorural", limite_de_consulta=0)
    autonomo = raiz.execution_options(isolation_level="AUTOCOMMIT")
    with autonomo.connect() as conexion:
        conexion.exec_driver_sql(f"CREATE DATABASE {nombre} TEMPLATE template0")
    try:
        motor = crear_motor(usuario="inmorural", base=nombre)
        with motor.begin() as conexion:
            aplicar(conexion, claves)
        motor.dispose()
        with abrir(MIGRACIONES, claves[MIGRACIONES], nombre) as motor, motor.connect() as conexion:
            config = configuracion()
            config.attributes["conexion"] = conexion
            command.upgrade(config, migracion)
        yield nombre
    finally:
        with autonomo.connect() as conexion:
            conexion.exec_driver_sql(f"DROP DATABASE {nombre} WITH (FORCE)")
        raiz.dispose()


@contextmanager
def api(base: str, firmante: Firmante) -> Iterator[str]:
    """La API como en producción, en otro proceso."""
    with tempfile.TemporaryDirectory() as carpeta:
        clerk = Path(carpeta)
        (clerk / "clerk_emisor").write_text(EMISOR, encoding="utf-8")
        (clerk / "clerk_clave_publica").write_text(firmante.pem_publico, encoding="utf-8")
        (clerk / "clerk_clave_secreta").write_text("sk_test_ensayo", encoding="utf-8")
        claves = os.environ.get("INMORURAL_CLAVES", "/run/claves")
        entorno = os.environ | {
            "INMORURAL_BASE_NOMBRE": base,
            "INMORURAL_BASE_USUARIO": "inmorural_api",
            "INMORURAL_SECRETOS": f"{claves}/api",
            "INMORURAL_CLERK": carpeta,
            "INMORURAL_CLERK_GESTION": carpeta,
            "INMORURAL_CLERK_ORIGENES": ORIGEN,
        }
        orden = ["uvicorn", "inmorural_api.principal:app", "--port", str(PUERTO)]
        with (clerk / "registro").open("wb") as registro:
            proceso = subprocess.Popen(  # noqa: S603
                [*orden, "--no-access-log"],
                env=entorno,
                stdout=registro,
                stderr=subprocess.STDOUT,
            )
            direccion = f"http://127.0.0.1:{PUERTO}"
            try:
                for _ in range(100):
                    try:
                        if httpx2.get(f"{direccion}/salud/listo").status_code == 200:
                            break
                    except httpx2.HTTPError:
                        pass
                    time.sleep(0.1)
                else:
                    raise RuntimeError((clerk / "registro").read_text(encoding="utf-8"))
                yield direccion
            finally:
                proceso.terminate()
                proceso.wait(timeout=15)


def visitar(direccion: str, ruta: str, numero: int, hasta: float, juntos: bool) -> Medidas:
    """Como la web: por cada página, un pedido de una sola propiedad y después el de la página."""
    medidas, azar = Medidas(), random.Random(numero)  # noqa: S311
    with httpx2.Client(base_url=direccion, timeout=10) as cliente:
        if not juntos:
            time.sleep(azar.random() * PAUSA)
        vuelta = numero
        while time.monotonic() < hasta:
            busqueda = BUSQUEDAS[vuelta % len(BUSQUEDAS)]
            vuelta += 1
            cursor: dict[str, str] = {}
            for _ in range(PAGINAS_SEGUIDAS):
                medidas.pedir(cliente.get, ruta, params={"limite": 1})
                r = medidas.pedir(cliente.get, ruta, params=busqueda | cursor)
                time.sleep(PAUSA)
                if r is None or r.status_code != 200:
                    break
                pagina = r.json()
                medidas.filas += len(pagina["items"])
                if "siguiente" not in pagina or time.monotonic() >= hasta:
                    break
                cursor = {"cursor": pagina["siguiente"]}
    return medidas


def escribir(direccion: str, firmante: Firmante, agencia: Agencia, hasta: float) -> Medidas:
    """Una encargada que publica, oculta, muestra y retira mientras hay visitas."""
    medidas, numero = Medidas(), 0
    with httpx2.Client(base_url=direccion, timeout=10) as cliente:
        # `Sesion` solo usa `request`, que los dos clientes tienen.
        sesion = Sesion(cast(TestClient, cliente), firmante, agencia.id, agencia.persona)
        while time.monotonic() < hasta:
            numero += 1
            oferta, revision, version = lista_para_enviar(sesion, sesion, f"carga-{numero}")
            for accion in ("enviar", "aprobar"):
                medidas.pedir(sesion.decidir, oferta, revision, accion, version)
                version += 1
            ruta = f"/ofertas/{oferta}/visibilidad"
            for accion in ("ocultar", "mostrar", "retirar"):
                cuerpo = {"accion": accion, "motivo": "Motivo inventado"}
                medidas.pedir(sesion.pedir, "POST", ruta, cuerpo, version=version)
                version += 1
            time.sleep(PAUSA)
    return medidas


def main() -> int:
    opciones = argparse.ArgumentParser()
    opciones.add_argument("--migracion", default="head")
    opciones.add_argument("--segundos", type=int, default=60)
    opciones.add_argument("--juntos", action="store_true", help="todos empiezan a la vez")
    opciones.add_argument("--general", action="store_true", help="el catálogo de todas")
    o = opciones.parse_args()
    firmante = Firmante()
    with base_temporal(o.migracion) as base:
        administrador = crear_motor(usuario="inmorural", base=base, limite_de_consulta=0)
        with administrador.begin() as conexion:
            grande, chica = cargar(conexion, 20_000), cargar(conexion, 100)
        analizar(administrador)
        with administrador.connect() as conexion:
            version = conexion.scalar(text("SELECT version_num FROM alembic_version"))
            motor = conexion.scalar(text("SHOW server_version"))
        administrador.dispose()
        with api(base, firmante) as direccion, ThreadPoolExecutor(VISITANTES + 1) as hilos:
            hasta = time.monotonic() + o.segundos

            def ruta(agencia: Agencia) -> str:
                de = "" if o.general else f"/{slug_de(agencia)}"
                return f"/api/v1/publico{de}/ofertas"

            visitas = [
                (nombre, hilos.submit(visitar, direccion, ruta(a), n, hasta, o.juntos))
                for n in range(VISITANTES)
                for nombre, a in ((("grande", grande), ("chica", chica))[n % 2],)
            ]
            escrituras = hilos.submit(escribir, direccion, firmante, grande, hasta)
            por_agencia = {"grande": Medidas(), "chica": Medidas()}
            for nombre, visita in visitas:
                por_agencia[nombre].sumar(visita.result())
            encargada = escrituras.result()
    cumple = encargada.cumple(ESCRITURA_MS) and all(
        m.cumple(LECTURA_MS) for m in por_agencia.values()
    )
    informe = {
        "migracion": version,
        "postgresql": motor,
        "python": sys.version.split()[0],
        "procesadores": os.cpu_count(),
        "segundos": o.segundos,
        "juntos": o.juntos,
        "general": o.general,
        **{f"lecturas_{nombre}": m.informe() for nombre, m in por_agencia.items()},
        "escrituras": encargada.informe(),
        "cumple": cumple,
    }
    print(json.dumps(informe, ensure_ascii=False, indent=2))
    return 0 if cumple else 1


if __name__ == "__main__":
    sys.exit(main())
