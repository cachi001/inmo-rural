"""Aceptación de C-18a: un enlace o QR viejo nunca muestra algo dado de baja (PR40, PR03, PR04,
PR08 y PR11).

Con dos agencias que usan la misma referencia y la base real. El QR lleva la dirección que informa
la ficha (`url`): acá se lee esa misma, guardada antes del cambio.
"""

from collections.abc import Iterator
from typing import Any
from urllib.parse import urlsplit

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion
from sqlalchemy import Engine, text

import inmorural_api
from comparacion import validador
from ensayo import DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos

pytestmark = pytest.mark.integracion

REFERENCIA = "la-misma"
MOTIVO = "Lo pidió el propietario"


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def cliente(app: FastAPI, firmante: Firmante) -> Iterator[TestClient]:
    app.state.clerk = firmante.configuracion()
    yield TestClient(app)


def hecho(r: Any) -> dict[str, Any]:  # noqa: ANN401
    assert r.status_code in (200, 201), r.text
    return dict(r.json())


class Enlace:
    """Una oferta publicada y la dirección que ya se repartió."""

    def __init__(self, sesion: Sesion, titulo: str) -> None:
        self.sesion = sesion
        self.titulo = titulo
        self.oferta = str(sesion.oferta(REFERENCIA)["id"])
        self.aprobar(self.enviar(titulo))
        slug = f"ensayo-{sesion.agencia.hex[:12]}"
        ficha = hecho(sesion.cliente.get(f"/api/v1/publico/{slug}/ofertas/{REFERENCIA}"))
        # La dirección impresa: /agencia/referencia.
        self.impresa = urlsplit(ficha["url"]).path
        assert self.impresa == f"/{slug}/{REFERENCIA}"

    @property
    def version(self) -> int:
        return int(self.sesion.leer(self.oferta)["version"])

    def enviar(self, titulo: str, importe: str = "7800.00") -> str:
        precio = COMPLETO["precio"] | {"importe": importe}
        edicion = COMPLETO | {"titulo": titulo, "precio": precio}
        revision = str(self.sesion.guardar(self.oferta, self.version, edicion)["id"])
        hecho(self.sesion.permiso(self.oferta, revision, self.version))
        hecho(self.sesion.decidir(self.oferta, revision, "enviar", self.version))
        return revision

    def aprobar(self, revision: str) -> None:
        hecho(self.sesion.decidir(self.oferta, revision, "aprobar", self.version))

    def pedir(self, ruta: str, **cuerpo: Any) -> dict[str, Any]:  # noqa: ANN401
        return hecho(
            self.sesion.pedir(
                "POST", f"/ofertas/{self.oferta}/{ruta}", cuerpo, version=self.version
            )
        )

    def visibilidad(self, accion: str) -> None:
        self.pedir("visibilidad", accion=accion, motivo=MOTIVO)

    def cerrar(self) -> None:
        self.pedir("cierres", tipo="venta", fecha="2026-12-27T15:00:00Z")

    def abrir(self) -> Any:  # noqa: ANN401
        _, slug, referencia = self.impresa.split("/")
        r = self.sesion.cliente.get(
            f"/api/v1/publico/{slug}/ofertas/{referencia}", follow_redirects=False
        )
        if r.status_code == 200:
            assert r.headers["cache-control"] == "no-store"
        return r


@pytest.fixture
def enlaces(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias
) -> tuple[Enlace, Enlace]:
    a, b = (Sesion(cliente, firmante, x.id, x.persona) for x in agencias)
    return Enlace(a, "Campo de la primera"), Enlace(b, "Campo de la segunda")


def sin_datos(r: Any, enlace: Enlace) -> None:  # noqa: ANN401
    """Ni la ficha, ni el motivo, ni a quién pertenece."""
    for dato in (enlace.titulo, COMPLETO["zona"], "7800", MOTIVO, "Ensayo", "canal"):
        assert dato not in r.text


def aviso(r: Any, estado: str, enlace: Enlace, contrato: dict[str, Any]) -> None:  # noqa: ANN401
    assert r.status_code == 200, r.text
    validador(contrato, "Antecedente").validate(r.json())
    assert r.json().keys() == {"referencia", "estado", "mensaje"}
    assert (r.json()["referencia"], r.json()["estado"]) == (REFERENCIA, estado)
    sin_datos(r, enlace)


def comparable(r: Any) -> dict[str, Any]:  # noqa: ANN401
    """La respuesta sin su identificador, que cambia en cada pedido."""
    return {**r.json(), "trace_id": "", "estado_http": r.status_code}


# PR40: la misma referencia en dos agencias -----------------------------------------------


def test_retirar_en_una_no_toca_la_otra(enlaces: tuple[Enlace, Enlace]) -> None:
    a, b = enlaces
    antes = b.abrir().json()
    assert antes["titulo"] == b.titulo
    a.visibilidad("retirar")
    r = a.abrir()
    assert r.status_code == 410
    sin_datos(r, a)
    assert b.abrir().json() == antes


def test_oculta_no_se_distingue_de_una_que_no_existe(enlaces: tuple[Enlace, Enlace]) -> None:
    a, b = enlaces
    antes = b.abrir().json()
    slug = a.impresa.split("/")[1]
    inexistente = a.sesion.cliente.get(f"/api/v1/publico/{slug}/ofertas/no-existe")
    assert inexistente.status_code == 404
    for accion in ("ocultar", "proteger_ubicacion"):
        a.visibilidad(accion)
        assert comparable(a.abrir()) == comparable(inexistente)
    assert b.abrir().json() == antes


@pytest.mark.parametrize("fin", ["cerrar", "ocultar", "retirar"])
def test_reservada_y_lo_que_sigue(
    fin: str, enlaces: tuple[Enlace, Enlace], contrato: dict[str, Any]
) -> None:
    a, b = enlaces
    antes = b.abrir().json()
    reserva = a.pedir("reservas", confirmado=True)["id"]
    aviso(a.abrir(), "reservada", a, contrato)
    if fin == "cerrar":
        a.cerrar()
        aviso(a.abrir(), "vendida", a, contrato)
    elif fin == "ocultar":
        a.visibilidad("ocultar")
        assert a.abrir().status_code == 404
    else:
        a.pedir(f"reservas/{reserva}/liberacion", motivo=MOTIVO)
        a.visibilidad("retirar")
        assert a.abrir().status_code == 410
    assert b.abrir().json() == antes


@pytest.mark.parametrize("retirada", [False, True])
def test_volver_a_ofrecer_no_revive_el_enlace(
    retirada: bool, enlaces: tuple[Enlace, Enlace], contrato: dict[str, Any]
) -> None:
    """La oferta nueva tiene su propio enlace. El viejo no la muestra, no la nombra ni redirige."""
    a, b = enlaces
    antes = b.abrir().json()
    a.cerrar()
    nueva = a.pedir("reofertas", referencia="la-nueva", operacion="venta")
    if retirada:
        a.visibilidad("retirar")

    vieja, a.oferta = a.oferta, str(nueva["id"])
    a.aprobar(a.enviar("Campo otra vez en venta"))
    slug = a.impresa.split("/")[1]
    publicada = hecho(a.sesion.cliente.get(f"/api/v1/publico/{slug}/ofertas/la-nueva"))
    assert publicada["titulo"] == "Campo otra vez en venta"

    r = a.abrir()
    if retirada:
        assert r.status_code == 410
        sin_datos(r, a)
    else:
        aviso(r, "vendida", a, contrato)
    assert "location" not in r.headers
    for dato in ("la-nueva", "otra vez", a.oferta, vieja):
        assert dato not in r.text
    assert b.abrir().json() == antes


# PR03 y PR04: qué revisión se ve ---------------------------------------------------------


def test_un_cambio_rechazado_conserva_lo_publicado(enlaces: tuple[Enlace, Enlace]) -> None:
    a, _ = enlaces
    antes = a.abrir().json()
    revision = a.enviar("Con otro precio", importe="9100.00")
    assert a.abrir().json() == antes
    hecho(a.sesion.decidir(a.oferta, revision, "rechazar", a.version, MOTIVO))
    assert a.abrir().json() == antes


@pytest.mark.parametrize("accion", ["ocultar", "proteger_ubicacion"])
def test_aprobar_una_oculta_no_abre_el_enlace(accion: str, enlaces: tuple[Enlace, Enlace]) -> None:
    a, _ = enlaces
    revision = a.enviar("Revisión nueva")
    a.visibilidad(accion)
    a.aprobar(revision)
    r = a.abrir()
    assert r.status_code == 404
    assert "Revisión nueva" not in r.text
    if accion == "ocultar":
        a.visibilidad("mostrar")
        assert a.abrir().json()["titulo"] == "Revisión nueva"


def test_suspender_corta_todos_los_enlaces_de_una_sola(
    enlaces: tuple[Enlace, Enlace], administrador: Engine
) -> None:
    """También el de una retirada: de una agencia suspendida no se confirma nada."""
    a, b = enlaces
    antes = b.abrir().json()
    a.visibilidad("retirar")
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'suspendida', motivo_estado = 'Baja' WHERE id = :a"),
            {"a": a.sesion.agencia},
        )
    assert a.abrir().status_code == 404
    assert b.abrir().json() == antes


# PR11: un total que no se puede escribir --------------------------------------------------


def test_un_total_fuera_de_rango_no_se_entrega(
    enlaces: tuple[Enlace, Enlace], administrador: Engine
) -> None:
    """Hoy no se aprueba una así: es un dato heredado, cargado directo en la base."""
    a, b = enlaces
    antes = b.abrir().json()
    revision = a.sesion.leer(a.oferta)["revision_publica_id"]
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE revision SET importe = 9999999999999999.99 WHERE id = :r"),
            {"r": revision},
        )
    r = a.abrir()
    assert r.status_code == 404
    sin_datos(r, a)
    assert b.abrir().json() == antes


# PR08: si no se puede comprobar, no se muestra -------------------------------------------


def test_sin_base_no_se_muestra_nada(cliente_sin_base: TestClient) -> None:
    r = cliente_sin_base.get("/api/v1/publico/ensayo/ofertas/la-misma")
    assert r.status_code == 503
    assert r.json()["code"] == "no_disponible"
    assert "la-misma" not in r.text
