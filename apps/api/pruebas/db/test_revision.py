"""Revisión, permiso de difusión, aprobación e historial (C-08), con dos agencias y la base real."""

from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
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
from inmorural_api.ofertas import rutas as ofertas
from inmorural_api.revision import rutas as revision

pytestmark = pytest.mark.integracion

COMPLETO: dict[str, Any] = {
    "titulo": "Campo La Aurora",
    "zona": "Pergamino",
    "precio": {"modo": "informado", "importe": "7800.00", "moneda": "USD", "base": "ha"},
    "ofrecida_m2": "361000.0000",
    "pendientes": [],
}
PERMISO: dict[str, Any] = {
    "decision": "autorizada",
    "evidencia": "Folio 17 firmado por el propietario",
    "confirmada_en": "2026-12-27T15:00:00Z",
}


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    aplicacion.include_router(ofertas.router, prefix="/api/v1")
    aplicacion.include_router(revision.router, prefix="/api/v1")
    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def cliente(app: FastAPI, firmante: Firmante) -> Iterator[TestClient]:
    app.state.clerk = firmante.configuracion()
    yield TestClient(app)


class Sesion:
    """Pedidos de una persona dentro de una agencia."""

    def __init__(
        self, cliente: TestClient, firmante: Firmante, agencia: UUID, persona: UUID
    ) -> None:
        self.cliente = cliente
        self.firmante = firmante
        self.agencia = agencia
        self.persona = persona

    def pedir(
        self,
        metodo: str,
        ruta: str,
        cuerpo: object = None,
        clave: UUID | None = None,
        version: int | None = None,
    ) -> Any:  # noqa: ANN401
        cabeceras = self.firmante.cabeceras(str(self.persona))
        if metodo != "GET":
            cabeceras["Idempotency-Key"] = str(clave or uuid4())
        if version is not None:
            cabeceras["X-Version-Esperada"] = str(version)
        return self.cliente.request(
            metodo, f"/api/v1/agencias/{self.agencia}{ruta}", headers=cabeceras, json=cuerpo
        )

    def oferta(self, referencia: str, tipo: str = "campo") -> dict[str, Any]:
        bien = self.pedir(
            "POST", "/inmuebles", {"codigo": referencia, "tipo": tipo, "fuente": "Panel"}
        )
        assert bien.status_code == 201, bien.text
        r = self.pedir(
            "POST",
            "/ofertas",
            {"inmueble_id": bien.json()["id"], "referencia": referencia, "operacion": "venta"},
        )
        assert r.status_code == 201, r.text
        return dict(r.json())

    def guardar(self, oferta: str, version: int, edicion: dict[str, Any]) -> dict[str, Any]:
        r = self.pedir("PUT", f"/ofertas/{oferta}/borrador", edicion, version=version)
        assert r.status_code == 200, r.text
        return dict(r.json())

    def leer(self, oferta: str) -> dict[str, Any]:
        return dict(self.pedir("GET", f"/ofertas/{oferta}").json())

    def permiso(
        self, oferta: str, revision: str, version: int, cuerpo: dict[str, Any] = PERMISO
    ) -> Any:  # noqa: ANN401
        ruta = f"/ofertas/{oferta}/revisiones/{revision}/difusion"
        return self.pedir("PUT", ruta, cuerpo, version=version)

    def decidir(
        self,
        oferta: str,
        revision: str,
        accion: str,
        version: int,
        motivo: str | None = None,
        clave: UUID | None = None,
    ) -> Any:  # noqa: ANN401
        cuerpo = {"revision_id": revision, "accion": accion}
        if motivo is not None:
            cuerpo["motivo"] = motivo
        return self.pedir("POST", f"/ofertas/{oferta}/revision", cuerpo, clave, version)

    def previa(self, oferta: str, revision: str) -> Any:  # noqa: ANN401
        return self.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}/previa")


def sumar(administrador: Engine, agencia: Agencia, perfil: str) -> UUID:
    """Otra persona de la misma agencia, con el perfil pedido."""
    persona, membresia = uuid4(), uuid4()
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO persona (id, emisor, sujeto, nombre)"
                " VALUES (:p, 'https://ensayo.invalid', CAST(:p AS text), 'Persona')"
            ),
            {"p": persona},
        )
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :m, :p, :perfil, 'activa', :p)"
            ),
            {"a": agencia.id, "m": membresia, "p": persona, "perfil": perfil},
        )
    return persona


@pytest.fixture
def encargada(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[0].id, agencias[0].persona)


@pytest.fixture
def vendedor(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias, administrador: Engine
) -> Sesion:
    agencia = agencias[0]
    return Sesion(cliente, firmante, agencia.id, sumar(administrador, agencia, "vendedor"))


@pytest.fixture
def colaborador(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias, administrador: Engine
) -> Sesion:
    agencia = agencias[0]
    return Sesion(cliente, firmante, agencia.id, sumar(administrador, agencia, "colaborador"))


@pytest.fixture
def otra(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    """La encargada de la otra agencia."""
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


def lista_para_enviar(sesion: Sesion, encargada: Sesion, referencia: str) -> tuple[str, str, int]:
    """Oferta con un borrador completo y el permiso dado. Devuelve oferta, revisión y versión."""
    oferta = sesion.oferta(referencia)["id"]
    borrador = sesion.guardar(oferta, 1, COMPLETO)
    r = encargada.permiso(oferta, borrador["id"], borrador["version_oferta"])
    assert r.status_code == 200, r.text
    return oferta, borrador["id"], r.json()["version_oferta"]


def test_recorrido_completo(vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]) -> None:
    oferta = vendedor.oferta("la-014")["id"]
    borrador = vendedor.guardar(oferta, 1, COMPLETO)

    previa = vendedor.previa(oferta, borrador["id"])
    assert previa.status_code == 200, previa.text
    assert previa.headers["cache-control"] == "no-store"
    validador(contrato, "VistaPrevia").validate(previa.json())
    ficha = previa.json()["ficha"]
    assert previa.json()["faltantes"] == []
    assert ficha["total"] == "281580.00"
    assert ficha["url"].startswith("https://")
    assert ficha["imagenes"] == []

    # El vendedor no da el permiso: es del encargado.
    assert vendedor.permiso(oferta, borrador["id"], 2).status_code == 403
    r = encargada.permiso(oferta, borrador["id"], 2)
    assert r.status_code == 200, r.text
    validador(contrato, "Revision").validate(r.json())
    assert r.json()["autorizacion"]["decision"] == "autorizada"

    r = vendedor.decidir(oferta, borrador["id"], "enviar", 3)
    assert r.status_code == 200, r.text
    validador(contrato, "Oferta").validate(r.json())
    assert r.json()["resumen"]["estado"] == "en_revision"
    assert r.json()["visibilidad"] == "borrador"

    # Una revisión enviada queda congelada.
    congelada = vendedor.pedir("PUT", f"/ofertas/{oferta}/borrador", COMPLETO, version=4)
    assert congelada.status_code == 409
    assert vendedor.decidir(oferta, borrador["id"], "aprobar", 4).status_code == 403

    r = encargada.decidir(oferta, borrador["id"], "aprobar", 4)
    assert r.status_code == 200, r.text
    publicada = r.json()
    assert publicada["visibilidad"] == "publicada"
    assert publicada["revision_publica_id"] == borrador["id"]
    assert publicada["version"] == 5
    assert publicada["version_comercial"] == 2

    historial = vendedor.pedir("GET", f"/ofertas/{oferta}/publicaciones")
    assert historial.status_code == 200, historial.text
    validador(contrato, "PaginaEventoEditorial").validate(historial.json())
    assert [(e["accion"], e["version_resultado"]) for e in historial.json()["items"]] == [
        ("publicar", 5),
        ("enviar", 4),
    ]


def test_editar_no_cambia_lo_publicado(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, primera, version = lista_para_enviar(vendedor, encargada, "la-015")
    assert vendedor.decidir(oferta, primera, "enviar", version).status_code == 200
    assert encargada.decidir(oferta, primera, "aprobar", version + 1).status_code == 200

    segunda = vendedor.guardar(oferta, version + 2, COMPLETO | {"titulo": "Campo nuevo"})
    assert segunda["id"] != primera
    assert segunda["numero"] == 2
    leida = vendedor.leer(oferta)
    assert leida["revision_publica_id"] == primera
    assert leida["visibilidad"] == "publicada"
    assert leida["revision_trabajo_id"] == segunda["id"]

    v = segunda["version_oferta"]
    assert encargada.permiso(oferta, segunda["id"], v).status_code == 200
    assert vendedor.decidir(oferta, segunda["id"], "enviar", v + 1).status_code == 200
    r = encargada.decidir(oferta, segunda["id"], "aprobar", v + 2)
    assert r.status_code == 200, r.text
    assert r.json()["revision_publica_id"] == segunda["id"]
    anterior = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{primera}").json()
    assert anterior["estado"] == "sustituida"


def test_un_cambio_posterior_invalida_el_permiso(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-016")
    editada = vendedor.guardar(oferta, version, COMPLETO | {"zona": "Rojas"})
    assert editada["id"] == borrador
    assert "autorizacion" not in editada

    v = editada["version_oferta"]
    assert vendedor.decidir(oferta, borrador, "enviar", v).status_code == 200
    r = encargada.decidir(oferta, borrador, "aprobar", v + 1)
    assert r.status_code == 422
    assert r.json()["campos"] == ["permiso_difusion"]
    assert vendedor.leer(oferta)["visibilidad"] == "borrador"


def test_guardar_lo_mismo_conserva_el_permiso(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, _, version = lista_para_enviar(vendedor, encargada, "la-017")
    igual = vendedor.guardar(oferta, version, COMPLETO)
    assert igual["autorizacion"]["decision"] == "autorizada"


def test_con_faltantes_no_hay_ficha_ni_transicion(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta = vendedor.oferta("la-018")["id"]
    sin_precio = {k: v for k, v in COMPLETO.items() if k != "ofrecida_m2"}
    sin_precio["precio"] = {"modo": "pendiente"}
    borrador = vendedor.guardar(oferta, 1, sin_precio)

    previa = vendedor.previa(oferta, borrador["id"]).json()
    validador(contrato, "VistaPrevia").validate(previa)
    assert previa["faltantes"] == ["ofrecida_m2", "precio_pendiente"]
    assert "ficha" not in previa

    r = vendedor.decidir(oferta, borrador["id"], "enviar", 2)
    assert r.status_code == 422
    assert r.json()["campos"] == ["ofrecida_m2", "precio_pendiente"]
    assert vendedor.leer(oferta)["version"] == 2


def test_una_version_vieja_da_409(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-019")
    r = vendedor.decidir(oferta, borrador, "enviar", version - 1)
    assert r.status_code == 409
    assert r.json()["version_actual"] == version


def test_devolver_pide_motivo_y_deja_corregir(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-020")
    assert vendedor.decidir(oferta, borrador, "enviar", version).status_code == 200
    assert encargada.decidir(oferta, borrador, "rechazar", version + 1).status_code == 400
    blancos = encargada.decidir(oferta, borrador, "rechazar", version + 1, "   ")
    assert blancos.status_code == 400

    r = encargada.decidir(oferta, borrador, "rechazar", version + 1, "Falta la mensura")
    assert r.status_code == 200, r.text
    assert r.json()["visibilidad"] == "borrador"
    devuelta = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{borrador}").json()
    assert devuelta["estado"] == "rechazada"

    corregida = vendedor.guardar(oferta, version + 2, COMPLETO)
    assert corregida["id"] != borrador
    assert corregida["estado"] == "borrador"
    historial = encargada.pedir("GET", f"/ofertas/{oferta}/publicaciones").json()["items"]
    assert historial[0]["accion"] == "rechazar"
    assert historial[0]["motivo"] == "Falta la mensura"


def test_un_bloqueo_no_se_cambia_en_la_misma_revision(encargada: Sesion) -> None:
    oferta = encargada.oferta("la-021")["id"]
    borrador = encargada.guardar(oferta, 1, COMPLETO)
    bloqueo = PERMISO | {"decision": "bloqueada"}
    r = encargada.permiso(oferta, borrador["id"], 2, bloqueo)
    assert r.status_code == 200, r.text
    r = encargada.permiso(oferta, borrador["id"], 3)
    assert r.status_code == 422
    assert r.json()["campos"] == ["difusion_bloqueada"]


def test_el_permiso_no_admite_fecha_futura(encargada: Sesion) -> None:
    oferta = encargada.oferta("la-022")["id"]
    borrador = encargada.guardar(oferta, 1, COMPLETO)
    futura = (datetime.now(UTC) + timedelta(days=2)).isoformat()
    r = encargada.permiso(oferta, borrador["id"], 2, PERMISO | {"confirmada_en": futura})
    assert r.status_code == 422
    sin_zona = encargada.permiso(
        oferta, borrador["id"], 2, PERMISO | {"confirmada_en": "2026-12-27T15:00:00"}
    )
    assert sin_zona.status_code == 400


def test_relevo_del_borrador(vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-023")
    assert (
        vendedor.decidir(
            oferta, borrador, "reemplazar_borrador", version, "Me lo llevo"
        ).status_code
        == 403
    )

    clave = uuid4()
    r = encargada.decidir(
        oferta, borrador, "reemplazar_borrador", version, "Martín de licencia", clave
    )
    assert r.status_code == 200, r.text
    recibo = r.json()
    validador(contrato, "ReciboRelevo").validate(recibo)
    assert recibo["revision_reemplazada_id"] == borrador
    assert recibo["version_resultado"] == version + 1

    # Repetir la misma intención devuelve el mismo recibo, sin otro relevo.
    otra_vez = encargada.decidir(
        oferta, borrador, "reemplazar_borrador", version, "Martín de licencia", clave
    )
    assert otra_vez.json() == recibo

    # La conciliación devuelve la oferta, no la revisión reemplazada.
    conciliado = encargada.pedir("GET", f"/comandos/{clave}").json()
    assert conciliado["recurso_id"] == oferta
    assert conciliado["codigo"] == 200
    assert conciliado["version_resultado"] == version + 1

    sucesora = encargada.pedir(
        "GET", f"/ofertas/{oferta}/revisiones/{recibo['revision_trabajo_id']}"
    ).json()
    assert sucesora["estado"] == "borrador"
    assert sucesora["numero"] == 2
    assert sucesora["contenido"] == COMPLETO
    assert "autorizacion" not in sucesora
    vieja = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{borrador}").json()
    assert vieja["estado"] == "reemplazada"
    # El relevo no es una decisión editorial: no queda en el historial.
    assert encargada.pedir("GET", f"/ofertas/{oferta}/publicaciones").json()["items"] == []


def test_la_misma_clave_con_otra_intencion_da_409(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-024")
    clave = uuid4()
    assert vendedor.decidir(oferta, borrador, "enviar", version, clave=clave).status_code == 200
    repetido = vendedor.decidir(oferta, borrador, "enviar", version, clave=clave)
    assert repetido.status_code == 200
    assert repetido.json()["version"] == version + 1
    distinto = vendedor.decidir(oferta, borrador, "enviar", version + 1, clave=clave)
    assert distinto.status_code == 409


def test_el_colaborador_consulta_pero_no_envia(
    vendedor: Sesion, encargada: Sesion, colaborador: Sesion
) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-025")
    assert colaborador.previa(oferta, borrador).status_code == 200
    assert colaborador.pedir("GET", f"/ofertas/{oferta}/publicaciones").status_code == 200
    assert colaborador.decidir(oferta, borrador, "enviar", version).status_code == 403


def test_otra_agencia_no_ve_ni_decide(vendedor: Sesion, encargada: Sesion, otra: Sesion) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-026")
    assert otra.previa(oferta, borrador).status_code == 404
    assert otra.pedir("GET", f"/ofertas/{oferta}/publicaciones").status_code == 404
    assert otra.permiso(oferta, borrador, version).status_code == 404
    assert otra.decidir(oferta, borrador, "enviar", version).status_code == 404
    assert vendedor.leer(oferta)["version"] == version


def test_el_historial_se_pagina(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, borrador, version = lista_para_enviar(vendedor, encargada, "la-027")
    assert vendedor.decidir(oferta, borrador, "enviar", version).status_code == 200
    assert encargada.decidir(oferta, borrador, "aprobar", version + 1).status_code == 200
    primera = encargada.pedir("GET", f"/ofertas/{oferta}/publicaciones?limite=1").json()
    assert [e["accion"] for e in primera["items"]] == ["publicar"]
    ruta = f"/ofertas/{oferta}/publicaciones?limite=1&cursor={primera['siguiente']}"
    segunda = encargada.pedir("GET", ruta).json()
    assert [e["accion"] for e in segunda["items"]] == ["enviar"]
    assert "siguiente" not in segunda
