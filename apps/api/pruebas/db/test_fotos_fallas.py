"""Fallas de las fotos que la aceptación de C-11a no cubría."""

from collections.abc import Callable
from dataclasses import replace
from uuid import uuid4

import pytest
from sqlalchemy import Engine, text
from test_fotos import (  # noqa: F401 # las fixtures se usan por su nombre
    Almacen,
    Sesion,
    almacen,
    app,
    borrador,
    cliente,
    efectos,
    encargada,
    png,
    procesar,
    subido,
    trabajador,
    trabajadores,
)

from ensayo import DosAgencias
from inmorural_api.db.grupos import Grupos
from inmorural_api.limites.tipos import ANALISIS
from inmorural_api.limites.turnos import Turnos
from inmorural_comun.base import Grupo

pytestmark = pytest.mark.integracion


def romper(*_: object) -> None:
    raise ConnectionError("almacén caído")


def test_un_original_que_no_se_decodifica_queda_fallido(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: Almacen,  # noqa: F811
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    archivo = subido(encargada, borrador(administrador, agencias[0]), png(40))
    for clave in [c for c in almacen.objetos if archivo in c]:
        almacen.objetos[clave] = b"cortado"
    procesar(administrador, trabajador, almacen, encargada.agencia, archivo)
    assert encargada.leer(f"/{archivo}").json()["estado"] == "fallido"
    assert archivo in [a["id"] for a in encargada.leer("?limite=100").json()["items"]]
    assert encargada.leer(f"/{archivo}/contenido").status_code == 404
    assert encargada.permiso(archivo, "autorizar", 2).status_code == 409


RETIRAR = "UPDATE oferta SET visibilidad = 'retirada' WHERE id = :id"
VENDER = "UPDATE oferta SET disponibilidad = 'vendida' WHERE id = :id"


@pytest.mark.parametrize("cambio", [RETIRAR, VENDER])
def test_una_oferta_retirada_o_cerrada_no_recibe_fotos(
    cambio: str,
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: Almacen,  # noqa: F811
    administrador: Engine,
) -> None:
    revision = borrador(administrador, agencias[0])
    with administrador.begin() as conexion:
        oferta = conexion.scalar(
            text("SELECT oferta_id FROM revision WHERE id = :r"), {"r": revision}
        )
        conexion.execute(text(cambio), {"id": oferta})
    antes = efectos(administrador, encargada.agencia)
    r = encargada.subir(png(41), revision)
    assert r.status_code == 422, r.text
    assert "oferta_cerrada" in r.text
    assert not almacen.objetos
    assert efectos(administrador, encargada.agencia) == antes


def test_la_lista_se_pagina_sin_repetir(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: Almacen,  # noqa: F811
    administrador: Engine,
) -> None:
    revision = borrador(administrador, agencias[0])
    nuevos = [subido(encargada, revision, png(n)) for n in (50, 51, 52)]
    vistos: list[str] = []
    cursor = ""
    while True:
        pagina = encargada.leer(f"?limite=2{cursor}").json()
        assert len(pagina["items"]) <= 2
        vistos += [a["id"] for a in pagina["items"]]
        if "siguiente" not in pagina:
            break
        cursor = f"&cursor={pagina['siguiente']}"
    assert len(vistos) == len(set(vistos))
    assert [v for v in vistos if v in nuevos] == nuevos
    assert encargada.leer(f"?cursor={uuid4()}").status_code == 400
    assert encargada.leer("?cursor=no-es-un-id").status_code == 400


def test_con_el_almacen_caido_responde_503_y_no_registra(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: Almacen,  # noqa: F811
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    revision = borrador(administrador, agencias[0])
    archivo = subido(encargada, revision, png(60))
    procesar(administrador, trabajador, almacen, encargada.agencia, archivo)
    antes = efectos(administrador, encargada.agencia)
    monkeypatch.setattr(almacen, "guardar", romper)
    monkeypatch.setattr(almacen, "leer", romper)
    for respuesta in (
        encargada.subir(png(61), revision),
        encargada.leer(f"/{archivo}/contenido"),
    ):
        assert respuesta.status_code == 503, respuesta.text
        assert respuesta.headers["retry-after"] == "1"
    assert efectos(administrador, encargada.agencia) == antes


def test_el_objeto_se_sube_sin_transaccion_abierta(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: Almacen,  # noqa: F811
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    abiertas: list[int] = []
    guardar: Callable[[str, bytes, str], None] = almacen.guardar
    ver = text(
        "SELECT count(*) FROM pg_stat_activity WHERE datname = current_database()"
        " AND usename = 'inmorural_api' AND state LIKE 'idle in transaction%'"
    )

    def mirar(clave: str, contenido: bytes, tipo: str) -> None:
        with administrador.connect() as conexion:
            abiertas.append(conexion.scalar(ver) or 0)
        guardar(clave, contenido, tipo)

    monkeypatch.setattr(almacen, "guardar", mirar)
    subido(encargada, borrador(administrador, agencias[0]), png(70))
    assert abiertas == [0]


def test_sin_turno_para_decodificar_responde_503(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: Almacen,  # noqa: F811
    administrador: Engine,
    grupos: Grupos,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    analisis = Turnos(replace(ANALISIS, plazo=0.05))
    monkeypatch.setitem(grupos.turnos, ANALISIS.nombre, analisis)
    with analisis.tomar_en_hilo("otra"):
        r = encargada.subir(png(80), borrador(administrador, agencias[0]))
    assert r.status_code == 503, r.text
    assert not almacen.objetos
