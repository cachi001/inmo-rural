"""Cartera y borradores (E02 y ET_01), con dos agencias y la base real."""

from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text

from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.ofertas import rutas

pytestmark = pytest.mark.integracion

PENDIENTE: dict[str, Any] = {"precio": {"modo": "pendiente"}, "pendientes": []}


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    aplicacion.include_router(rutas.router, prefix="/api/v1")
    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def cliente(app: FastAPI, firmante: Firmante) -> Iterator[TestClient]:
    app.state.clerk = firmante.configuracion()
    yield TestClient(app)


class Sesion:
    """Pedidos de una persona dentro de una agencia."""

    def __init__(self, cliente: TestClient, firmante: Firmante, agencia: Agencia) -> None:
        self.cliente = cliente
        self.firmante = firmante
        self.agencia = agencia

    def pedir(
        self,
        metodo: str,
        ruta: str,
        cuerpo: object = None,
        clave: UUID | None = None,
        version: int | None = None,
    ) -> Any:  # noqa: ANN401
        cabeceras = self.firmante.cabeceras(str(self.agencia.persona))
        if metodo != "GET":
            cabeceras["Idempotency-Key"] = str(clave or uuid4())
        if version is not None:
            cabeceras["X-Version-Esperada"] = str(version)
        return self.cliente.request(
            metodo, f"/api/v1/agencias/{self.agencia.id}{ruta}", headers=cabeceras, json=cuerpo
        )

    def inmueble(self, codigo: str, tipo: str = "campo") -> dict[str, Any]:
        r = self.pedir("POST", "/inmuebles", {"codigo": codigo, "tipo": tipo, "fuente": "Panel"})
        assert r.status_code == 201, r.text
        return dict(r.json())

    def oferta(self, referencia: str, tipo: str = "campo") -> dict[str, Any]:
        bien = self.inmueble(referencia, tipo)
        r = self.pedir(
            "POST",
            "/ofertas",
            {"inmueble_id": bien["id"], "referencia": referencia, "operacion": "venta"},
        )
        assert r.status_code == 201, r.text
        return dict(r.json())

    def guardar(
        self, oferta: str, version: int, cambios: dict[str, Any], clave: UUID | None = None
    ) -> Any:  # noqa: ANN401
        return self.pedir("PUT", f"/ofertas/{oferta}/borrador", PENDIENTE | cambios, clave, version)


@pytest.fixture
def norte(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[0])


@pytest.fixture
def sur(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[1])


def contar(administrador: Engine, agencia: UUID, tabla: str) -> int:
    with administrador.connect() as conexion:
        consulta = text(f"SELECT count(*) FROM {tabla} WHERE agencia_id = :a")  # noqa: S608
        return int(conexion.execute(consulta, {"a": agencia}).scalar_one())


def test_alta_completa_y_lista(norte: Sesion, contrato: dict[str, Any]) -> None:
    oferta = norte.oferta("la-014")
    validador(contrato, "Oferta").validate(oferta)
    edicion = {
        "titulo": "Campo La Aurora",
        "zona": "Pergamino",
        "precio": {"modo": "informado", "importe": "7800.00", "moneda": "USD", "base": "ha"},
        "ofrecida_m2": "361000.0000",
        "uso_actual": "Agrícola",
        "acceso": "Camino de tierra",
        "agua": "Molino",
        "mejoras": "Casa y galpón",
    }
    r = norte.guardar(oferta["id"], 1, edicion)
    assert r.status_code == 200, r.text
    revision = r.json()
    validador(contrato, "Revision").validate(revision)
    assert revision["version_oferta"] == 2
    assert revision["contenido"] == edicion | {"pendientes": []}
    assert r.headers["cache-control"] == "no-store"

    leida = norte.pedir("GET", f"/ofertas/{oferta['id']}/revisiones/{revision['id']}")
    assert leida.json() == revision

    pagina = norte.pedir("GET", "/ofertas?referencia=la-014").json()
    validador(contrato, "PaginaOferta").validate(pagina)
    (fila,) = pagina["items"]
    assert fila["visibilidad"] == "borrador"
    assert fila["revision_trabajo_id"] == revision["id"]
    assert "revision_publica_id" not in fila
    assert fila["resumen"] == {
        "tipo": "campo",
        "estado": "borrador",
        "titulo": "Campo La Aurora",
        "zona": "Pergamino",
        "ofrecida_m2": "361000.0000",
        "precio": edicion["precio"],
    }
    assert norte.pedir("GET", f"/ofertas/{oferta['id']}").json() == fila


def test_oferta_sin_borrador_trae_solo_el_tipo(norte: Sesion) -> None:
    oferta = norte.oferta("nueva-1", "lote")
    assert oferta["resumen"] == {"tipo": "lote"}
    assert "revision_trabajo_id" not in oferta


def test_casa_con_cubierta_y_terreno(norte: Sesion) -> None:
    oferta = norte.oferta("casa-9", "casa")
    edicion = {
        "cubierta_m2": "140.0000",
        "terreno_m2": "600.0000",
        "precio": {"modo": "informado", "importe": "95000.00", "moneda": "USD", "base": "total"},
    }
    r = norte.guardar(oferta["id"], 1, edicion)
    assert r.status_code == 200, r.text
    assert r.json()["contenido"] == edicion | {"pendientes": []}
    resumen = norte.pedir("GET", f"/ofertas/{oferta['id']}").json()["resumen"]
    assert resumen["cubierta_m2"] == "140.0000"
    assert "ofrecida_m2" not in resumen


def test_nada_de_otra_agencia(norte: Sesion, sur: Sesion, contrato: dict[str, Any]) -> None:
    oferta = norte.oferta("solo-norte")
    revision = norte.guardar(oferta["id"], 1, {}).json()
    bien = oferta["inmueble_id"]
    # Con su propia agencia, los identificadores ajenos no existen.
    assert sur.pedir("GET", f"/inmuebles/{bien}").status_code == 404
    assert sur.pedir("GET", f"/ofertas/{oferta['id']}").status_code == 404
    assert (
        sur.pedir("GET", f"/ofertas/{oferta['id']}/revisiones/{revision['id']}").status_code == 404
    )
    assert sur.guardar(oferta["id"], 2, {}).status_code == 404
    cuerpo = {"inmueble_id": bien, "referencia": "robada", "operacion": "venta"}
    assert sur.pedir("POST", "/ofertas", cuerpo).status_code == 404
    lista = sur.pedir("GET", "/ofertas?limite=100").json()["items"]
    assert oferta["id"] not in [o["id"] for o in lista]
    codigos = sur.pedir("GET", "/inmuebles?limite=100").json()["items"]
    assert "solo-norte" not in [b["codigo"] for b in codigos]
    # Con la agencia ajena en la ruta, tampoco.
    intruso = Sesion(sur.cliente, sur.firmante, norte.agencia)
    cabeceras = sur.firmante.cabeceras(str(sur.agencia.persona))
    r = intruso.cliente.get(f"/api/v1/agencias/{norte.agencia.id}/ofertas", headers=cabeceras)
    assert r.status_code == 404
    validador(contrato, "Fallo").validate(r.json())


def test_cada_agencia_usa_sus_referencias(norte: Sesion, sur: Sesion) -> None:
    assert norte.oferta("la-001")["referencia"] == sur.oferta("la-001")["referencia"]


def test_referencia_y_codigo_repetidos(norte: Sesion) -> None:
    norte.oferta("la-002")
    repetido = {"codigo": "la-002", "tipo": "campo", "fuente": "Panel"}
    assert norte.pedir("POST", "/inmuebles", repetido).status_code == 409
    otro = norte.inmueble("la-003")
    cuerpo = {"inmueble_id": otro["id"], "referencia": "la-002", "operacion": "venta"}
    assert norte.pedir("POST", "/ofertas", cuerpo).status_code == 409


def test_un_loteo_no_se_ofrece(norte: Sesion) -> None:
    loteo = norte.inmueble("loteo-1", "loteo")
    cuerpo = {"inmueble_id": loteo["id"], "referencia": "loteo-1", "operacion": "venta"}
    assert norte.pedir("POST", "/ofertas", cuerpo).status_code == 422


def test_paginas_en_orden_de_referencia(norte: Sesion) -> None:
    for referencia in ("p-3", "p-1", "p-2"):
        norte.oferta(referencia)
    vistas: list[str] = []
    ruta = "/ofertas?limite=2"
    while True:
        pagina = norte.pedir("GET", ruta).json()
        vistas += [o["referencia"] for o in pagina["items"]]
        if "siguiente" not in pagina:
            break
        ruta = f"/ofertas?limite=2&cursor={pagina['siguiente']}"
    assert vistas == sorted(vistas)
    assert {"p-1", "p-2", "p-3"} <= set(vistas)


@pytest.mark.parametrize(
    "cambios",
    [
        {"precio": {"modo": "informado", "importe": "12,500.00", "moneda": "USD", "base": "ha"}},
        {"precio": {"modo": "informado", "importe": "0.00", "moneda": "USD", "base": "ha"}},
        {"precio": {"modo": "informado", "importe": "10.00", "moneda": "USD"}},
        {"precio": {"modo": "pendiente", "importe": "10.00"}},
        {"ofrecida_m2": "0.0000"},
        {"ofrecida_m2": "12.5"},
        {"titulo": ""},
        {"titulo": "x" * 81},
        {"titulo": None},
        {"titulo": "a\u0000b"},
        {"version": 9},
        {"ofrecida_m2": "5.0000\n"},
        {"precio": {"modo": "informado", "importe": "10.00\n", "moneda": "USD", "base": "ha"}},
        {"pendientes": [[[[[["x"]]]]]]},
    ],
    ids=str,
)
def test_borrador_invalido(cambios: dict[str, Any], norte: Sesion) -> None:
    oferta = norte.oferta(f"mal-{uuid4().hex[:8]}")
    r = norte.guardar(oferta["id"], 1, cambios)
    assert r.status_code == 400, r.text
    assert norte.pedir("GET", f"/ofertas/{oferta['id']}").json()["version"] == 1


def test_sin_fotos_todavia(norte: Sesion) -> None:
    oferta = norte.oferta("foto-1")
    assert norte.guardar(oferta["id"], 1, {"fotos": [str(uuid4())]}).status_code == 422


def test_dos_ediciones_de_la_misma_version(norte: Sesion, contrato: dict[str, Any]) -> None:
    oferta = norte.oferta("par-1")
    with ThreadPoolExecutor(2) as hilos:
        respuestas = list(
            hilos.map(lambda t: norte.guardar(oferta["id"], 1, {"titulo": t}), ["Uno", "Dos"])
        )
    assert sorted(r.status_code for r in respuestas) == [200, 409]
    perdida = next(r for r in respuestas if r.status_code == 409)
    validador(contrato, "Fallo").validate(perdida.json())
    assert perdida.json()["version_actual"] == 2
    # La que perdió puede volver a guardar sobre la versión vigente, en la misma revisión.
    ganada = next(r for r in respuestas if r.status_code == 200).json()
    otra = norte.guardar(oferta["id"], 2, {"titulo": "Tres"}).json()
    assert (otra["id"], otra["numero"], otra["version_oferta"]) == (ganada["id"], 1, 3)


def test_revision_enviada_queda_congelada(norte: Sesion, administrador: Engine) -> None:
    oferta = norte.oferta("cong-1")
    revision = norte.guardar(oferta["id"], 1, {"titulo": "Enviado"}).json()
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE revision SET estado = 'en_revision' WHERE id = :id"),
            {"id": revision["id"]},
        )
    assert norte.guardar(oferta["id"], 2, {"titulo": "Otro"}).status_code == 409
    leida = norte.pedir("GET", f"/ofertas/{oferta['id']}/revisiones/{revision['id']}").json()
    assert leida["contenido"]["titulo"] == "Enviado"


def test_repetir_un_guardado_no_lo_duplica(norte: Sesion, administrador: Engine) -> None:
    oferta = norte.oferta("rep-1")
    clave = uuid4()
    primero = norte.guardar(oferta["id"], 1, {"titulo": "Uno"}, clave)
    antes = contar(administrador, norte.agencia.id, "actividad")
    segundo = norte.guardar(oferta["id"], 1, {"titulo": "Uno"}, clave)
    assert (segundo.status_code, segundo.json()) == (200, primero.json())
    assert contar(administrador, norte.agencia.id, "actividad") == antes
    assert norte.guardar(oferta["id"], 1, {"titulo": "Otra cosa"}, clave).status_code == 409
    # Después de otro cambio, el reintento ya no puede mostrar lo que guardó.
    assert norte.guardar(oferta["id"], 2, {"titulo": "Dos"}).status_code == 200
    tarde = norte.guardar(oferta["id"], 1, {"titulo": "Uno"}, clave)
    assert (tarde.status_code, tarde.json()["version_actual"]) == (409, 3)


def test_repetir_un_alta_no_la_duplica(norte: Sesion, administrador: Engine) -> None:
    clave = uuid4()
    cuerpo = {"codigo": "rep-2", "tipo": "campo", "fuente": "Panel"}
    with ThreadPoolExecutor(2) as hilos:
        primero, segundo = hilos.map(
            lambda _: norte.pedir("POST", "/inmuebles", cuerpo, clave), range(2)
        )
    assert (primero.status_code, segundo.status_code) == (201, 201)
    assert primero.json() == segundo.json()
    assert contar(administrador, norte.agencia.id, "comando") == 2  # el sembrado y este


def test_consultar_un_comando(
    norte: Sesion, sur: Sesion, contrato: dict[str, Any], administrador: Engine
) -> None:
    oferta = norte.oferta("com-1")
    clave = uuid4()
    revision = norte.guardar(oferta["id"], 1, {}, clave).json()
    r = norte.pedir("GET", f"/comandos/{clave}")
    validador(contrato, "Resultado").validate(r.json())
    assert r.json() == {
        "estado": "confirmado",
        "operacion": "E02_08",
        "recurso_id": revision["id"],
        "codigo": 200,
        "version_resultado": 2,
    }
    assert sur.pedir("GET", f"/comandos/{clave}").status_code == 404
    assert norte.pedir("GET", f"/comandos/{uuid4()}").status_code == 404
    with administrador.connect() as conexion:
        actores = conexion.execute(
            text("SELECT actor_id FROM actividad WHERE recurso_id = :r"), {"r": revision["id"]}
        ).scalars()
        assert list(actores) == [norte.agencia.membresia]


def test_un_fallo_no_deja_comando(norte: Sesion) -> None:
    clave = uuid4()
    loteo = norte.inmueble("loteo-2", "loteo")
    cuerpo = {"inmueble_id": loteo["id"], "referencia": "loteo-2", "operacion": "venta"}
    assert norte.pedir("POST", "/ofertas", cuerpo, clave).status_code == 422
    assert norte.pedir("GET", f"/comandos/{clave}").status_code == 404


def test_entradas_que_la_base_no_admite(norte: Sesion) -> None:
    anidado: list[Any] = []
    for _ in range(1500):
        anidado = [anidado]
    oferta = norte.oferta("raro-1")
    assert norte.guardar(oferta["id"], 1, {"pendientes": anidado}).status_code == 400
    bien = norte.inmueble("raro-2")
    cuerpo = {"inmueble_id": bien["id"], "referencia": "abc\n", "operacion": "venta"}
    assert norte.pedir("POST", "/ofertas", cuerpo).status_code == 400
    for ruta in ("/inmuebles?codigo=%00", "/inmuebles?cursor=%00", "/ofertas?cursor=%00"):
        assert norte.pedir("GET", ruta).status_code == 400, ruta
