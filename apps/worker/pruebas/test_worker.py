import logging
import os
import signal
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Event
from typing import cast

import pytest

from inmorural_comun.base import crear_motor
from inmorural_worker import __main__ as principal
from inmorural_worker.cola import Tareas
from inmorural_worker.estado import VIGENCIA_EN_SEGUNDOS, anotar, archivo_de_estado, esta_listo
from inmorural_worker.latido import SEGUNDOS_ENTRE_LATIDOS, VIGENCIA_DE_UNA_VUELTA, Latido


@pytest.fixture
def estado(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    destino = tmp_path / "estado"
    monkeypatch.setenv("INMORURAL_WORKER_ESTADO", str(destino))
    return destino


def test_estado_segun_la_ultima_senal(estado: Path) -> None:
    assert not esta_listo()
    anotar(True)
    assert esta_listo()
    assert not esta_listo(archivo_de_estado().stat().st_mtime + VIGENCIA_EN_SEGUNDOS)
    anotar(False)
    assert not esta_listo()


# En Windows SIGTERM mata el proceso sin avisar; la señal de corte pide un grupo propio.
if sys.platform == "win32":
    CORTE, OPCIONES = signal.CTRL_BREAK_EVENT, subprocess.CREATE_NEW_PROCESS_GROUP
else:
    CORTE, OPCIONES = signal.SIGTERM, 0


def lanzar(tmp_path: Path, **mas: str) -> subprocess.Popen[str]:
    entorno = (
        os.environ
        | mas
        | {
            "INMORURAL_SECRETOS": str(tmp_path),
            "INMORURAL_BASE_USUARIO": "inmorural_trabajador",
            "INMORURAL_BASE_SERVIDOR": "127.0.0.1",
            "INMORURAL_BASE_PUERTO": "1",
        }
    )
    return subprocess.Popen(
        [sys.executable, "-m", "inmorural_worker"],
        env=entorno,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        creationflags=OPCIONES,
    )


def test_informa_la_base_caida_y_termina_al_pedirlo(estado: Path, tmp_path: Path) -> None:
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    proceso = lanzar(tmp_path)
    limite = time.monotonic() + 15
    while not estado.exists() and time.monotonic() < limite:
        time.sleep(0.05)
    assert estado.read_text(encoding="utf-8") == "sin_base"
    proceso.send_signal(CORTE)
    salida, _ = proceso.communicate(timeout=10)
    assert proceso.returncode == 0
    assert "Base no disponible" in salida
    assert "Trabajador detenido" in salida
    assert "clave-de-prueba" not in salida


def test_sin_secreto_se_detiene_y_lo_nombra(estado: Path, tmp_path: Path) -> None:
    proceso = lanzar(tmp_path)
    salida, _ = proceso.communicate(timeout=15)
    assert proceso.returncode != 0
    assert "base_clave" in salida


def test_con_la_base_caida_la_cola_espera_y_se_detiene(
    estado: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("INMORURAL_BASE_SERVIDOR", "127.0.0.1")
    monkeypatch.setenv("INMORURAL_BASE_PUERTO", "1")
    motor, detener = crear_motor(usuario="inmorural_trabajador", clave="x"), Event()
    with ThreadPoolExecutor(1) as hilos:
        corriendo = hilos.submit(
            principal.ejecutar, motor, detener, 0.05, cast(Tareas, {"tipo": object()})
        )
        limite = time.monotonic() + 15
        while not estado.exists() and time.monotonic() < limite:
            time.sleep(0.05)
        assert not corriendo.done()
        detener.set()
        corriendo.result(timeout=15)
    motor.dispose()
    assert estado.read_text(encoding="utf-8") == "sin_base"


def test_una_falla_de_la_cola_llega_al_hilo_principal(
    estado: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def fallar(*_: object) -> bool:
        raise RuntimeError("Falló con 3515550199")

    monkeypatch.setattr(principal, "atender_la_siguiente", fallar)
    monkeypatch.setattr(principal, "base_responde", lambda _: True)
    motor = crear_motor(usuario="inmorural_trabajador", clave="x")
    with pytest.raises(RuntimeError):
        principal.ejecutar(motor, Event(), 0.05, cast(Tareas, {"tipo": object()}))
    motor.dispose()


def test_una_falla_que_lo_detiene_no_muestra_su_texto(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    monkeypatch.setenv("INMORURAL_SECRETOS", str(tmp_path))
    monkeypatch.setenv("INMORURAL_BASE_USUARIO", "inmorural_trabajador")

    def fallar(*_: object, **__: object) -> None:
        raise RuntimeError("Falló con 3515550199")

    monkeypatch.setattr(principal, "ejecutar", fallar)
    anteriores = {s: signal.getsignal(s) for s in (signal.SIGTERM, signal.SIGINT)}
    try:
        assert principal.main() == 1
    finally:
        for senal, anterior in anteriores.items():
            signal.signal(senal, anterior)
        logging.root.handlers = []
    salida = "".join(capsys.readouterr())
    assert "3515550199" not in salida
    assert '"error.type": "RuntimeError"' in salida


def test_un_modo_desconocido_no_arranca_y_nombra_la_variable(estado: Path, tmp_path: Path) -> None:
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    proceso = lanzar(tmp_path, INMORURAL_REVALIDAR_ACCESO="si")
    salida, _ = proceso.communicate(timeout=15)
    assert proceso.returncode == 1
    assert "INMORURAL_REVALIDAR_ACCESO" in salida
    assert not estado.exists()


def test_el_latido_se_corta_si_la_cola_se_traba(capsys: pytest.CaptureFixture[str]) -> None:
    ahora = 0.0
    latido = Latido(lambda: ahora)

    def avisa() -> bool:
        capsys.readouterr()
        latido.avisar()
        return "La cola avanza" in capsys.readouterr().out

    assert not avisa()  # Todavía no dio ninguna vuelta.
    latido.vuelta()
    assert avisa()
    assert not avisa()  # Uno por minuto.
    ahora = SEGUNDOS_ENTRE_LATIDOS
    assert avisa()
    ahora = VIGENCIA_DE_UNA_VUELTA  # Una tarea superó su plazo sin terminar.
    assert not avisa()
    latido.vuelta()
    assert avisa()
