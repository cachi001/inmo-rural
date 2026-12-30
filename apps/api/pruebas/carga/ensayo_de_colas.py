"""Ensayo de carga y recuperación de colas (C-22c): una inmobiliaria satura y la otra trabaja.

No es una prueba de cada PR: el tiempo depende de la máquina y dura unos 10 minutos. Usa la API,
el trabajador, la base y el almacén reales, con una base temporal y datos inventados, y borra todo
al terminar. Necesita detenido el trabajador de Compose: su usuario admite dos conexiones, y el
ensayo usa las dos. Desde el contenedor de pruebas:

    cd apps/api/pruebas && PYTHONPATH=.:db:carga python carga/ensayo_de_colas.py

Etapas: uso normal, A satura con 200 fotos ya en la cola, el trabajador se congela más de lo que
dura el plazo de una tarea, se pierden las respuestas del almacén, y la cola se vacía.

Además exige que las etapas hayan ocurrido: que otro retome la tarea del congelado, que al despertar
ese no la confirme y que se pierda al menos una respuesta.

Los límites son los de la ficha D02 (`infra/alertas/ficha-carga-D02.csv`). Termina con 1 si alguno
no se cumple y con 2 si falta aprobar alguno. `--limite nombre=valor` cambia uno para probar el
ensayo, y `--limite nombre=` lo deja sin definir. Con `--orden-anterior` la cola atiende por
antigüedad, como antes de C-22c, y termina después de la saturación.
"""

import argparse
import json
import os
import random
import signal
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable, Iterator
from concurrent.futures import Future, ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from functools import partial
from io import BytesIO
from itertools import count
from pathlib import Path
from threading import Event, Thread
from typing import Any, cast
from uuid import UUID, uuid4

import httpx2
from carteras import analizar, cargar, slug_de
from ensayo_de_carga import BUSQUEDAS, Medidas, api, base_temporal
from fastapi.testclient import TestClient
from intermediario import Intermediario, guardar_una
from PIL import Image
from sesion import COMPLETO, Sesion, sumar
from sqlalchemy import Engine, text

from ensayo import Agencia
from firma import Firmante
from inmorural_comun.almacen import AlmacenS3
from inmorural_comun.base import crear_motor

# Aprobados por m7 el 2026-12-30. Son de este ensayo, no objetivos de producción.
LIMITES: dict[str, float | None] = {
    "lecturas_p95_ms": 800,
    "guardados_p95_ms": 1500,
    "errores_de_b_pct": 1,
    "errores_5xx_de_a_pct": 1,
    "bajas_de_a_p95_ms": 1500,
    "bajas_de_a_max_ms": 3000,
    "bajas_de_a_rechazadas": 0,
    "foto_de_b_lista_max_s": 20,
    "cola_vacia_s": 600,
    "intentos_max": 5,
    "memoria_api_mb": 1024,
    "memoria_trabajador_mb": 1024,
    "procesos_terminados": 0,
    "sin_conexion_de_b": 0,
    "fotos_sin_una_copia": 0,
    # No son de la ficha D02: sin esto, el ensayo aprobaría una etapa que no llegó a ocurrir.
    "congelado_sin_retomar": 0,
    "congelado_sin_rechazo": 0,
    "sin_respuesta_perdida": 0,
}
# Estos piden quedar por debajo; los demás admiten el valor justo.
ESTRICTOS = {"errores_de_b_pct", "errores_5xx_de_a_pct"}

PREVIAS, DE_A, DE_B = 200, 100, 30
SEGUNDOS_CONGELADO, SEGUNDOS_HASTA_EL_RELEVO = 150, 60
LADO = (4000, 3000)


def dibujar(numero: int) -> bytes:
    """Una foto inventada de 12 MP y cerca de 1 MB, distinta para cada número."""
    azar = random.Random(numero)  # noqa: S311
    chica = Image.frombytes("RGB", (120, 90), azar.randbytes(120 * 90 * 3))
    salida = BytesIO()
    chica.resize(LADO, Image.Resampling.BICUBIC).save(salida, "JPEG", quality=75)
    return salida.getvalue()


@dataclass
class Lado:
    """Una inmobiliaria: quiénes la usan y qué les pasó en cada etapa."""

    agencia: Agencia
    personas: list[UUID]
    lecturas: Medidas = field(default_factory=Medidas)
    guardados: Medidas = field(default_factory=Medidas)
    cargas: Medidas = field(default_factory=Medidas)
    bajas: Medidas = field(default_factory=Medidas)

    def todas(self) -> list[Medidas]:
        return [self.lecturas, self.guardados, self.cargas, self.bajas]

    def cuenta(self, *estados: int) -> int:
        return sum(m.estados[e] for m in self.todas() for e in estados)

    def porcentaje(self, cuantos: int) -> float:
        return 100 * cuantos / max(1, sum(len(m.tiempos) for m in self.todas()))


class Ensayo:
    def __init__(
        self, direccion: str, firmante: Firmante, administrador: Engine, cortar: Event
    ) -> None:
        self.direccion, self.firmante, self.administrador = direccion, firmante, administrador
        self.cortar = cortar
        self.fotos: Iterator[bytes] = iter(())
        self.listas: dict[UUID, float] = {}

    @contextmanager
    def sesion(self, lado: Lado, persona: int) -> Iterator[Sesion]:
        with httpx2.Client(base_url=self.direccion, timeout=30) as cliente:
            # `Sesion` solo usa `request`, que los dos clientes tienen.
            de = cast(TestClient, cliente)
            yield Sesion(de, self.firmante, lado.agencia.id, lado.personas[persona])

    def navegar(self, lado: Lado, numero: int, hasta: float) -> Medidas:
        """Un visitante de la web: por cada página, dos pedidos y un segundo de pausa."""
        medidas, ruta = Medidas(), f"/api/v1/publico/{slug_de(lado.agencia)}/ofertas"
        self.cortar.wait(numero % 10 / 10)
        with httpx2.Client(base_url=self.direccion, timeout=30) as cliente:
            for vuelta in count(numero):
                if time.monotonic() >= hasta or self.cortar.is_set():
                    return medidas
                busqueda = BUSQUEDAS[vuelta % len(BUSQUEDAS)]
                medidas.pedir(cliente.get, ruta, params={"limite": 1})
                medidas.pedir(cliente.get, ruta, params=busqueda)
                self.cortar.wait(1)
        return medidas

    def guardar(self, lado: Lado, persona: int, hasta: float) -> Medidas:
        """Alguien que carga una propiedad y guarda el borrador cada segundo."""
        medidas = Medidas()
        with self.sesion(lado, persona) as sesion:
            oferta = sesion.oferta(f"colas-{uuid4().hex[:8]}")["id"]
            version = 1
            while time.monotonic() < hasta and not self.cortar.is_set():
                edicion = COMPLETO | {"titulo": f"Campo inventado {version}"}
                r = medidas.pedir(
                    sesion.pedir, "PUT", f"/ofertas/{oferta}/borrador", edicion, version=version
                )
                if r is not None and r.status_code == 200:
                    version = r.json()["version_oferta"]
                self.cortar.wait(1)
        return medidas

    def retirar(self, lado: Lado, persona: int, hasta: float) -> Medidas:
        """Una baja cada 5 segundos, de propiedades publicadas."""
        medidas = Medidas()
        with self.administrador.connect() as conexion:
            publicadas = conexion.execute(
                text(
                    "SELECT id, version FROM oferta WHERE agencia_id = :a"
                    " AND visibilidad = 'publicada' ORDER BY id LIMIT 100"
                ),
                {"a": lado.agencia.id},
            ).all()
        with self.sesion(lado, persona) as sesion:
            for oferta, version in publicadas:
                if time.monotonic() >= hasta or self.cortar.is_set():
                    break
                cuerpo = {"accion": "retirar", "motivo": "Motivo inventado"}
                ruta = f"/ofertas/{oferta}/visibilidad"
                medidas.pedir(sesion.pedir, "POST", ruta, cuerpo, version=version)
                self.cortar.wait(5)
        return medidas

    def subir(self, lado: Lado, persona: int, cuantas: int, cada: float = 0) -> Medidas:
        """Sube fotos. Si la rechazan, repite la misma con la misma clave hasta que entre."""
        medidas = Medidas()
        with self.sesion(lado, persona) as sesion:
            for _ in range(cuantas):
                empezo, foto, clave = time.monotonic(), next(self.fotos), str(uuid4())
                for _ in range(120):
                    if self.cortar.is_set():
                        return medidas
                    cabeceras = self.firmante.cabeceras(str(sesion.persona)) | {
                        "Content-Type": "image/jpeg",
                        "Idempotency-Key": clave,
                        "X-Revision-Id": str(lado.agencia.revision),
                    }
                    ruta = f"/api/v1/agencias/{sesion.agencia}/archivos"
                    r = medidas.pedir(sesion.cliente.post, ruta, headers=cabeceras, content=foto)
                    if r is not None and r.status_code == 201:
                        break
                    self.cortar.wait(1)
                else:
                    raise RuntimeError("Una foto no entró en 120 intentos")
                self.cortar.wait(max(0.0, cada - (time.monotonic() - empezo)))
        return medidas

    def etapa(
        self,
        a: Lado,
        b: Lado,
        segundos: float,
        fotos_de_a: int = 0,
        fotos_de_b: int = 0,
        mientras: Callable[[], None] = lambda: None,
    ) -> tuple[Lado, Lado]:
        """Veinte personas a la vez, diez en cada una. Devuelve lo medido, separado por lado."""
        a, b = Lado(a.agencia, a.personas), Lado(b.agencia, b.personas)
        hasta = time.monotonic() + segundos
        tareas: list[tuple[Medidas, Future[Medidas]]] = []
        with ThreadPoolExecutor(20) as hilos:
            try:
                for n in range(3):
                    tareas.append((a.lecturas, hilos.submit(self.navegar, a, n, hasta)))
                for n in range(8):
                    tareas.append((b.lecturas, hilos.submit(self.navegar, b, n, hasta)))
                tareas.append((a.bajas, hilos.submit(self.retirar, a, 0, hasta)))
                tareas.append((b.guardados, hilos.submit(self.guardar, b, 0, hasta)))
                for n in range(6 if fotos_de_a else 0):
                    cuantas = fotos_de_a // 6 + (n < fotos_de_a % 6)
                    tareas.append((a.cargas, hilos.submit(self.subir, a, 1 + n % 3, cuantas)))
                if fotos_de_b:
                    cada = segundos / fotos_de_b
                    tareas.append((b.cargas, hilos.submit(self.subir, b, 1, fotos_de_b, cada)))
                mientras()
                for suma, tarea in tareas:
                    suma.sumar(tarea.result())
            except BaseException:
                self.cortar.set()
                raise
        return a, b

    def mirar(self) -> None:
        """Cada medio segundo anota qué fotos terminaron, con la hora de la base."""
        consulta = text(
            "SELECT t.recurso_id, CAST(extract(epoch FROM clock_timestamp() - t.creado_en)"
            " AS float8) FROM trabajo t WHERE t.estado = 'completo'"
        )
        with self.administrador.connect().execution_options(
            isolation_level="AUTOCOMMIT"
        ) as conexion:
            while not self.cortar.wait(0.5):
                for foto, espera in conexion.execute(consulta):
                    self.listas.setdefault(foto, espera)

    def esperas(self, agencia: UUID, desde: float) -> list[float]:
        """Cuánto tardó cada foto cargada desde ese momento. Sin terminar, cuenta como infinita."""
        with self.administrador.connect() as conexion:
            fotos = conexion.scalars(
                text(
                    "SELECT recurso_id FROM trabajo WHERE agencia_id = :a"
                    " AND creado_en >= to_timestamp(:d)"
                ),
                {"a": agencia, "d": desde},
            ).all()
        return sorted(self.listas.get(foto, float("inf")) for foto in fotos)

    def hora(self) -> float:
        with self.administrador.connect() as conexion:
            return float(
                conexion.scalar(
                    text("SELECT CAST(extract(epoch FROM clock_timestamp()) AS float8)")
                )
                or 0
            )

    def pendientes(self, agencia: UUID | None = None) -> int:
        with self.administrador.connect() as conexion:
            return int(
                conexion.scalar(
                    text(
                        "SELECT count(*) FROM trabajo WHERE estado IN ('pendiente', 'procesando')"
                        " AND (CAST(:a AS uuid) IS NULL OR agencia_id = :a)"
                    ),
                    {"a": agencia},
                )
                or 0
            )

    def vaciar(self, tope: float) -> float:
        inicio = time.monotonic()
        while self.pendientes() and time.monotonic() - inicio < tope:
            time.sleep(1)
        return time.monotonic() - inicio if not self.pendientes() else float("inf")


@contextmanager
def trabajador(
    base: str, almacen: str, carpeta: Path, nombre: str = ""
) -> Iterator[subprocess.Popen[bytes]]:
    """El trabajador como en producción, en otro proceso. Escribe en `carpeta/nombre.log`."""
    claves, nombre = os.environ.get("INMORURAL_CLAVES", "/run/claves"), nombre or uuid4().hex
    entorno = os.environ | {
        "INMORURAL_BASE_NOMBRE": base,
        "INMORURAL_BASE_USUARIO": "inmorural_trabajador",
        "INMORURAL_SECRETOS": f"{claves}/trabajador",
        "INMORURAL_ALMACEN_URL": almacen,
        "INMORURAL_WORKER_ESTADO": str(carpeta / nombre),
    }
    with (carpeta / f"{nombre}.log").open("wb") as registro:
        proceso = subprocess.Popen(
            [sys.executable, "-m", "inmorural_worker"],
            env=entorno,
            stdout=registro,
            stderr=subprocess.STDOUT,
        )
        try:
            yield proceso
        finally:
            proceso.send_signal(signal.SIGCONT)  # Congelado no puede terminar.
            proceso.terminate()
            try:
                proceso.wait(timeout=15)
            except subprocess.TimeoutExpired:
                proceso.kill()


def memoria_mb(pid: int) -> float:
    """El máximo que ocupó el proceso desde que arrancó."""
    for linea in Path(f"/proc/{pid}/status").read_text(encoding="utf-8").splitlines():
        if linea.startswith("VmHWM:"):
            return int(linea.split()[1]) / 1024
    return float("inf")


def esperas_del_equipo() -> dict[str, int]:
    """Microsegundos en que algo esperó procesador, memoria o disco, desde que arrancó Linux."""
    total: dict[str, int] = {}
    for recurso in ("cpu", "memory", "io"):
        try:
            linea = Path(f"/proc/pressure/{recurso}").read_text(encoding="utf-8").splitlines()[0]
        except OSError:
            continue  # No todos los Linux lo informan.
        total[recurso] = int(linea.rpartition("total=")[2])
    return total


def pid_de_la_api() -> int:
    for carpeta in Path("/proc").glob("[0-9]*"):
        try:
            orden = (carpeta / "cmdline").read_bytes()
        except OSError:
            continue
        if b"inmorural_api.principal:app" in orden:
            return int(carpeta.name)
    raise RuntimeError("No se encontró el proceso de la API")


def copias(administrador: Engine, almacen: AlmacenS3, lados: tuple[Lado, ...]) -> dict[str, int]:
    """Compara lo registrado con lo que hay en el almacén."""
    with administrador.connect() as conexion:
        fotos = conexion.execute(text("SELECT clave, copia, estado FROM archivo")).all()
        intentos = conexion.scalar(text("SELECT coalesce(max(intentos), 0) FROM trabajo"))
        repetidas = conexion.scalar(text("SELECT count(*) FROM trabajo WHERE intentos > 1"))
        revision = conexion.scalar(text("SELECT count(*) FROM trabajo WHERE estado = 'revision'"))
    guardadas = {c for lado in lados for c in almacen.claves(f"{lado.agencia.id}/")}
    registradas = {c for foto in fotos for c in (foto.clave, foto.copia) if c}
    sobran = guardadas - registradas
    bien = sum(1 for f in fotos if f.estado == "listo" and {f.clave, f.copia} <= guardadas)
    return {
        "fotos": len(fotos),
        "con_una_copia": bien,
        "originales_sin_registro": sum(c.endswith("/original") for c in sobran),
        "copias_sin_registro": sum(c.endswith("/copia") for c in sobran),
        "intentos_max": int(intentos or 0),
        "tareas_repetidas": int(repetidas or 0),
        "tareas_en_revision": int(revision or 0),
    }


def borrar(almacen: AlmacenS3, lados: tuple[Lado, ...]) -> None:
    claves = [c for lado in lados for c in almacen.claves(f"{lado.agencia.id}/")]
    with ThreadPoolExecutor(8) as hilos:
        list(hilos.map(almacen.borrar, claves))


# La forma nueva de la función, pero con el orden de antes.
ORDEN_ANTERIOR = """
CREATE OR REPLACE FUNCTION proximo_trabajo(ultima uuid) RETURNS TABLE (agencia uuid, trabajo uuid)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
  SELECT * FROM public.proximo_trabajo()
$$
"""


def comparar(medidas: dict[str, float], limites: dict[str, float | None]) -> dict[str, Any]:
    """Cada medida con su límite. La que no tiene uno aprobado queda pendiente."""
    informe: dict[str, Any] = {}
    for nombre, medida in medidas.items():
        limite = limites[nombre]
        if limite is None:
            resultado = "pendiente"
        elif medida < limite or (medida == limite and nombre not in ESTRICTOS):
            resultado = "cumple"
        else:
            resultado = "no cumple"
        informe[nombre] = {
            "medida": round(medida, 2) if medida != float("inf") else "sin terminar",
            "limite": limite,
            "resultado": resultado,
        }
    return informe


def anunciar(que: str, inicio: float) -> None:
    print(f"[{time.monotonic() - inicio:5.0f} s] {que}", file=sys.stderr, flush=True)


def ensayar(
    e: Ensayo, a: Lado, b: Lado, base: str, almacen: AlmacenS3, solo_saturar: bool
) -> tuple[dict[str, float], dict[str, Any]]:
    inicio = time.monotonic()
    decir = partial(anunciar, inicio=inicio)
    etapas: dict[str, tuple[Lado, Lado]] = {}
    extra: dict[str, Any] = {}
    api_pid = pid_de_la_api()
    with tempfile.TemporaryDirectory() as nombre, Intermediario(almacen.url) as medio:
        carpeta = Path(nombre)
        decir("uso normal")
        with trabajador(base, medio.url, carpeta):
            etapas["referencia"] = e.etapa(a, b, 30 if solo_saturar else 60, 3, 3)
            e.vaciar(60)
        decir("se cargan las fotos previas, con el trabajador detenido")
        previas = Medidas()
        with ThreadPoolExecutor(4) as hilos:
            for tarea in [hilos.submit(e.subir, a, 1 + n % 2, PREVIAS // 4) for n in range(4)]:
                previas.sumar(tarea.result())
        extra["cargas_previas"] = previas.informe()
        with trabajador(base, medio.url, carpeta, PRIMERO) as uno:
            decir(f"A satura, con {e.pendientes()} fotos en la cola")
            desde, con_cola = e.hora(), [0.0]

            def cronometrar() -> None:
                arranque = time.monotonic()
                while e.pendientes(a.agencia.id) and time.monotonic() - arranque < 120:
                    e.cortar.wait(0.5)
                con_cola[0] = time.monotonic() - arranque

            etapas["saturacion"] = e.etapa(a, b, 120, DE_A, DE_B, cronometrar)
            if solo_saturar:
                extra["vaciado_tras_saturar_s"] = round(e.vaciar(300), 1)
            time.sleep(1)
            esperas = e.esperas(b.agencia.id, desde)
            extra["segundos_con_cola_de_a"] = round(con_cola[0], 1)
            extra["foto_de_b_lista_mediana_s"] = round(esperas[len(esperas) // 2], 2)
            medidas = {"foto_de_b_lista_max_s": esperas[-1]}
            if solo_saturar:
                medidas["memoria_trabajador_mb"] = memoria_mb(uno.pid)
            else:
                e.vaciar(300)
                medidas |= recuperar(e, a, b, base, medio, uno, carpeta, etapas, extra, decir)
            medidas["memoria_api_mb"] = memoria_mb(api_pid)
            caidos = [uno.poll() is not None, not Path(f"/proc/{api_pid}").exists()]
            medidas["procesos_terminados"] = medidas.get("procesos_terminados", 0) + sum(caidos)
    decir("terminado")
    return medidas | resumir(etapas, extra), extra


def recuperar(
    e: Ensayo,
    a: Lado,
    b: Lado,
    base: str,
    medio: Intermediario,
    uno: subprocess.Popen[bytes],
    carpeta: Path,
    etapas: dict[str, tuple[Lado, Lado]],
    extra: dict[str, Any],
    decir: Callable[[str], None],
) -> dict[str, float]:
    """Congela el trabajador con una foto en curso, lo releva y después pierde respuestas."""
    relevo: list[subprocess.Popen[bytes]] = []
    contextos = trabajador(base, medio.url, carpeta)
    decir("se congela el trabajador con una foto en curso")
    medio.retener = guardar_una("copia")

    def congelar() -> None:
        if not medio.retenida.wait(60):
            raise RuntimeError("Ninguna foto llegó a guardarse")
        uno.send_signal(signal.SIGSTOP)
        medio.soltar.set()
        e.cortar.wait(SEGUNDOS_HASTA_EL_RELEVO)
        extra["cola_al_relevar"] = e.pendientes()
        relevo.append(contextos.__enter__())
        e.cortar.wait(SEGUNDOS_CONGELADO - SEGUNDOS_HASTA_EL_RELEVO)
        uno.send_signal(signal.SIGCONT)
        decir("despierta el primero")

    try:
        etapas["congelado"] = e.etapa(a, b, SEGUNDOS_CONGELADO + 10, 40, 10, congelar)
        e.vaciar(180)
        with e.administrador.connect() as conexion:
            extra["retomadas_tras_congelar"] = conexion.scalar(
                text("SELECT count(*) FROM trabajo WHERE intentos > 1")
            )
        decir("se pierden las respuestas del almacén")
        medio.perder = guardar_una("copia")
        etapas["respuesta_perdida"] = e.etapa(a, b, 60, 6, 4)
        medio.perder = None
        extra["respuestas_perdidas"] = medio.perdidas
        decir(f"vuelve el almacén, con {e.pendientes()} fotos sin terminar")
        vacia = e.vaciar(LIMITE_DE_ESPERA)
        time.sleep(1)
        registro = (carpeta / f"{PRIMERO}.log").read_text(encoding="utf-8")
        return etapas_sin_ocurrir(extra["retomadas_tras_congelar"], registro, medio.perdidas) | {
            "cola_vacia_s": vacia,
            "memoria_trabajador_mb": max(memoria_mb(p.pid) for p in [uno, *relevo]),
            "procesos_terminados": sum(p.poll() is not None for p in relevo),
        }
    finally:
        if relevo:
            contextos.__exit__(None, None, None)


# El trabajador que se congela.
PRIMERO = "primero"
# Lo dicen los dos avisos de un intento que ya no puede confirmar (`inmorural_worker.cola`).
INTENTO_RECHAZADO = "ya no estaba vigente"


def etapas_sin_ocurrir(retomadas: int, registro: str, perdidas: int) -> dict[str, float]:
    """1 por cada cosa que el ensayo tenía que provocar y no pasó."""
    return {
        "congelado_sin_retomar": float(retomadas < 1),
        "congelado_sin_rechazo": float(INTENTO_RECHAZADO not in registro),
        "sin_respuesta_perdida": float(perdidas < 1),
    }


# Un poco más que el límite, para saber cuánto tardó si no lo cumple.
LIMITE_DE_ESPERA = 700


def resumir(etapas: dict[str, tuple[Lado, Lado]], extra: dict[str, Any]) -> dict[str, float]:
    """Lo peor de todas las etapas, y el detalle de cada una para el informe."""
    lados_a = [a for a, _ in etapas.values()]
    lados_b = [b for _, b in etapas.values()]
    extra["etapas"] = {
        nombre: {
            f"{cual}_{que}": medidas.informe()
            for cual, lado in (("a", a), ("b", b))
            for que, medidas in (
                ("lecturas", lado.lecturas),
                ("guardados", lado.guardados),
                ("cargas", lado.cargas),
                ("bajas", lado.bajas),
            )
            if medidas.tiempos
        }
        for nombre, (a, b) in etapas.items()
    }
    # El límite de las bajas es para cuando A satura: el uso normal queda solo en el detalle.
    bajas = [a.bajas for nombre, (a, _) in etapas.items() if nombre != "referencia"]
    extra["rechazos_429_de_a"] = sum(a.cuenta(429) for a in lados_a)
    sin_almacen = etapas.get("respuesta_perdida", (None, None))[0]
    return {
        "lecturas_p95_ms": max(m.lecturas.percentil(95) for m in lados_a + lados_b),
        "guardados_p95_ms": max(b.guardados.percentil(95) for b in lados_b),
        "errores_de_b_pct": max(b.porcentaje(sum(m.fallas for m in b.todas())) for b in lados_b),
        "errores_5xx_de_a_pct": max(
            a.porcentaje(a.cuenta(0, 500, 502, 503, 504)) for a in lados_a if a is not sin_almacen
        ),
        "bajas_de_a_p95_ms": max(m.percentil(95) for m in bajas),
        "bajas_de_a_max_ms": max(m.percentil(100) for m in bajas),
        "bajas_de_a_rechazadas": sum(m.fallas for m in bajas),
        "sin_conexion_de_b": sum(b.cuenta(503) for b in lados_b),
    }


def leer_limites(cambios: list[str]) -> dict[str, float | None]:
    limites = dict(LIMITES)
    for cambio in cambios:
        nombre, _, valor = cambio.partition("=")
        if nombre not in limites:
            raise SystemExit(f"No hay un límite llamado {nombre}: {', '.join(limites)}")
        limites[nombre] = float(valor) if valor else None
    return limites


def main() -> int:
    opciones = argparse.ArgumentParser()
    opciones.add_argument("--orden-anterior", action="store_true")
    opciones.add_argument("--limite", action="append", default=[], metavar="NOMBRE=VALOR")
    o = opciones.parse_args()
    limites = leer_limites(o.limite)
    cortar = Event()

    def detener(*_: object) -> None:
        # Los hilos terminan lo que tienen en curso, y los `finally` no dejan nada atrás.
        cortar.set()
        sys.exit(143)

    almacen, firmante = AlmacenS3.desde_entorno(), Firmante()
    with ProcessPoolExecutor(4) as procesos:
        fotos = list(procesos.map(dibujar, range(PREVIAS + DE_A + DE_B + 70), chunksize=20))
    # Recién acá: los procesos de arriba heredarían la señal.
    signal.signal(signal.SIGTERM, detener)
    signal.signal(signal.SIGINT, detener)
    with base_temporal("head") as base:
        administrador = crear_motor(
            usuario="inmorural", base=base, conexiones=4, limite_de_consulta=0
        )
        with administrador.begin() as conexion:
            grande, chica = cargar(conexion, 20_000), cargar(conexion, 100)
            if o.orden_anterior:
                conexion.execute(text(ORDEN_ANTERIOR))
        analizar(administrador)
        # Lo que falta escribir de la preparación no tiene que mezclarse con lo que se mide.
        with administrador.connect().execution_options(isolation_level="AUTOCOMMIT") as conexion:
            conexion.execute(text("CHECKPOINT"))
        a, b = (
            Lado(x, [x.persona, *(sumar(administrador, x, "colaborador") for _ in range(3))])
            for x in (grande, chica)
        )
        with administrador.connect() as conexion:
            migracion = conexion.scalar(text("SELECT version_num FROM alembic_version"))
            postgresql = conexion.scalar(text("SHOW server_version"))
        try:
            with api(base, firmante) as direccion:
                ensayo = Ensayo(direccion, firmante, administrador, cortar)
                ensayo.fotos = iter(fotos)
                vista = Thread(target=ensayo.mirar, daemon=True)
                vista.start()
                antes, empezo = esperas_del_equipo(), time.monotonic()
                try:
                    medidas, extra = ensayar(ensayo, a, b, base, almacen, o.orden_anterior)
                finally:
                    ensayo.cortar.set()
                    vista.join(timeout=10)
            # Con porcentajes altos, los tiempos hablan del equipo y no del sistema.
            segundos = time.monotonic() - empezo
            equipo = {
                recurso: round((hasta - antes[recurso]) / segundos / 10_000, 1)
                for recurso, hasta in esperas_del_equipo().items()
            }
            final = copias(administrador, almacen, (a, b))
        finally:
            borrar(almacen, (a, b))
            administrador.dispose()
    medidas["fotos_sin_una_copia"] = final["fotos"] - final["con_una_copia"]
    medidas["intentos_max"] = final["intentos_max"]
    comparadas = comparar(medidas, limites)
    resultados = {c["resultado"] for c in comparadas.values()}
    informe = {
        "migracion": migracion,
        "postgresql": postgresql,
        "python": sys.version.split()[0],
        "procesadores": os.cpu_count(),
        "espera_del_equipo_pct": equipo,
        "orden_anterior": o.orden_anterior,
        "bytes_por_foto": round(sum(map(len, fotos)) / len(fotos)),
        "limites": comparadas,
        **final,
        **extra,
    }
    print(json.dumps(informe, ensure_ascii=False, indent=2))
    if "no cumple" in resultados:
        fallan = [n for n, c in comparadas.items() if c["resultado"] == "no cumple"]
        print(f"No cumple: {', '.join(fallan)}", file=sys.stderr)
        return 1
    if "pendiente" in resultados:
        print("Falta aprobar algún límite: el resultado queda pendiente", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
