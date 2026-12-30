"""El adaptador S3 contra el almacén real del Compose, con la clave de la API.

Necesita la red del almacén y la clave montada en `/run/almacen` (ver infra/pruebas/integral.sh).
"""

import urllib.error
import urllib.request
from dataclasses import replace
from pathlib import Path
from uuid import uuid4

import pytest

from inmorural_comun.almacen import AlmacenNoDisponible, AlmacenS3, ObjetoInexistente

pytestmark = pytest.mark.integracion


@pytest.fixture
def almacen() -> AlmacenS3:
    return AlmacenS3.desde_entorno()


def test_guarda_lee_lista_y_borra(almacen: AlmacenS3) -> None:
    prefijo = f"ensayo-{uuid4()}/"
    almacen.guardar(prefijo + "a/original", b"\x89PNG uno", "image/png")
    almacen.guardar(prefijo + "a/copia", b"\x89PNG dos", "image/png")
    almacen.guardar(prefijo + "a/copia", b"\x89PNG dos", "image/png")  # repetir no duplica
    assert almacen.leer(prefijo + "a/original") == b"\x89PNG uno"
    assert sorted(almacen.claves(prefijo)) == [prefijo + "a/copia", prefijo + "a/original"]
    almacen.borrar(prefijo + "a/copia")
    almacen.borrar(prefijo + "a/copia")  # borrar lo que no está no falla
    assert almacen.claves(prefijo) == [prefijo + "a/original"]
    almacen.borrar(prefijo + "a/original")
    with pytest.raises(ObjetoInexistente):
        almacen.leer(prefijo + "a/original")
    with pytest.raises(KeyError):  # la misma forma que el doble de las pruebas
        almacen.leer(prefijo + "a/original")


def test_lista_mas_de_una_pagina(almacen: AlmacenS3) -> None:
    prefijo = f"ensayo-{uuid4()}/"
    claves = {f"{prefijo}{n:04d}" for n in range(1005)}
    for clave in claves:
        almacen.guardar(clave, b"x", "image/png")
    try:
        assert set(almacen.claves(prefijo)) == claves
    finally:
        for clave in claves:
            almacen.borrar(clave)


def test_sin_firma_no_se_lee_nada(almacen: AlmacenS3) -> None:
    clave = f"ensayo-{uuid4()}/original"
    almacen.guardar(clave, b"privado", "image/jpeg")
    try:
        for direccion in (
            f"{almacen.url}/{almacen.cubeta}/{clave}",
            f"{almacen.url}/{almacen.cubeta}",
        ):
            with pytest.raises(urllib.error.HTTPError) as error:
                urllib.request.urlopen(direccion, timeout=5)  # noqa: S310
            assert error.value.code == 403
            error.value.close()
    finally:
        almacen.borrar(clave)


def test_una_clave_equivocada_no_entra(tmp_path: Path) -> None:
    propio = AlmacenS3.desde_entorno()
    (tmp_path / "almacen_clave_id").write_text(
        (propio.claves_en / "almacen_clave_id").read_text(encoding="utf-8"), encoding="utf-8"
    )
    (tmp_path / "almacen_clave_secreta").write_text("0" * 64, encoding="utf-8")
    ajeno = replace(propio, claves_en=tmp_path)
    with pytest.raises(AlmacenNoDisponible):
        ajeno.guardar(f"ensayo-{uuid4()}", b"x", "image/png")
    with pytest.raises(AlmacenNoDisponible):
        ajeno.claves()


def test_sin_almacen_responde_no_disponible() -> None:
    propio = AlmacenS3.desde_entorno()
    caido = replace(propio, url="http://127.0.0.1:1")
    with pytest.raises(AlmacenNoDisponible) as error:
        caido.leer("cualquiera")
    assert "cualquiera" not in str(error.value)
