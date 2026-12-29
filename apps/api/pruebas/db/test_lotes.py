"""Aceptación de C-15: contorno, fracción de un lote y lotes de un loteo.

Con dos agencias y la base real. Los puntos son inventados.
"""

import io
import json
import logging
from collections.abc import Iterator
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion, sumar
from sqlalchemy import Engine, text
from sqlalchemy.exc import DBAPIError

import inmorural_api
from comparacion import validador
from ensayo import DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos
from inmorural_api.telemetria import TrazarPedidos

pytestmark = pytest.mark.integracion

Anillo = list[list[float]]
X, Y = -59.137654, -37.321098
LUGAR: dict[str, Any] = {
    "precision": "zona",
    "punto_privado": {"type": "Point", "coordinates": [X, Y]},
    "punto_publico": {"type": "Point", "coordinates": [-59.201234, -37.301234]},
    "entrada": {"type": "Point", "coordinates": [-59.142345, -37.328765]},
    "permitir_llegada": False,
    "confirmar_entrada": False,
}
LOTE = COMPLETO | {"titulo": "Lote 7", "ofrecida_m2": "600.0000"}
# Lo que no puede aparecer fuera del equipo.
SECRETOS = ("59.137", "37.321", "59.136", "37.320")


def cuadrado(x: float = X, y: float = Y, lado: float = 0.001) -> Anillo:
    """Unos 88 por 111 metros con el lado por defecto."""
    return [[x, y], [x + lado, y], [x + lado, y + lado], [x, y + lado], [x, y]]


def contorno(*partes: Anillo) -> dict[str, Any]:
    return {"type": "MultiPolygon", "coordinates": [[parte] for parte in partes or (cuadrado(),)]}


def parcela(confirmar: bool = False, *partes: Anillo) -> dict[str, Any]:
    return {"contorno": contorno(*partes), "fuente": "manual", "confirmar_fraccion": confirmar}


SOLO_CONFIRMAR = {"confirmar_fraccion": True}


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    aplicacion.add_middleware(TrazarPedidos)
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
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


@pytest.fixture(params=["vendedor", "colaborador"])
def proponente(
    request: pytest.FixtureRequest,
    cliente: TestClient,
    firmante: Firmante,
    agencias: DosAgencias,
    administrador: Engine,
) -> Sesion:
    agencia = agencias[0]
    return Sesion(cliente, firmante, agencia.id, sumar(administrador, agencia, request.param))


def ruta(oferta: str, revision: str, final: str) -> str:
    return f"/ofertas/{oferta}/revisiones/{revision}/{final}"


def leer(sesion: Sesion, oferta: str, revision: str) -> Any:  # noqa: ANN401
    return sesion.pedir("GET", ruta(oferta, revision, "ubicacion"))


def delimitar(
    sesion: Sesion,
    oferta: str,
    revision: str,
    version: int,
    cuerpo: dict[str, Any],
    clave: UUID | None = None,
) -> Any:  # noqa: ANN401
    return sesion.pedir("PUT", ruta(oferta, revision, "parcela"), cuerpo, clave, version)


def ubicado(
    sesion: Sesion, referencia: str = "lote-7", tipo: str = "lote", oferta: str | None = None
) -> tuple[str, str, int]:
    """Un borrador completo con su lugar guardado."""
    oferta = oferta or sesion.oferta(referencia, tipo)["id"]
    guardado = sesion.guardar(oferta, 1, LOTE)
    r = sesion.pedir("PUT", ruta(oferta, guardado["id"], "lugar"), LUGAR, version=2)
    assert r.status_code == 200, r.text
    return oferta, guardado["id"], 3


def confirmado(sesion: Sesion, cuerpo: dict[str, Any] | None = None) -> tuple[str, str, int]:
    oferta, revision, version = ubicado(sesion)
    r = delimitar(sesion, oferta, revision, version, cuerpo or parcela(True))
    assert r.status_code == 200, r.text
    return oferta, revision, version + 1


def publicar(encargada: Sesion, oferta: str, revision: str, version: int) -> int:
    assert encargada.permiso(oferta, revision, version).status_code == 200
    assert encargada.decidir(oferta, revision, "enviar", version + 1).status_code == 200
    r = encargada.decidir(oferta, revision, "aprobar", version + 2)
    assert r.status_code == 200, r.text
    return version + 3


def confirmada(sesion: Sesion, oferta: str, revision: str) -> bool:
    return bool(leer(sesion, oferta, revision).json().get("parcela", {}).get("confirmar_fraccion"))


def rechazo(r: Any, codigo: str) -> None:  # noqa: ANN401
    assert r.status_code == 422, r.text
    assert r.json()["campos"] == [codigo]
    sin_secretos(r.text)


def sin_secretos(contenido: str) -> None:
    for cifra in SECRETOS:
        assert cifra not in contenido


# Guardar y publicar ---------------------------------------------------------------------


def test_guardar_y_consultar(encargada: Sesion, contrato: dict[str, Any]) -> None:
    oferta, revision, version = ubicado(encargada)
    assert "parcela" not in leer(encargada, oferta, revision).json()
    r = delimitar(encargada, oferta, revision, version, parcela())
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Ubicacion").validate(r.json())
    leida = r.json()
    assert leida["version_oferta"] == version + 1
    assert leida["parcela"]["fuente"] == "manual"
    assert leida["parcela"]["confirmar_fraccion"] is False
    assert 9_000 < float(leida["area_calculada_m2"]) < 10_500
    # El contorno no mueve el punto, la zona ni la entrada, ni toca la superficie ofrecida.
    assert leida["lugar"] == LUGAR
    r = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}")
    assert r.json()["contenido"]["ofrecida_m2"] == "600.0000"
    assert leer(encargada, oferta, revision).json() == leida

    # Guardar otra vez el lugar conserva el contorno, y mandar una parcela vacía lo quita.
    r = encargada.pedir("PUT", ruta(oferta, revision, "lugar"), LUGAR, version=version + 1)
    assert r.json()["parcela"] == leida["parcela"]
    r = delimitar(encargada, oferta, revision, version + 2, {"confirmar_fraccion": False})
    assert r.status_code == 200, r.text
    assert "parcela" not in r.json()
    assert "area_calculada_m2" not in r.json()


@pytest.mark.parametrize("cuerpo", [parcela(True), SOLO_CONFIRMAR])
def test_un_lote_se_publica_solo_con_la_fraccion_confirmada(
    cliente: TestClient, encargada: Sesion, contrato: dict[str, Any], cuerpo: dict[str, Any]
) -> None:
    oferta, revision, version = ubicado(encargada)
    assert encargada.previa(oferta, revision).json()["faltantes"] == ["fraccion_confirmada"]
    rechazo(encargada.decidir(oferta, revision, "enviar", version), "fraccion_confirmada")

    # Un contorno sin confirmar no alcanza.
    r = delimitar(encargada, oferta, revision, version, parcela())
    assert r.status_code == 200, r.text
    rechazo(encargada.decidir(oferta, revision, "enviar", version + 1), "fraccion_confirmada")

    r = delimitar(encargada, oferta, revision, version + 1, cuerpo)
    assert r.status_code == 200, r.text
    validador(contrato, "Ubicacion").validate(r.json())
    assert r.json()["parcela"]["confirmar_fraccion"] is True
    previa = encargada.previa(oferta, revision)
    assert previa.json()["faltantes"] == []
    sin_secretos(previa.text)
    publicar(encargada, oferta, revision, version + 2)
    slug = f"ensayo-{encargada.agencia.hex[:12]}"
    publica = cliente.get(f"/api/v1/publico/{slug}/ofertas/lote-7")
    assert publica.status_code == 200, publica.text
    validador(contrato, "Ficha").validate(publica.json())
    assert publica.json()["tipo"] == "lote"
    assert "parcela" not in publica.text and "contorno" not in publica.text
    sin_secretos(publica.text)


def test_aprobar_vuelve_a_comprobar_la_fraccion(encargada: Sesion, administrador: Engine) -> None:
    oferta, revision, version = confirmado(encargada)
    assert encargada.permiso(oferta, revision, version).status_code == 200
    assert encargada.decidir(oferta, revision, "enviar", version + 1).status_code == 200
    with administrador.begin() as conexion:
        conexion.execute(text("SET LOCAL session_replication_role = replica"))
        conexion.execute(
            text(
                "UPDATE ubicacion SET fraccion_confirmada = false, validado_por = NULL"
                " WHERE revision_id = :r"
            ),
            {"r": revision},
        )
    rechazo(encargada.decidir(oferta, revision, "aprobar", version + 2), "fraccion_confirmada")


def test_un_campo_lleva_contorno_pero_no_fraccion(encargada: Sesion) -> None:
    oferta, revision, version = ubicado(encargada, "campo-9", "campo")
    rechazo(delimitar(encargada, oferta, revision, version, parcela(True)), "fraccion_solo_lote")
    r = delimitar(encargada, oferta, revision, version, parcela())
    assert r.status_code == 200, r.text
    assert encargada.previa(oferta, revision).json()["faltantes"] == []


def test_hace_falta_el_lugar(encargada: Sesion) -> None:
    oferta = encargada.oferta("lote-7", "lote")["id"]
    revision = encargada.guardar(oferta, 1, LOTE)["id"]
    rechazo(delimitar(encargada, oferta, revision, 2, SOLO_CONFIRMAR), "lugar_previo")
    assert encargada.leer(oferta)["version"] == 2


# Quién confirma y qué lo anula ----------------------------------------------------------


def test_solo_el_encargado_confirma(proponente: Sesion, encargada: Sesion) -> None:
    oferta, revision, version = ubicado(proponente)
    assert delimitar(proponente, oferta, revision, version, parcela(True)).status_code == 403
    assert delimitar(proponente, oferta, revision, version, SOLO_CONFIRMAR).status_code == 403
    r = delimitar(proponente, oferta, revision, version, parcela())
    assert r.status_code == 200, r.text
    # El encargado confirma lo que leyó, tal cual.
    leido = r.json()["parcela"] | {"confirmar_fraccion": True}
    r = delimitar(encargada, oferta, revision, version + 1, leido)
    assert r.json()["parcela"] == leido
    # Reenviar el mismo contorno sin poder confirmar no quita la confirmación.
    igual = leido | {"confirmar_fraccion": False}
    r = delimitar(proponente, oferta, revision, version + 2, igual)
    assert r.json()["parcela"] == leido
    # Otro contorno sí, y también quitarlo.
    r = delimitar(proponente, oferta, revision, version + 3, parcela(False, cuadrado(lado=0.002)))
    assert r.json()["parcela"]["confirmar_fraccion"] is False


def test_quitar_el_contorno_anula_la_confirmacion(proponente: Sesion, encargada: Sesion) -> None:
    oferta, revision, version = confirmado(encargada)
    r = delimitar(proponente, oferta, revision, version, {"confirmar_fraccion": False})
    assert r.status_code == 200, r.text
    assert "parcela" not in r.json()


def test_confirmar_de_nuevo_conserva_quien_lo_hizo(
    encargada: Sesion,
    cliente: TestClient,
    firmante: Firmante,
    agencias: DosAgencias,
    administrador: Engine,
) -> None:
    oferta, revision, version = confirmado(encargada)
    persona = sumar(administrador, agencias[0], "encargado")
    segunda = Sesion(cliente, firmante, encargada.agencia, persona)
    quien = text(
        "SELECT m.persona_id FROM ubicacion u JOIN membresia m"
        " ON m.agencia_id = u.agencia_id AND m.id = u.validado_por WHERE u.revision_id = :r"
    )

    def validador_actual() -> object:
        with administrador.connect() as conexion:
            return conexion.scalar(quien, {"r": revision})

    leido = leer(segunda, oferta, revision).json()["parcela"]
    assert delimitar(segunda, oferta, revision, version, leido).status_code == 200
    assert validador_actual() == encargada.persona
    otro = parcela(True, cuadrado(lado=0.002))
    assert delimitar(segunda, oferta, revision, version + 1, otro).status_code == 200
    assert validador_actual() == persona
    # El encargado puede quitarla.
    quitar = otro | {"confirmar_fraccion": False}
    assert delimitar(segunda, oferta, revision, version + 2, quitar).status_code == 200
    assert validador_actual() is None


def test_otra_superficie_anula_la_confirmacion(encargada: Sesion) -> None:
    oferta, revision, version = confirmado(encargada)
    encargada.guardar(oferta, version, LOTE | {"titulo": "Lote siete"})
    assert confirmada(encargada, oferta, revision)
    encargada.guardar(oferta, version + 1, LOTE | {"ofrecida_m2": "650.0000"})
    assert not confirmada(encargada, oferta, revision)
    assert "contorno" in leer(encargada, oferta, revision).json()["parcela"]
    assert encargada.previa(oferta, revision).json()["faltantes"] == ["fraccion_confirmada"]


@pytest.mark.parametrize(
    "cuerpo", [parcela(True, cuadrado(lado=0.002)), parcela(False), SOLO_CONFIRMAR]
)
def test_otro_contorno_o_confirmacion_invalida_la_difusion(
    encargada: Sesion, cuerpo: dict[str, Any]
) -> None:
    oferta, revision, version = confirmado(encargada)
    assert encargada.permiso(oferta, revision, version).status_code == 200

    def permiso() -> bool:
        r = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}")
        return "autorizacion" in r.json()

    leido = leer(encargada, oferta, revision).json()["parcela"]
    assert delimitar(encargada, oferta, revision, version + 1, leido).status_code == 200
    assert permiso()
    assert delimitar(encargada, oferta, revision, version + 2, cuerpo).status_code == 200
    assert not permiso()


def test_la_siguiente_revision_copia_el_contorno_sin_confirmar(encargada: Sesion) -> None:
    oferta, revision, version = confirmado(encargada)
    antes = leer(encargada, oferta, revision).json()
    version = publicar(encargada, oferta, revision, version)
    siguiente = encargada.guardar(oferta, version, LOTE | {"titulo": "Otro nombre"})
    copiada = leer(encargada, oferta, siguiente["id"]).json()
    assert copiada["parcela"] == antes["parcela"] | {"confirmar_fraccion": False}
    assert copiada["area_calculada_m2"] == antes["area_calculada_m2"]
    # Lo publicado no cambió.
    assert confirmada(encargada, oferta, revision)


# El dibujo ------------------------------------------------------------------------------


def test_lo_repetido_o_superpuesto_no_suma_dos_veces(encargada: Sesion) -> None:
    oferta, revision, version = ubicado(encargada)

    def area(*partes: Anillo) -> float:
        nonlocal version
        r = delimitar(encargada, oferta, revision, version, parcela(False, *partes))
        assert r.status_code == 200, r.text
        version += 1
        return float(r.json()["area_calculada_m2"])

    una = area(cuadrado())
    assert area(cuadrado(), cuadrado()) == pytest.approx(una, rel=1e-6)
    encimadas = area(cuadrado(), cuadrado(x=X + 0.0005))
    assert encimadas == pytest.approx(una * 1.5, rel=1e-3)
    separadas = area(cuadrado(), cuadrado(x=X + 0.01))
    assert separadas == pytest.approx(una * 2, rel=1e-3)


MONO: Anillo = [[X, Y], [X + 0.001, Y + 0.001], [X + 0.001, Y], [X, Y + 0.001], [X, Y]]
LINEA: Anillo = [[X, Y], [X + 0.001, Y], [X + 0.002, Y], [X, Y]]
MUCHOS: Anillo = [[X, Y], *([X + 0.001, Y + i / 1e7] for i in range(5000)), [X, Y]]


@pytest.mark.parametrize(
    ("anillo", "codigo"),
    [
        (MONO, "contorno_invalido"),
        (LINEA, "contorno_invalido"),
        (cuadrado(lado=0.000001), "contorno_invalido"),
        (cuadrado(lado=20), "contorno_extenso"),
        (MUCHOS, "contorno_extenso"),
    ],
)
def test_un_dibujo_que_no_sirve_da_422(encargada: Sesion, anillo: Anillo, codigo: str) -> None:
    oferta, revision, version = ubicado(encargada)
    rechazo(delimitar(encargada, oferta, revision, version, parcela(False, anillo)), codigo)
    assert encargada.leer(oferta)["version"] == version


@pytest.mark.parametrize(
    "cuerpo",
    [
        {},
        {"confirmar_fraccion": None},
        {"confirmar_fraccion": "true"},
        {"confirmar_fraccion": False, "fuente": "manual"},
        {"confirmar_fraccion": False, "contorno": contorno()},
        parcela() | {"fuente": "plano"},
        parcela() | {"area": "600.0000"},
        parcela() | {"contorno": {"type": "Polygon", "coordinates": [cuadrado()]}},
        parcela() | {"contorno": {"type": "MultiPolygon", "coordinates": []}},
        parcela(False, cuadrado()[:3]),
        parcela(False, cuadrado()[:4]),  # sin cerrar
        parcela(False, [[1200, 340], [1300, 340], [1300, 440], [1200, 340]]),  # píxeles
    ],
)
def test_un_cuerpo_invalido_da_400(encargada: Sesion, cuerpo: dict[str, Any]) -> None:
    oferta, revision, version = ubicado(encargada)
    r = delimitar(encargada, oferta, revision, version, cuerpo)
    assert r.status_code == 400, r.text
    sin_secretos(r.text)


# Loteo ----------------------------------------------------------------------------------


def test_reservar_un_lote_no_cambia_el_otro(encargada: Sesion) -> None:
    r = encargada.pedir(
        "POST", "/inmuebles", {"codigo": "loteo-1", "tipo": "loteo", "fuente": "Panel"}
    )
    loteo = r.json()["id"]
    ofertas = []
    for numero in ("7", "8"):
        alta = {
            "codigo": f"lote-{numero}",
            "tipo": "lote",
            "fuente": "Panel",
            "conjunto_id": loteo,
            "numero_lote": numero,
        }
        bien = encargada.pedir("POST", "/inmuebles", alta)
        assert bien.status_code == 201, bien.text
        pedido = {
            "inmueble_id": bien.json()["id"],
            "referencia": f"lote-{numero}",
            "operacion": "venta",
        }
        oferta = encargada.pedir("POST", "/ofertas", pedido).json()["id"]
        _, revision, version = ubicado(encargada, oferta=oferta)
        r = delimitar(encargada, oferta, revision, version, SOLO_CONFIRMAR)
        assert r.status_code == 200, r.text
        publicar(encargada, oferta, revision, version + 1)
        ofertas.append(oferta)
    siete, ocho = ofertas
    antes = encargada.leer(ocho)
    r = encargada.pedir(
        "POST",
        f"/ofertas/{siete}/reservas",
        {"confirmado": True},
        version=encargada.leer(siete)["version"],
    )
    assert r.status_code == 200, r.text
    assert encargada.leer(siete)["disponibilidad"] == "reservada"
    assert encargada.leer(ocho) == antes
    # La cartera dice a qué loteo pertenece cada lote; lo demás no lo trae.
    listadas = encargada.pedir("GET", "/ofertas").json()["items"]
    pertenece = {
        o["referencia"]: (o["resumen"].get("loteo"), o["resumen"].get("numero_lote"))
        for o in listadas
    }
    assert pertenece == {
        "lote-7": ("loteo-1", "7"),
        "lote-8": ("loteo-1", "8"),
        "campo-1": (None, None),
    }
    # El loteo no se ofrece.
    pedido = {"inmueble_id": loteo, "referencia": "loteo-1", "operacion": "venta"}
    assert encargada.pedir("POST", "/ofertas", pedido).status_code == 422


# Lo que no tiene que pasar --------------------------------------------------------------


def test_otra_agencia_no_la_ve_ni_la_cambia(encargada: Sesion, otra: Sesion) -> None:
    oferta, revision, version = confirmado(encargada)
    antes = leer(encargada, oferta, revision).json()
    assert leer(otra, oferta, revision).status_code == 404
    assert delimitar(otra, oferta, revision, version, parcela()).status_code == 404
    # Con sesión de otra agencia sobre la ruta de esta.
    intrusa = Sesion(otra.cliente, otra.firmante, encargada.agencia, otra.persona)
    assert delimitar(intrusa, oferta, revision, version, parcela()).status_code == 404
    # Una revisión de otra oferta de la misma agencia tampoco.
    ajena = encargada.oferta("ajena", "lote")["id"]
    assert delimitar(encargada, ajena, revision, 1, parcela()).status_code == 404
    assert leer(encargada, oferta, revision).json() == antes


def test_solo_se_edita_un_borrador(encargada: Sesion) -> None:
    oferta, revision, version = confirmado(encargada)
    version = publicar(encargada, oferta, revision, version)
    rechazo(delimitar(encargada, oferta, revision, version, parcela()), "revision_no_editable")


def test_versiones_y_reintentos(encargada: Sesion) -> None:
    oferta, revision, version = ubicado(encargada)
    clave = uuid4()
    primera = delimitar(encargada, oferta, revision, version, parcela(), clave)
    repetida = delimitar(encargada, oferta, revision, version, parcela(), clave)
    assert primera.status_code == repetida.status_code == 200
    assert primera.json() == repetida.json()
    assert delimitar(encargada, oferta, revision, version, SOLO_CONFIRMAR, clave).status_code == 409
    vieja = delimitar(encargada, oferta, revision, version, parcela())
    assert vieja.status_code == 409
    assert vieja.json()["version_actual"] == version + 1


def test_el_contorno_no_queda_en_los_registros(
    encargada: Sesion, caplog: pytest.LogCaptureFixture, capsys: pytest.CaptureFixture[str]
) -> None:
    salida = io.StringIO()
    manejador = logging.StreamHandler(salida)
    logging.getLogger().addHandler(manejador)
    try:
        with caplog.at_level(logging.DEBUG):
            oferta, revision, version = confirmado(encargada)
            delimitar(encargada, oferta, revision, version, parcela(False, MONO))
    finally:
        logging.getLogger().removeHandler(manejador)
    capturado = capsys.readouterr()
    sin_secretos(salida.getvalue() + caplog.text + capturado.out + capturado.err)


def test_la_actividad_no_guarda_el_contorno(encargada: Sesion, administrador: Engine) -> None:
    _, revision, _ = confirmado(encargada)
    with administrador.connect() as conexion:
        filas = conexion.execute(
            text("SELECT to_jsonb(a) FROM actividad a WHERE recurso_id = :r"), {"r": revision}
        ).scalars()
        guardada = json.dumps(list(filas))
    assert "parcela_guardada" in guardada
    sin_secretos(guardada)


@pytest.mark.parametrize("cambio", ["fraccion_confirmada = true", "validado_por = NULL"])
def test_la_base_pide_quien_confirma(encargada: Sesion, administrador: Engine, cambio: str) -> None:
    if cambio.startswith("validado"):
        _, revision, _ = confirmado(encargada)
    else:
        _, revision, _ = ubicado(encargada)
    with pytest.raises(DBAPIError) as error, administrador.begin() as conexion:
        conexion.execute(
            text(f"UPDATE ubicacion SET {cambio} WHERE revision_id = :r"),  # noqa: S608
            {"r": revision},
        )
    assert "ubicacion_fraccion_con_responsable" in str(error.value.orig)
