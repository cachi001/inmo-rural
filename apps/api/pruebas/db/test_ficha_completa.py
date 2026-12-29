"""La ficha pública completa y su enlace estable (C-16), con dos agencias y la base real."""

from collections.abc import Iterator
from typing import Any

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion
from sqlalchemy import Engine, text

import inmorural_api
from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos

pytestmark = pytest.mark.integracion

DATOS = {
    "uso_actual": "Agrícola",
    "acceso": "Camino rural",
    "agua": "Molino y tanque",
    "mejoras": "Alambrado perimetral",
}
CONTACTO = {"whatsapp": "261 555 0110", "correo": "consultas@ensayo.invalid"}
NUEVOS = DATOS.keys() | CONTACTO.keys()
PRIVADO = (-59.1332157, -37.321098)
ZONA = (-59.2, -37.4)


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


@pytest.fixture
def encargada(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[0].id, agencias[0].persona)


@pytest.fixture
def otra(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    """La encargada de la otra agencia."""
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


def contactar(administrador: Engine, agencia: Agencia, **datos: str | None) -> None:
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET whatsapp = :whatsapp, correo = :correo WHERE id = :id"),
            {"whatsapp": None, "correo": None} | datos | {"id": agencia.id},
        )


def publicar(
    sesion: Sesion, oferta: str, version: int, edicion: dict[str, Any], lugar: bool = False
) -> int:
    """Guarda, autoriza, envía y aprueba. Devuelve la versión de la oferta publicada."""
    borrador = sesion.guardar(oferta, version, edicion)
    revision, v = borrador["id"], borrador["version_oferta"]
    if lugar:
        cuerpo = {
            "precision": "zona",
            "punto_privado": {"type": "Point", "coordinates": list(PRIVADO)},
            "punto_publico": {"type": "Point", "coordinates": list(ZONA)},
            "confirmar_entrada": False,
            "permitir_llegada": False,
        }
        r = sesion.pedir("PUT", f"/ofertas/{oferta}/revisiones/{revision}/lugar", cuerpo, version=v)
        assert r.status_code == 200, r.text
        v = sesion.leer(oferta)["version"]
    assert sesion.permiso(oferta, revision, v).status_code == 200
    v = sesion.leer(oferta)["version"]
    assert sesion.decidir(oferta, revision, "enviar", v).status_code == 200
    r = sesion.decidir(oferta, revision, "aprobar", v + 1)
    assert r.status_code == 200, r.text
    return int(r.json()["version"])


def publicada(sesion: Sesion, referencia: str, **extras: Any) -> tuple[str, int]:  # noqa: ANN401
    lugar = extras.pop("lugar", False)
    oferta = sesion.oferta(referencia)["id"]
    return oferta, publicar(sesion, oferta, 1, COMPLETO | extras, lugar)


def ficha(cliente: TestClient, agencia: Agencia, referencia: str) -> Any:  # noqa: ANN401
    return cliente.get(f"/api/v1/publico/ensayo-{agencia.id.hex[:12]}/ofertas/{referencia}")


def test_la_ficha_lleva_los_datos_y_el_contacto(
    encargada: Sesion,
    agencias: DosAgencias,
    cliente: TestClient,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    contactar(administrador, agencias[0], **CONTACTO)
    oferta, _ = publicada(encargada, "fc-1", lugar=True, **DATOS)
    r = ficha(cliente, agencias[0], "fc-1")
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "VistaPublica").validate(r.json())
    cuerpo = r.json()
    assert {k: cuerpo[k] for k in NUEVOS} == DATOS | CONTACTO
    # De la ubicación sale solo la zona aprobada.
    assert cuerpo["ubicacion"] == {
        "precision": "zona",
        "punto": {"type": "Point", "coordinates": list(ZONA)},
    }
    for coordenada in PRIVADO:
        assert str(coordenada)[:8] not in r.text
    # La vista previa muestra lo mismo que se publicó.
    revision = encargada.leer(oferta)["revision_publica_id"]
    previa = encargada.previa(oferta, revision)
    assert previa.status_code == 200, previa.text
    assert previa.json()["ficha"] == cuerpo


def test_lo_que_falta_no_sale(
    encargada: Sesion, agencias: DosAgencias, cliente: TestClient, administrador: Engine
) -> None:
    contactar(administrador, agencias[0])
    publicada(encargada, "fc-2")
    cuerpo = ficha(cliente, agencias[0], "fc-2").json()
    assert cuerpo["contacto"] == "canal"
    assert not (NUEVOS | {"ubicacion"}) & cuerpo.keys()


def test_un_cambio_sin_aprobar_no_se_ve(
    encargada: Sesion, agencias: DosAgencias, cliente: TestClient
) -> None:
    oferta, version = publicada(encargada, "fc-3", **DATOS)
    encargada.guardar(oferta, version, COMPLETO | DATOS | {"agua": "Sin agua"})
    assert ficha(cliente, agencias[0], "fc-3").json()["agua"] == DATOS["agua"]


def test_cada_agencia_con_su_contacto_y_suspendida_nada(
    encargada: Sesion,
    otra: Sesion,
    agencias: DosAgencias,
    cliente: TestClient,
    administrador: Engine,
) -> None:
    contactar(administrador, agencias[0], whatsapp="261 555 0111", correo="una@ensayo.invalid")
    contactar(administrador, agencias[1], whatsapp="351 555 0222", correo="otra@ensayo.invalid")
    # La misma referencia en las dos.
    publicada(encargada, "fc-4", agua="Molino")
    publicada(otra, "fc-4", agua="Arroyo")
    una, dos = (ficha(cliente, a, "fc-4").json() for a in agencias)
    assert (una["whatsapp"], una["correo"], una["agua"]) == (
        "261 555 0111",
        "una@ensayo.invalid",
        "Molino",
    )
    assert (dos["whatsapp"], dos["correo"], dos["agua"]) == (
        "351 555 0222",
        "otra@ensayo.invalid",
        "Arroyo",
    )

    estado = text("UPDATE agencia SET estado = :e, motivo_estado = :m WHERE id = :id")
    with administrador.begin() as conexion:
        conexion.execute(estado, {"e": "suspendida", "m": "Ensayo", "id": agencias[1].id})
    assert ficha(cliente, agencias[1], "fc-4").status_code == 404
    assert ficha(cliente, agencias[0], "fc-4").status_code == 200


def test_el_mismo_enlace_acompana_a_la_oferta(
    encargada: Sesion, agencias: DosAgencias, cliente: TestClient, contrato: dict[str, Any]
) -> None:
    """El QR lleva esta dirección: no cambia al reservar, liberar, vender ni volver a ofrecer."""
    oferta, version = publicada(encargada, "fc-5", **DATOS)
    antes = ficha(cliente, agencias[0], "fc-5").json()

    def aviso(estado: str) -> None:
        r = ficha(cliente, agencias[0], "fc-5")
        assert r.status_code == 200, r.text
        validador(contrato, "Antecedente").validate(r.json())
        assert r.json()["estado"] == estado
        assert r.json().keys() == {"referencia", "estado", "mensaje"}

    r = encargada.pedir(
        "POST", f"/ofertas/{oferta}/reservas", {"confirmado": True}, version=version
    )
    assert r.status_code == 200, r.text
    aviso("reservada")

    ruta = f"/ofertas/{oferta}/reservas/{r.json()['id']}/liberacion"
    r = encargada.pedir("POST", ruta, {"motivo": "Se arrepintió"}, version=version + 1)
    assert r.status_code == 200, r.text
    assert ficha(cliente, agencias[0], "fc-5").json() == antes

    cierre = {"tipo": "venta", "fecha": "2026-12-27T15:00:00Z"}
    r = encargada.pedir("POST", f"/ofertas/{oferta}/cierres", cierre, version=version + 2)
    assert r.status_code == 200, r.text
    aviso("vendida")

    nueva = {"referencia": "fc-5-bis", "operacion": "venta"}
    v = encargada.leer(oferta)["version"]
    r = encargada.pedir("POST", f"/ofertas/{oferta}/reofertas", nueva, version=v)
    assert r.status_code in (200, 201), r.text
    aviso("vendida")
    assert "fc-5-bis" not in ficha(cliente, agencias[0], "fc-5").text


def test_la_funcion_solo_alcanza_lo_publico(administrador: Engine) -> None:
    """Ni la entrada, ni el punto privado, ni lo que la inmobiliaria no muestra."""
    permitidas = text(
        "SELECT attname FROM pg_attribute WHERE attrelid = CAST(:t AS regclass) AND attnum > 0"
        " AND NOT attisdropped"
        " AND has_column_privilege('inmorural_funciones', attrelid, attnum, 'SELECT')"
    )
    with administrador.connect() as conexion:
        dueño, segura = conexion.execute(
            text(
                "SELECT proowner::regrole::text, prosecdef FROM pg_proc"
                " WHERE proname = 'ficha_publica_completa'"
            )
        ).one()
        assert (dueño, segura) == ("inmorural_funciones", True)
        agencia = set(conexion.scalars(permitidas, {"t": "agencia"}))
        assert agencia == {"id", "slug", "estado", "nombre", "contacto", "whatsapp", "correo"}
        revision = set(conexion.scalars(permitidas, {"t": "revision"}))
        assert revision >= DATOS.keys()
        assert not revision & {"pendientes", "motivo", "autor_id"}
        quienes = set(
            conexion.scalars(
                text(
                    "SELECT rolname FROM pg_roles WHERE rolname LIKE 'inmorural\\_%'"
                    " AND has_function_privilege(rolname,"
                    " 'ficha_publica_completa(text, text)', 'EXECUTE')"
                )
            )
        )
        assert quienes == {"inmorural_api", "inmorural_funciones"}
