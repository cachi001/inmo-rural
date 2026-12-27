import logging
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from coevo_worker import __main__ as principal
from coevo_worker.estado import VIGENCIA_EN_SEGUNDOS, anotar, archivo_de_estado, esta_listo


@pytest.fixture
def estado(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    destino = tmp_path / "estado"
    monkeypatch.setenv("COEVO_WORKER_ESTADO", str(destino))
    return destino


def test_estado_segun_la_ultima_senal(estado: Path) -> None:
    assert not esta_listo()
    anotar(True)
    assert esta_listo()
    assert not esta_listo(archivo_de_estado().stat().st_mtime + VIGENCIA_EN_SEGUNDOS)
    anotar(False)
    assert not esta_listo()


def lanzar(tmp_path: Path) -> subprocess.Popen[str]:
    entorno = os.environ | {
        "COEVO_SECRETOS": str(tmp_path),
        "COEVO_BASE_USUARIO": "coevo_trabajador",
        "COEVO_BASE_SERVIDOR": "127.0.0.1",
        "COEVO_BASE_PUERTO": "1",
    }
    return subprocess.Popen(
        [sys.executable, "-m", "coevo_worker"],
        env=entorno,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )


def test_informa_la_base_caida_y_termina_al_pedirlo(estado: Path, tmp_path: Path) -> None:
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    proceso = lanzar(tmp_path)
    limite = time.monotonic() + 15
    while not estado.exists() and time.monotonic() < limite:
        time.sleep(0.05)
    assert estado.read_text(encoding="utf-8") == "sin_base"
    proceso.send_signal(signal.SIGTERM)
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


def test_una_falla_que_lo_detiene_no_muestra_su_texto(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "base_clave").write_text("clave-de-prueba", encoding="utf-8")
    monkeypatch.setenv("COEVO_SECRETOS", str(tmp_path))
    monkeypatch.setenv("COEVO_BASE_USUARIO", "coevo_trabajador")

    def fallar(*_: object) -> None:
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
