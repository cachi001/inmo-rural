"""Aceptación de C-10: ubicación privada, zona pública y permiso de precisión.

Con dos agencias y la base real. Los puntos son inventados. A10 a A12 se prueban en la web.
"""

import io
import json
import logging
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from sesion import COMPLETO, Sesion, lista_para_enviar, sumar
from sqlalchemy import Engine, text
from sqlalchemy.exc import DBAPIError

import inmorural_api
from comparacion import validador
from ensayo import DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.usuarios import API
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos
from inmorural_api.telemetria import TrazarPedidos
from inmorural_api.ubicacion import permiso
from inmorural_comun import telemetria

pytestmark = pytest.mark.integracion

Punto = tuple[float, float]
PRIVADO: Punto = (-59.137654, -37.321098)
ENTRADA: Punto = (-59.142345, -37.328765)
ZONA: Punto = (-59.201234, -37.301234)
# Lo que no puede aparecer fuera del equipo: las cifras de los dos puntos privados.
SECRETOS = ("59.137654", "37.321098", "59.142345", "37.328765")


def punto(lugar: Punto) -> dict[str, Any]:
    return {"type": "Point", "coordinates": list(lugar)}


def lugar(**cambios: Any) -> dict[str, Any]:  # noqa: ANN401
    base = {
        "precision": "zona",
        "punto_privado": punto(PRIVADO),
        "punto_publico": punto(ZONA),
        "entrada": punto(ENTRADA),
        "permitir_llegada": False,
        "confirmar_entrada": False,
    } | cambios
    return {clave: valor for clave, valor in base.items() if valor is not None}


EXACTA = lugar(precision="exacta", confirmar_entrada=True, punto_publico=punto(ENTRADA))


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


def ubicar(
    sesion: Sesion,
    oferta: str,
    revision: str,
    version: int,
    cuerpo: dict[str, Any],
    clave: UUID | None = None,
) -> Any:  # noqa: ANN401
    return sesion.pedir("PUT", ruta(oferta, revision, "lugar"), cuerpo, clave, version)


def borrador(sesion: Sesion, referencia: str = "u-1") -> tuple[str, str, int]:
    oferta = sesion.oferta(referencia)["id"]
    guardado = sesion.guardar(oferta, 1, COMPLETO)
    return oferta, guardado["id"], guardado["version_oferta"]


def ubicada(
    encargada: Sesion, referencia: str = "u-1", cuerpo: dict[str, Any] | None = None
) -> tuple[str, str, int]:
    """Un borrador con ubicación y después el permiso de difusión."""
    oferta, revision, version = borrador(encargada, referencia)
    r = ubicar(encargada, oferta, revision, version, cuerpo or lugar())
    assert r.status_code == 200, r.text
    r = encargada.permiso(oferta, revision, r.json()["version_oferta"])
    assert r.status_code == 200, r.text
    return oferta, revision, r.json()["version_oferta"]


def publicar(encargada: Sesion, oferta: str, revision: str, version: int) -> int:
    assert encargada.decidir(oferta, revision, "enviar", version).status_code == 200
    r = encargada.decidir(oferta, revision, "aprobar", version + 1)
    assert r.status_code == 200, r.text
    return int(r.json()["version"])


def ficha(cliente: TestClient, sesion: Sesion, referencia: str) -> Any:  # noqa: ANN401
    slug = f"ensayo-{sesion.agencia.hex[:12]}"
    return cliente.get(f"/api/v1/publico/{slug}/ofertas/{referencia}")


def rechazo(r: Any, codigo: str) -> None:  # noqa: ANN401
    assert r.status_code == 422, r.text
    assert r.json()["campos"] == [codigo]
    sin_secretos(r.text)


def sin_secretos(contenido: str) -> None:
    for cifra in SECRETOS:
        assert cifra not in contenido


# Guardar y consultar --------------------------------------------------------------------


def test_a01_guardar_y_consultar(encargada: Sesion, contrato: dict[str, Any]) -> None:
    oferta, revision, version = borrador(encargada)
    vacia = leer(encargada, oferta, revision)
    assert vacia.status_code == 200, vacia.text
    assert vacia.headers["cache-control"] == "no-store"
    validador(contrato, "Ubicacion").validate(vacia.json())
    assert vacia.json() == {
        "revision_id": revision,
        "version_oferta": version,
        "lugar": {"precision": "zona", "permitir_llegada": False, "confirmar_entrada": False},
    }

    r = ubicar(encargada, oferta, revision, version, lugar())
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Ubicacion").validate(r.json())
    assert r.json() == {
        "revision_id": revision,
        "version_oferta": version + 1,
        "lugar": lugar(),
    }
    assert leer(encargada, oferta, revision).json() == r.json()


def test_a02_el_publico_ve_solo_la_zona(
    cliente: TestClient, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, revision, version = ubicada(encargada, "u-2", lugar(confirmar_entrada=True))
    esperada = {"precision": "zona", "punto": punto(ZONA)}
    previa = encargada.previa(oferta, revision)
    validador(contrato, "VistaPrevia").validate(previa.json())
    assert previa.json()["ficha"]["ubicacion"] == esperada
    sin_secretos(previa.text)
    publicar(encargada, oferta, revision, version)
    publica = ficha(cliente, encargada, "u-2")
    assert publica.status_code == 200, publica.text
    validador(contrato, "Ficha").validate(publica.json())
    assert publica.json()["ubicacion"] == esperada
    sin_secretos(publica.text)


@pytest.mark.parametrize("cuerpo", [None, lugar(punto_publico=None)])
def test_a03_sin_zona_se_publica_igual(
    cliente: TestClient, encargada: Sesion, cuerpo: dict[str, Any] | None
) -> None:
    if cuerpo is None:
        oferta, revision, version = lista_para_enviar(encargada, encargada, "u-3")
    else:
        oferta, revision, version = ubicada(encargada, "u-3", cuerpo)
    assert "ubicacion" not in encargada.previa(oferta, revision).json()["ficha"]
    publicar(encargada, oferta, revision, version)
    publica = ficha(cliente, encargada, "u-3")
    assert publica.status_code == 200, publica.text
    assert "ubicacion" not in publica.json()
    assert publica.json()["zona"] == COMPLETO["zona"]


def test_una_reservada_no_trae_ubicacion(
    cliente: TestClient, encargada: Sesion, administrador: Engine
) -> None:
    oferta, revision, version = ubicada(encargada, "u-4")
    publicar(encargada, oferta, revision, version)
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE oferta SET disponibilidad = 'reservada' WHERE id = :o"), {"o": oferta}
        )
    r = ficha(cliente, encargada, "u-4")
    assert r.status_code == 200
    assert set(r.json()) == {"referencia", "estado", "mensaje"}


def test_a04_proponer_sin_confirmar(proponente: Sesion, encargada: Sesion) -> None:
    oferta, revision, version = borrador(encargada)
    r = ubicar(proponente, oferta, revision, version, lugar())
    assert r.status_code == 200, r.text
    assert r.json()["lugar"]["confirmar_entrada"] is False
    assert leer(proponente, oferta, revision).json() == r.json()
    for cuerpo in (lugar(confirmar_entrada=True), EXACTA | {"permitir_llegada": True}):
        assert ubicar(proponente, oferta, revision, version + 1, cuerpo).status_code == 403
    assert leer(encargada, oferta, revision).json() == r.json()


def test_proponer_conserva_la_confirmacion_de_una_entrada_quieta(
    proponente: Sesion, encargada: Sesion, administrador: Engine
) -> None:
    oferta, revision, version = borrador(encargada)
    consulta = text(
        "SELECT entrada_confirmada_por, entrada_confirmada_en FROM ubicacion WHERE revision_id = :r"
    )

    def confirmacion() -> tuple[Any, ...]:
        with administrador.connect() as conexion:
            return tuple(conexion.execute(consulta, {"r": revision}).one())

    ubicar(encargada, oferta, revision, version, lugar(confirmar_entrada=True))
    primera = confirmacion()
    # Corre la zona y no toca la entrada: sigue confirmada por el encargado.
    otra_zona = punto((-59.25, -37.25))
    r = ubicar(proponente, oferta, revision, version + 1, lugar(punto_publico=otra_zona))
    assert r.status_code == 200, r.text
    assert r.json()["lugar"]["punto_publico"] == otra_zona
    assert r.json()["lugar"]["confirmar_entrada"] is True
    assert confirmacion() == primera
    # Si la mueve, hay que volver a verificarla.
    movida = lugar(entrada=punto((-59.143, -37.329)))
    r = ubicar(proponente, oferta, revision, version + 2, movida)
    assert r.status_code == 200, r.text
    assert r.json()["lugar"]["confirmar_entrada"] is False
    assert confirmacion() == (None, None)
    # El encargado sí puede quitar su confirmación sin moverla.
    ubicar(encargada, oferta, revision, version + 3, lugar(confirmar_entrada=True))
    assert ubicar(encargada, oferta, revision, version + 4, lugar()).status_code == 200
    assert confirmacion() == (None, None)


def test_la_confirmacion_guarda_quien_y_cuando(
    encargada: Sesion, agencias: DosAgencias, administrador: Engine
) -> None:
    oferta, revision, version = borrador(encargada)
    consulta = text(
        "SELECT entrada_confirmada_por, entrada_confirmada_en FROM ubicacion WHERE revision_id = :r"
    )

    def confirmacion() -> tuple[Any, ...]:
        with administrador.connect() as conexion:
            return tuple(conexion.execute(consulta, {"r": revision}).one())

    ubicar(encargada, oferta, revision, version, lugar(confirmar_entrada=True))
    primera = confirmacion()
    assert primera[0] == agencias[0].membresia
    assert primera[1] is not None
    # Mover la zona no vuelve a fechar una confirmación de la misma entrada.
    otra_zona = lugar(confirmar_entrada=True, punto_publico=punto((-59.25, -37.25)))
    assert ubicar(encargada, oferta, revision, version + 1, otra_zona).status_code == 200
    assert confirmacion() == primera
    movida = lugar(confirmar_entrada=True, entrada=punto((-59.143, -37.329)))
    assert ubicar(encargada, oferta, revision, version + 2, movida).status_code == 200
    assert confirmacion()[1] > primera[1]


@pytest.mark.parametrize("cual", ["punto_privado", "entrada"])
def test_a05_la_zona_va_a_un_kilometro(encargada: Sesion, administrador: Engine, cual: str) -> None:
    oferta, revision, version = borrador(encargada)
    origen = PRIVADO if cual == "punto_privado" else ENTRADA
    solo = {"punto_privado": None, "entrada": None} | {cual: punto(origen)}
    corrida = text(
        "SELECT ST_X(p::geometry), ST_Y(p::geometry) FROM ST_Project("
        "ST_SetSRID(ST_MakePoint(:x, :y), 4326)::geography, :metros, radians(45)) p"
    )

    def a(metros: float) -> dict[str, Any]:
        with administrador.connect() as conexion:
            x, y = conexion.execute(
                corrida, {"x": origen[0], "y": origen[1], "metros": metros}
            ).one()
        return lugar(**solo, punto_publico=punto((x, y)))

    for metros in (0, 999):
        rechazo(ubicar(encargada, oferta, revision, version, a(metros)), "zona_cercana")
    assert "punto_publico" not in leer(encargada, oferta, revision).json()["lugar"]
    r = ubicar(encargada, oferta, revision, version, a(1000.01))
    assert r.status_code == 200, r.text


def test_a06_otra_ubicacion_invalida_la_difusion(encargada: Sesion) -> None:
    oferta, revision, version = ubicada(encargada)

    def decision() -> Any:  # noqa: ANN401
        leida = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}").json()
        return leida.get("autorizacion", {}).get("decision")

    assert ubicar(encargada, oferta, revision, version, lugar()).status_code == 200
    assert decision() == "autorizada"
    distinta = lugar(punto_privado=punto((-59.1377, -37.3211)))
    assert ubicar(encargada, oferta, revision, version + 1, distinta).status_code == 200
    assert decision() is None
    assert encargada.decidir(oferta, revision, "enviar", version + 2).status_code == 200
    rechazo(encargada.decidir(oferta, revision, "aprobar", version + 3), "permiso_difusion")


def test_un_bloqueo_de_difusion_se_conserva(encargada: Sesion) -> None:
    oferta, revision, version = borrador(encargada)
    bloqueo = {
        "decision": "bloqueada",
        "evidencia": "El propietario no quiere difusión",
        "confirmada_en": "2026-12-27T15:00:00Z",
    }
    assert encargada.permiso(oferta, revision, version, bloqueo).status_code == 200
    assert ubicar(encargada, oferta, revision, version + 1, lugar()).status_code == 200
    leida = encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}").json()
    assert leida["autorizacion"]["decision"] == "bloqueada"


# Permiso de precisión -------------------------------------------------------------------


AHORA = datetime.now(UTC)
CONSTANCIA = "Folio 88 del propietario"


def correr(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    accion: str,
    sesion: Sesion,
    revision: str,
    version: int,
    *,
    desde: datetime = AHORA - timedelta(days=1),
    hasta: datetime = AHORA + timedelta(days=30),
    texto: str = CONSTANCIA,
    clave: UUID | None = None,
    persona: UUID | None = None,
) -> tuple[int, str]:
    argumentos = [
        accion,
        f"--agencia={sesion.agencia}",
        f"--revision={revision}",
        f"--persona={persona or sesion.persona}",
        f"--version={version}",
        f"--clave={clave or uuid4()}",
    ]
    if accion == "alta":
        argumentos += [f"--desde={desde.isoformat()}", f"--hasta={hasta.isoformat()}"]
    capsys.readouterr()
    codigo = permiso.correr(argumentos, io.StringIO(texto), grupos.escritura)
    salida = capsys.readouterr()
    todo = salida.out + salida.err
    sin_secretos(todo)
    assert texto not in todo
    return codigo, todo


def respaldada(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    **vigencia: Any,  # noqa: ANN401
) -> tuple[str, str, int]:
    oferta, revision, version = borrador(encargada)
    assert ubicar(encargada, oferta, revision, version, lugar()).status_code == 200
    codigo, salida = correr(grupos, capsys, "alta", encargada, revision, version + 1, **vigencia)
    assert codigo == 0, salida
    return oferta, revision, version + 2


def test_a07_exacta_con_permiso_vigente(
    grupos: Grupos, capsys: pytest.CaptureFixture[str], encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, revision, version = respaldada(grupos, capsys, encargada)
    assert encargada.leer(oferta)["version"] == version
    r = ubicar(encargada, oferta, revision, version, EXACTA)
    assert r.status_code == 200, r.text
    validador(contrato, "Ubicacion").validate(r.json())
    assert r.json()["lugar"] == EXACTA
    con_llegada = EXACTA | {"permitir_llegada": True}
    r = ubicar(encargada, oferta, revision, version + 1, con_llegada)
    assert r.json()["lugar"] == con_llegada


@pytest.mark.parametrize(
    "vigencia",
    [
        {"desde": AHORA + timedelta(days=1), "hasta": AHORA + timedelta(days=2)},
        "vencida",
        "revocada",
        "sin permiso",
    ],
)
def test_a07_exacta_sin_permiso_vigente(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    administrador: Engine,
    vigencia: dict[str, datetime] | str,
) -> None:
    if vigencia == "sin permiso":
        oferta, revision, version = borrador(encargada)
    elif isinstance(vigencia, dict):
        oferta, revision, version = respaldada(grupos, capsys, encargada, **vigencia)
    else:
        oferta, revision, version = respaldada(grupos, capsys, encargada)
    if vigencia == "vencida":
        with administrador.begin() as conexion:
            conexion.execute(
                text("UPDATE permiso_precision SET hasta = now() WHERE revision_id = :r"),
                {"r": revision},
            )
    if vigencia == "revocada":
        codigo, salida = correr(
            grupos, capsys, "baja", encargada, revision, version, texto="Lo pidió el dueño"
        )
        assert codigo == 0, salida
        version += 1
    antes = leer(encargada, oferta, revision).json()
    rechazo(ubicar(encargada, oferta, revision, version, EXACTA), "permiso_precision")
    assert leer(encargada, oferta, revision).json() == antes


def test_a08_la_exacta_sin_permiso_vigente_no_se_publica(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    cliente: TestClient,
    encargada: Sesion,
    administrador: Engine,
) -> None:
    oferta, revision, version = respaldada(grupos, capsys, encargada)
    assert ubicar(encargada, oferta, revision, version, EXACTA).status_code == 200
    r = encargada.permiso(oferta, revision, version + 1)
    assert r.status_code == 200
    version = r.json()["version_oferta"]
    assert encargada.previa(oferta, revision).json()["faltantes"] == []
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE permiso_precision SET hasta = now() WHERE revision_id = :r"),
            {"r": revision},
        )
    previa = encargada.previa(oferta, revision).json()
    assert previa["faltantes"] == ["permiso_precision"]
    rechazo(encargada.decidir(oferta, revision, "enviar", version), "permiso_precision")
    # Aunque llegara a estar enviada, tampoco se aprueba.
    estado = text("UPDATE revision SET estado = :e WHERE id = :r")
    with administrador.begin() as conexion:
        conexion.execute(estado, {"e": "en_revision", "r": revision})
    rechazo(encargada.decidir(oferta, revision, "aprobar", version), "permiso_precision")
    # Y si figurara publicada por cualquier motivo, el enlace no la muestra.
    with administrador.begin() as conexion:
        conexion.execute(estado, {"e": "aprobada", "r": revision})
        conexion.execute(
            text(
                "UPDATE oferta SET visibilidad = 'publicada', revision_publica_id = :r"
                " WHERE id = :o"
            ),
            {"r": revision, "o": oferta},
        )
    publica = ficha(cliente, encargada, "u-1")
    assert publica.status_code == 404, publica.text
    sin_secretos(publica.text)


def test_el_alta_se_repite_sin_efecto_y_no_admite_otra(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    agencias: DosAgencias,
    administrador: Engine,
) -> None:
    oferta, revision, version = borrador(encargada)
    sin_entrada = correr(grupos, capsys, "alta", encargada, revision, version)
    assert sin_entrada[0] == 1
    assert "sin_entrada" in sin_entrada[1]
    assert ubicar(encargada, oferta, revision, version, lugar()).status_code == 200
    clave = uuid4()
    for _ in range(2):
        codigo, salida = correr(
            grupos, capsys, "alta", encargada, revision, version + 1, clave=clave
        )
        assert codigo == 0, salida
        assert str(version + 2) in salida
    segunda = correr(grupos, capsys, "alta", encargada, revision, version + 2)
    assert segunda[0] == 1
    assert "permiso_registrado" in segunda[1]
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text(
                "SELECT ST_X(entrada), ST_Y(entrada), evidencia, responsable_id"
                " FROM permiso_precision WHERE revision_id = :r"
            ),
            {"r": revision},
        ).one()
    assert tuple(fila) == (*ENTRADA, CONSTANCIA, agencias[0].membresia)


def test_solo_un_encargado_activo_registra(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    otra: Sesion,
    agencias: DosAgencias,
    administrador: Engine,
) -> None:
    oferta, revision, version = borrador(encargada)
    assert ubicar(encargada, oferta, revision, version, lugar()).status_code == 200
    ajenas = (sumar(administrador, agencias[0], "vendedor"), otra.persona, uuid4())
    for persona in ajenas:
        codigo, _ = correr(
            grupos, capsys, "alta", encargada, revision, version + 1, persona=persona
        )
        assert codigo == 1
    # Una revisión de otra agencia no existe para esta.
    assert correr(grupos, capsys, "alta", otra, revision, version + 1)[0] == 1
    for malo in ({"texto": "  "}, {"hasta": AHORA - timedelta(days=2)}, {"persona": uuid4()}):
        argumentos: Any = malo
        assert (
            correr(grupos, capsys, "alta", encargada, revision, version + 1, **argumentos)[0] == 1
        )
    assert correr(grupos, capsys, "alta", encargada, revision, version)[0] == 1
    assert encargada.leer(oferta)["version"] == version + 1
    with administrador.connect() as conexion:
        assert (
            conexion.scalar(
                text("SELECT count(*) FROM permiso_precision WHERE revision_id = :r"),
                {"r": revision},
            )
            == 0
        )


def test_la_baja_es_definitiva(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    agencias: DosAgencias,
    administrador: Engine,
) -> None:
    _, revision, version = respaldada(grupos, capsys, encargada)
    motivo = "Lo pidió el dueño"
    assert correr(grupos, capsys, "baja", encargada, revision, version, texto=motivo)[0] == 0
    repetida = correr(grupos, capsys, "baja", encargada, revision, version + 1, texto="Otra vez")
    assert repetida[0] == 1
    assert "permiso_revocado" in repetida[1]
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text(
                "SELECT revocada_en IS NOT NULL, revocada_por, motivo_revocacion"
                " FROM permiso_precision WHERE revision_id = :r"
            ),
            {"r": revision},
        ).one()
    assert tuple(fila) == (True, agencias[0].membresia, motivo)
    with (
        pytest.raises(DBAPIError),
        grupos.escritura.transaccion(agencia=encargada.agencia) as conexion,
    ):
        conexion.execute(
            text(
                "UPDATE permiso_precision SET revocada_en = NULL, revocada_por = NULL,"
                " motivo_revocacion = NULL WHERE revision_id = :r"
            ),
            {"r": revision},
        )


# Copia a otra revisión ------------------------------------------------------------------


@pytest.mark.parametrize("final", ["aprobar", "rechazar"])
def test_a09_la_ubicacion_pasa_a_la_siguiente(
    encargada: Sesion, administrador: Engine, final: str
) -> None:
    oferta, revision, version = ubicada(
        encargada, "u-9", lugar(precision="paraje", confirmar_entrada=True)
    )
    assert encargada.decidir(oferta, revision, "enviar", version).status_code == 200
    motivo = "Falta el precio" if final == "rechazar" else None
    r = encargada.decidir(oferta, revision, final, version + 1, motivo)
    assert r.status_code == 200, r.text
    siguiente = encargada.guardar(oferta, version + 2, COMPLETO | {"titulo": "Otro nombre"})
    assert siguiente["id"] != revision
    copiada = leer(encargada, oferta, siguiente["id"]).json()
    assert copiada["lugar"] == lugar(precision="paraje")
    assert copiada["version_oferta"] == siguiente["version_oferta"]
    # La anterior no cambió.
    anterior = leer(encargada, oferta, revision).json()["lugar"]
    assert anterior == lugar(precision="paraje", confirmar_entrada=True)
    # Volver a guardar el borrador no pisa la ubicación.
    encargada.guardar(oferta, siguiente["version_oferta"], COMPLETO)
    assert leer(encargada, oferta, siguiente["id"]).json()["lugar"] == lugar(precision="paraje")


def test_a09_de_una_exacta_pasa_aproximada_y_sin_zona(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    administrador: Engine,
) -> None:
    oferta, revision, version = respaldada(grupos, capsys, encargada)
    llegada = EXACTA | {"permitir_llegada": True}
    assert ubicar(encargada, oferta, revision, version, llegada).status_code == 200
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE revision SET estado = 'rechazada', motivo = 'x' WHERE id = :r"),
            {"r": revision},
        )
    siguiente = encargada.guardar(oferta, version + 1, COMPLETO)
    copiada = leer(encargada, oferta, siguiente["id"]).json()["lugar"]
    assert copiada == lugar(punto_publico=None)
    # El permiso de precisión tampoco pasa.
    rechazo(
        ubicar(encargada, oferta, siguiente["id"], siguiente["version_oferta"], EXACTA),
        "permiso_precision",
    )


def test_a09_el_relevo_empieza_sin_ubicacion(encargada: Sesion) -> None:
    oferta, revision, version = ubicada(encargada)
    r = encargada.decidir(oferta, revision, "reemplazar_borrador", version, "Lo retoma otra")
    assert r.status_code == 200, r.text
    nueva = r.json()["revision_trabajo_id"]
    assert leer(encargada, oferta, nueva).json()["lugar"] == {
        "precision": "zona",
        "permitir_llegada": False,
        "confirmar_entrada": False,
    }


# Lo que no tiene que pasar --------------------------------------------------------------


def test_n01_los_puntos_privados_no_salen(
    grupos: Grupos,
    cliente: TestClient,
    encargada: Sesion,
    capfd: pytest.CaptureFixture[str],
) -> None:
    trazas = InMemorySpanExporter()
    activa = telemetria.iniciar("ensayo", trazas=trazas)
    try:
        oferta, revision, version = ubicada(encargada, "u-n1", lugar(confirmar_entrada=True))
        respuestas = [encargada.previa(oferta, revision)]
        version = publicar(encargada, oferta, revision, version)
        respuestas.append(ficha(cliente, encargada, "u-n1"))
        respuestas.append(encargada.pedir("GET", f"/ofertas/{oferta}"))
        respuestas.append(encargada.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}"))
        respuestas.append(encargada.pedir("GET", f"/ofertas/{oferta}/publicaciones"))
        preparada = encargada.pedir(
            "POST", "/preparaciones", {"oferta_id": oferta, "version_oferta": 2}
        )
        assert preparada.status_code == 201, preparada.text
        respuestas.append(preparada)
        numero = preparada.json()["id"]
        respuestas.append(encargada.pedir("GET", f"/preparaciones/{numero}"))
        respuestas.append(
            encargada.pedir(
                "POST",
                f"/preparaciones/{numero}/salida",
                {"accion": "copiar"},
                version=preparada.json()["version"],
            )
        )
        # Errores: forma inválida, versión vieja, revisión cerrada y falla de la base.
        fuera = lugar(punto_publico={"type": "Point", "coordinates": [PRIVADO[0], 137.321098]})
        for cuerpo, esperada, codigo in (
            (fuera, version, 400),
            (lugar(), 1, 409),
            (lugar(), version, 422),
        ):
            r = ubicar(encargada, oferta, revision, esperada, cuerpo)
            assert r.status_code == codigo, r.text
            respuestas.append(r)
        with (
            pytest.raises(DBAPIError) as error,
            grupos.escritura.transaccion(agencia=encargada.agencia) as conexion,
        ):
            conexion.execute(
                text("UPDATE ubicacion SET precision = :p WHERE revision_id = :r"),
                {"p": f"POINT({PRIVADO[0]} {PRIVADO[1]})", "r": revision},
            )
        telemetria.registro.error("Falla", **telemetria.datos_del_error(error.value))
        for r in respuestas:
            sin_secretos(r.text)
        assert activa.trazas
        activa.trazas.force_flush()
        tramos = trazas.get_finished_spans()
        assert tramos
        sin_secretos(json.dumps([t.to_json() for t in tramos]))
        salida = capfd.readouterr()
        sin_secretos(salida.out + salida.err)
    finally:
        activa.cerrar()
        logging.root.handlers = []


def test_n02_otra_agencia_no_la_ve_ni_la_cambia(
    encargada: Sesion, otra: Sesion, grupos: Grupos
) -> None:
    oferta, revision, version = ubicada(encargada)
    assert leer(otra, oferta, revision).status_code == 404
    assert ubicar(otra, oferta, revision, version, lugar()).status_code == 404
    # Con sesión de otra agencia sobre la ruta de esta.
    intrusa = Sesion(otra.cliente, otra.firmante, encargada.agencia, otra.persona)
    assert leer(intrusa, oferta, revision).status_code == 404
    with grupos.escritura.transaccion(agencia=otra.agencia) as conexion:
        for tabla in ("ubicacion", "permiso_precision"):
            assert (
                conexion.scalar(
                    text(f"SELECT count(*) FROM {tabla} WHERE revision_id = :r"),  # noqa: S608
                    {"r": revision},
                )
                == 0
            )
    # Una revisión de otra oferta de la misma agencia tampoco.
    ajena = encargada.oferta("u-ajena")["id"]
    assert leer(encargada, ajena, revision).status_code == 404
    assert ubicar(encargada, ajena, revision, 1, lugar()).status_code == 404


def test_n03_solo_se_edita_un_borrador(
    encargada: Sesion, grupos: Grupos, administrador: Engine
) -> None:
    oferta, revision, version = ubicada(encargada)
    antes = leer(encargada, oferta, revision).json()["lugar"]
    for estado in ("en_revision", "aprobada", "rechazada", "sustituida", "reemplazada"):
        with administrador.begin() as conexion:
            conexion.execute(
                text("UPDATE revision SET estado = :e, motivo = 'x' WHERE id = :r"),
                {"e": estado, "r": revision},
            )
        otro = lugar(precision="partido")
        rechazo(ubicar(encargada, oferta, revision, version, otro), "revision_no_editable")
        # La base lo impide aunque la API se equivoque.
        with (
            pytest.raises(DBAPIError),
            grupos.escritura.transaccion(agencia=encargada.agencia) as conexion,
        ):
            conexion.execute(
                text("UPDATE ubicacion SET precision = 'partido' WHERE revision_id = :r"),
                {"r": revision},
            )
    assert leer(encargada, oferta, revision).json()["lugar"] == antes


@pytest.mark.parametrize("entrada", [None, punto((-59.1423451, -37.328765))])
def test_n04_una_entrada_respaldada_no_se_mueve(
    grupos: Grupos,
    capsys: pytest.CaptureFixture[str],
    encargada: Sesion,
    proponente: Sesion,
    entrada: dict[str, Any] | None,
) -> None:
    oferta, revision, version = respaldada(grupos, capsys, encargada)
    for sesion in (encargada, proponente):
        r = ubicar(sesion, oferta, revision, version, lugar(entrada=entrada))
        rechazo(r, "entrada_respaldada")
    misma = lugar(precision="paraje")
    assert ubicar(proponente, oferta, revision, version, misma).status_code == 200


def test_n05_dos_personas_no_se_pisan(encargada: Sesion) -> None:
    oferta, revision, version = borrador(encargada)
    cuerpos = [lugar(precision="paraje"), lugar(precision="partido")]
    with ThreadPoolExecutor(2) as hilos:
        respuestas = list(
            hilos.map(lambda c: ubicar(encargada, oferta, revision, version, c), cuerpos)
        )
    assert sorted(r.status_code for r in respuestas) == [200, 409]
    perdida = next(r for r in respuestas if r.status_code == 409)
    assert perdida.json()["version_actual"] == version + 1
    ganadora = next(r for r in respuestas if r.status_code == 200)
    assert leer(encargada, oferta, revision).json() == ganadora.json()


def test_repetir_el_pedido_no_guarda_dos_veces(encargada: Sesion) -> None:
    oferta, revision, version = borrador(encargada)
    clave = uuid4()
    primera = ubicar(encargada, oferta, revision, version, lugar(), clave)
    segunda = ubicar(encargada, oferta, revision, version, lugar(), clave)
    assert (primera.status_code, segunda.status_code) == (200, 200)
    assert primera.json() == segunda.json()
    assert encargada.leer(oferta)["version"] == version + 1
    distinto = ubicar(encargada, oferta, revision, version, lugar(precision="paraje"), clave)
    assert distinto.status_code == 409


def test_n06_mover_un_punto_no_mueve_los_otros(encargada: Sesion) -> None:
    oferta, revision, version = borrador(encargada)
    assert ubicar(encargada, oferta, revision, version, lugar()).status_code == 200
    for n, cual in enumerate(("punto_privado", "punto_publico"), start=1):
        movido = lugar(
            **{cual: punto((-59.3, -37.2) if cual == "punto_publico" else (-59.1, -37.3))}
        )
        r = ubicar(encargada, oferta, revision, version + n, movido)
        assert r.status_code == 200, r.text
        assert r.json()["lugar"] == movido
        assert r.json()["lugar"]["entrada"] == punto(ENTRADA)


def test_n07_la_funcion_publica_no_puede_leer_lo_privado(
    administrador: Engine, grupos: Grupos
) -> None:
    # La entrada, solo como llegada de una exacta con permiso (C-13). El contorno, con la misma
    # regla y solo para el recorrido (M25, cambia RN11).
    permitidas = {
        "agencia_id",
        "revision_id",
        "precision",
        "punto_publico",
        "entrada",
        "permitir_llegada",
        "contorno",
    }
    with administrador.connect() as conexion:
        columnas = list(
            conexion.scalars(
                text(
                    "SELECT attname FROM pg_attribute WHERE attrelid = 'ubicacion'::regclass"
                    " AND attnum > 0 AND has_column_privilege('inmorural_funciones',"
                    " attrelid, attnum, 'SELECT')"
                )
            )
        )
        assert set(columnas) == permitidas
        dueño = conexion.scalar(
            text(
                "SELECT proowner::regrole::text FROM pg_proc"
                " WHERE proname = 'ficha_publica_ubicada'"
            )
        )
        assert dueño == "inmorural_funciones"
        assert not conexion.scalar(
            text("SELECT has_table_privilege('inmorural_funciones', 'permiso_precision', 'SELECT')")
        )
        conexion.rollback()
        conexion.execute(text("SET ROLE inmorural_funciones"))
        for columna in ("punto_privado", "fuente"):
            with pytest.raises(DBAPIError) as error, conexion.begin_nested():
                conexion.execute(text(f"SELECT {columna} FROM ubicacion"))  # noqa: S608
            assert getattr(error.value.orig, "sqlstate", None) == "42501"
        conexion.rollback()
    # El trabajador y la plataforma no tienen nada que hacer acá.
    with administrador.connect() as conexion:
        con_permiso = set(
            conexion.scalars(
                text(
                    "SELECT DISTINCT grantee::text FROM information_schema.table_privileges"
                    " WHERE table_name IN ('ubicacion', 'permiso_precision')"
                    " AND grantee <> 'inmorural_migraciones'"
                )
            )
        )
    assert con_permiso == {API}


@pytest.mark.parametrize(
    "cuerpo",
    [
        {},
        lugar(precision="cerca"),
        lugar(punto_privado={"type": "Point", "coordinates": [-181, 0]}),
        lugar(punto_privado={"type": "Point", "coordinates": [0, 91]}),
        lugar(punto_privado={"type": "Point", "coordinates": [0]}),
        lugar(punto_privado={"type": "Point", "coordinates": [0, 0, 0]}),
        lugar(punto_privado={"type": "Point", "coordinates": ["1", "1"]}),
        lugar(punto_privado={"type": "Point", "coordinates": [True, False]}),
        lugar(punto_privado={"type": "Polygon", "coordinates": [0, 0]}),
        lugar() | {"entrada": None},
        lugar() | {"direccion": "Ruta 30"},
        lugar(confirmar_entrada="si"),
        lugar(entrada=None, confirmar_entrada=True),
        lugar(precision="exacta"),
        lugar(precision="exacta", entrada=None, confirmar_entrada=True),
        lugar(permitir_llegada=True, confirmar_entrada=True),
        EXACTA | {"permitir_llegada": True, "confirmar_entrada": False},
    ],
)
def test_un_cuerpo_invalido_da_400(
    encargada: Sesion, contrato: dict[str, Any], cuerpo: dict[str, Any]
) -> None:
    oferta, revision, version = borrador(encargada)
    assert not validador(contrato, "Lugar").is_valid(cuerpo)
    r = ubicar(encargada, oferta, revision, version, cuerpo)
    assert r.status_code == 400, r.text
    sin_secretos(r.text)
    assert encargada.leer(oferta)["version"] == version


@pytest.mark.parametrize(
    ("cambio", "regla"),
    [
        ("precision = 'exacta'", "ubicacion_exacta_con_entrada"),
        ("permitir_llegada = true", "ubicacion_llegada_solo_exacta"),
        ("entrada_confirmada_en = now()", "ubicacion_confirmacion_completa"),
        ("fuente = 'manual'", "ubicacion_contorno_con_fuente"),
        ("precision = 'cerca'", "ubicacion_precision_check"),
    ],
)
def test_la_base_hace_cumplir_las_reglas(
    encargada: Sesion, administrador: Engine, cambio: str, regla: str
) -> None:
    oferta, revision, version = borrador(encargada)
    assert ubicar(encargada, oferta, revision, version, lugar()).status_code == 200
    with pytest.raises(DBAPIError) as error, administrador.begin() as conexion:
        conexion.execute(
            text(f"UPDATE ubicacion SET {cambio} WHERE revision_id = :r"),  # noqa: S608
            {"r": revision},
        )
    assert regla in str(error.value.orig)
