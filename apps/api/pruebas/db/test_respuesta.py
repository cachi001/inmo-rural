"""Aceptación de C-09: ficha pública mínima y respuesta copiable, con dos agencias y la base real.

Estas pruebas son la aceptación aprobada de la ficha. No se modifican al implementar.
"""

from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text

import inmorural_api
from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos

pytestmark = pytest.mark.integracion

SITIO = "https://inmorural.localhost"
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
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def cliente(
    app: FastAPI, firmante: Firmante, monkeypatch: pytest.MonkeyPatch
) -> Iterator[TestClient]:
    monkeypatch.setenv("INMORURAL_SITIO", SITIO)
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

    def preparar(self, oferta: str, version: int, clave: UUID | None = None) -> Any:  # noqa: ANN401
        cuerpo = {"oferta_id": oferta, "version_oferta": version}
        return self.pedir("POST", "/preparaciones", cuerpo, clave)

    def preparacion(self, preparacion: str) -> Any:  # noqa: ANN401
        return self.pedir("GET", f"/preparaciones/{preparacion}")

    def salida(self, preparacion: str, accion: str, version: int, clave: UUID | None = None) -> Any:  # noqa: ANN401
        ruta = f"/preparaciones/{preparacion}/salida"
        return self.pedir("POST", ruta, {"accion": accion}, clave, version)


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


def slug(agencia: Agencia) -> str:
    return f"ensayo-{agencia.id.hex[:12]}"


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


def publicar(vendedor: Sesion, encargada: Sesion, referencia: str) -> tuple[str, int]:
    """Oferta publicada y disponible. Devuelve la oferta y su versión comercial."""
    bien = vendedor.pedir(
        "POST", "/inmuebles", {"codigo": referencia, "tipo": "campo", "fuente": "Panel"}
    )
    assert bien.status_code == 201, bien.text
    r = vendedor.pedir(
        "POST",
        "/ofertas",
        {"inmueble_id": bien.json()["id"], "referencia": referencia, "operacion": "venta"},
    )
    assert r.status_code == 201, r.text
    oferta = r.json()["id"]
    r = vendedor.pedir("PUT", f"/ofertas/{oferta}/borrador", COMPLETO, version=1)
    assert r.status_code == 200, r.text
    revision = r.json()["id"]
    r = encargada.pedir(
        "PUT", f"/ofertas/{oferta}/revisiones/{revision}/difusion", PERMISO, version=2
    )
    assert r.status_code == 200, r.text
    for quien, accion, version in ((vendedor, "enviar", 3), (encargada, "aprobar", 4)):
        r = quien.pedir(
            "POST",
            f"/ofertas/{oferta}/revision",
            {"revision_id": revision, "accion": accion},
            version=version,
        )
        assert r.status_code == 200, r.text
    publicada = r.json()
    assert publicada["visibilidad"] == "publicada"
    return oferta, int(publicada["version_comercial"])


def republicar(
    vendedor: Sesion,
    encargada: Sesion,
    oferta: str,
    titulo: str,
    precio: dict[str, Any] = COMPLETO["precio"],
) -> int:
    """Aprueba otra revisión con otro título: cambia lo publicado y su versión comercial."""
    actual = vendedor.pedir("GET", f"/ofertas/{oferta}").json()
    r = vendedor.pedir(
        "PUT",
        f"/ofertas/{oferta}/borrador",
        COMPLETO | {"titulo": titulo, "precio": precio},
        version=actual["version"],
    )
    assert r.status_code == 200, r.text
    revision, v = r.json()["id"], r.json()["version_oferta"]
    r = encargada.pedir(
        "PUT", f"/ofertas/{oferta}/revisiones/{revision}/difusion", PERMISO, version=v
    )
    assert r.status_code == 200, r.text
    v = r.json()["version_oferta"]
    for quien, accion in ((vendedor, "enviar"), (encargada, "aprobar")):
        r = quien.pedir(
            "POST",
            f"/ofertas/{oferta}/revision",
            {"revision_id": revision, "accion": accion},
            version=v,
        )
        assert r.status_code == 200, r.text
        v = r.json()["version"]
    return int(r.json()["version_comercial"])


def cambiar(administrador: Engine, oferta: str, columna: str, valor: str) -> None:
    """Simula una ocultación, retiro o reserva (fichas C-12 y C-13) directo en la base real."""
    assert columna in {"visibilidad", "disponibilidad"}
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                f"UPDATE oferta SET {columna} = :valor,"  # noqa: S608
                " version_comercial = version_comercial + 1 WHERE id = :id"
            ),
            {"valor": valor, "id": oferta},
        )


def preparada(sesion: Sesion, oferta: str, version: int) -> dict[str, Any]:
    r = sesion.preparar(oferta, version)
    assert r.status_code == 201, r.text
    return dict(r.json())


def sin_contenido(cuerpo: dict[str, Any]) -> None:
    for campo in ("texto", "url", "enlace"):
        assert campo not in cuerpo


def ficha(cliente: TestClient, agencia: str, referencia: str) -> Any:  # noqa: ANN401
    return cliente.get(f"/api/v1/publico/{agencia}/ofertas/{referencia}")


# --- C01 a C04: preparar, recuperar, copiar y cancelar ---


def test_c01_preparar_devuelve_texto_y_enlace(
    vendedor: Sesion, encargada: Sesion, agencias: DosAgencias, contrato: dict[str, Any]
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-014")
    antes = datetime.now(UTC)
    r = vendedor.preparar(oferta, version)
    assert r.status_code == 201, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "PreparacionCreada").validate(r.json())
    cuerpo = r.json()
    assert cuerpo["estado"] == "preparada"
    assert cuerpo["version"] == 1
    assert cuerpo["version_oferta"] == version
    url = f"{SITIO}/{slug(agencias[0])}/la-014"
    assert cuerpo["url"] == url
    assert "Campo La Aurora" in cuerpo["texto"]
    assert "la-014" in cuerpo["texto"]
    assert url in cuerpo["texto"]
    assert not cuerpo["texto"].lower().startswith("hola")
    vence = datetime.fromisoformat(cuerpo["vence_en"])
    assert antes + timedelta(minutes=29) <= vence <= antes + timedelta(minutes=31)


def test_c02_el_autor_recupera_la_misma_preparacion(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-015")
    creada = preparada(vendedor, oferta, version)
    r = vendedor.preparacion(creada["id"])
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Preparacion").validate(r.json())
    assert r.json()["estado"] == "preparada"
    assert (r.json()["texto"], r.json()["url"]) == (creada["texto"], creada["url"])


def test_c03_copiar_habilita_el_texto_revisado(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-016")
    creada = preparada(vendedor, oferta, version)
    r = vendedor.salida(creada["id"], "copiar", 1)
    assert r.status_code == 200, r.text
    validador(contrato, "Habilitacion").validate(r.json())
    habilitada = r.json()
    assert habilitada["estado"] == "habilitada"
    assert habilitada["preparacion_id"] == creada["id"]
    assert habilitada["version"] == 2
    assert habilitada["texto"] == creada["texto"]
    assert habilitada["enlace"] == creada["url"]
    leida = vendedor.preparacion(creada["id"]).json()
    assert leida["estado"] == "habilitada"
    assert leida["texto"] == creada["texto"]


def test_c04_cancelar_no_entrega_contenido(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-017")
    creada = preparada(vendedor, oferta, version)
    r = vendedor.salida(creada["id"], "cancelar", 1)
    assert r.status_code == 200, r.text
    validador(contrato, "Habilitacion").validate(r.json())
    assert r.json()["estado"] == "cancelada"
    sin_contenido(r.json())
    leida = vendedor.preparacion(creada["id"]).json()
    assert leida["estado"] == "cancelada"
    sin_contenido(leida)
    assert vendedor.salida(creada["id"], "copiar", r.json()["version"]).status_code == 409


# --- C05 a C08: vigencia, versión y repetición ---


def test_c05_oferta_cambiada_entre_preparar_y_copiar(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-018")
    creada = preparada(vendedor, oferta, version)
    republicar(vendedor, encargada, oferta, "Campo La Aurora II")

    leida = vendedor.preparacion(creada["id"])
    assert leida.status_code == 200, leida.text
    validador(contrato, "Preparacion").validate(leida.json())
    assert leida.json()["estado"] == "caducada"
    sin_contenido(leida.json())

    clave = uuid4()
    for _ in range(2):  # Ni siquiera repitiendo la misma clave.
        r = vendedor.salida(creada["id"], "copiar", 1, clave)
        assert r.status_code == 409, r.text
        sin_contenido(r.json())
        assert "Campo La Aurora" not in r.text


def test_c06_version_comercial_desfasada_da_409(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, version = publicar(vendedor, encargada, "la-019")
    r = vendedor.preparar(oferta, version - 1)
    assert r.status_code == 409, r.text
    sin_contenido(r.json())


def test_c07_misma_clave_misma_intencion_no_duplica(
    vendedor: Sesion, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-020")
    clave = uuid4()
    primera = vendedor.preparar(oferta, version, clave)
    segunda = vendedor.preparar(oferta, version, clave)
    assert primera.status_code == segunda.status_code == 201
    assert primera.json()["id"] == segunda.json()["id"]
    assert primera.json()["vence_en"] == segunda.json()["vence_en"]
    with administrador.connect() as conexion:
        cuantas = conexion.execute(
            text("SELECT count(*) FROM preparacion WHERE oferta_id = :o"), {"o": oferta}
        ).scalar_one()
    assert cuantas == 1
    otra_intencion = vendedor.preparar(oferta, version + 1, clave)
    assert otra_intencion.status_code == 409


def test_c08_vencida_se_proyecta_caducada_sin_escribir(
    vendedor: Sesion, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-021")
    creada = preparada(vendedor, oferta, version)
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE preparacion SET vence_en = now() - interval '1 minute' WHERE id = :id"),
            {"id": creada["id"]},
        )
    leida = vendedor.preparacion(creada["id"]).json()
    assert leida["estado"] == "caducada"
    sin_contenido(leida)
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text("SELECT estado, version FROM preparacion WHERE id = :id"), {"id": creada["id"]}
        ).one()
    assert (fila.estado, fila.version) == ("preparada", 1)
    r = vendedor.salida(creada["id"], "copiar", 1)
    assert r.status_code == 409
    sin_contenido(r.json())


# --- C09 y C10: ficha pública mínima ---


def test_c09_ficha_publica_de_una_oferta_publicada(
    vendedor: Sesion,
    encargada: Sesion,
    agencias: DosAgencias,
    cliente: TestClient,
    contrato: dict[str, Any],
) -> None:
    publicar(vendedor, encargada, "la-022")
    r = ficha(cliente, slug(agencias[0]), "la-022")
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "VistaPublica").validate(r.json())
    cuerpo = r.json()
    assert cuerpo["referencia"] == "la-022"
    assert cuerpo["estado"] == "disponible"
    assert cuerpo["titulo"] == "Campo La Aurora"
    assert cuerpo["url"] == f"{SITIO}/{slug(agencias[0])}/la-022"
    assert cuerpo["contacto"] == "canal"


def test_c10_la_ficha_publica_respeta_visibilidad_y_disponibilidad(
    vendedor: Sesion,
    encargada: Sesion,
    agencias: DosAgencias,
    cliente: TestClient,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    propia = slug(agencias[0])
    # Borrador: la oferta sembrada nunca se publicó.
    assert ficha(cliente, propia, "campo-1").status_code == 404
    assert ficha(cliente, "no-existe", "la-022").status_code == 404

    oculta, _ = publicar(vendedor, encargada, "la-023")
    cambiar(administrador, oculta, "visibilidad", "oculta")
    assert ficha(cliente, propia, "la-023").status_code == 404

    retirada, _ = publicar(vendedor, encargada, "la-024")
    cambiar(administrador, retirada, "visibilidad", "retirada")
    r = ficha(cliente, propia, "la-024")
    assert r.status_code == 410
    assert "Campo La Aurora" not in r.text

    reservada, _ = publicar(vendedor, encargada, "la-025")
    cambiar(administrador, reservada, "disponibilidad", "reservada")
    r = ficha(cliente, propia, "la-025")
    assert r.status_code == 200, r.text
    validador(contrato, "Antecedente").validate(r.json())
    assert r.json()["estado"] == "reservada"
    assert "titulo" not in r.json()


# --- Negativos ---


def test_n01_otra_agencia_no_prepara_ni_lee(
    vendedor: Sesion, encargada: Sesion, otra: Sesion, agencias: DosAgencias, cliente: TestClient
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-026")
    creada = preparada(vendedor, oferta, version)
    assert otra.preparar(oferta, version).status_code == 404
    assert otra.preparacion(creada["id"]).status_code == 404
    assert otra.salida(creada["id"], "copiar", 1).status_code == 404
    # La ficha pública de una agencia no aparece bajo el nombre de la otra.
    assert ficha(cliente, slug(agencias[1]), "la-026").status_code == 404


def test_n02_solo_el_autor_ve_y_usa_su_preparacion(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, version = publicar(vendedor, encargada, "la-027")
    creada = preparada(vendedor, oferta, version)
    assert encargada.preparacion(creada["id"]).status_code == 404
    assert encargada.salida(creada["id"], "copiar", 1).status_code == 404


def test_n03_el_colaborador_no_prepara(
    vendedor: Sesion, encargada: Sesion, colaborador: Sesion
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-028")
    assert colaborador.preparar(oferta, version).status_code == 403


def test_n04_sin_destinatario_ni_campos_extra(
    vendedor: Sesion, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-029")
    cuerpo = {"oferta_id": oferta, "version_oferta": version, "destinatario": "+54 9 11 0000"}
    assert vendedor.pedir("POST", "/preparaciones", cuerpo).status_code == 400
    with administrador.connect() as conexion:
        cuantas = conexion.execute(
            text("SELECT count(*) FROM preparacion WHERE oferta_id = :o"), {"o": oferta}
        ).scalar_one()
    assert cuantas == 0
    creada = preparada(vendedor, oferta, version)
    ruta = f"/preparaciones/{creada['id']}/salida"
    for extra in ({"canal": "whatsapp"}, {"saludo": "Hola"}, {"destinatario": "Ana"}):
        r = vendedor.pedir("POST", ruta, {"accion": "copiar"} | extra, version=1)
        assert r.status_code == 400, extra
    assert vendedor.preparacion(creada["id"]).json()["estado"] == "preparada"


def test_n05_una_habilitada_tambien_caduca(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, version = publicar(vendedor, encargada, "la-030")
    creada = preparada(vendedor, oferta, version)
    clave = uuid4()
    assert vendedor.salida(creada["id"], "copiar", 1, clave).status_code == 200
    republicar(vendedor, encargada, oferta, "Campo La Aurora II")
    leida = vendedor.preparacion(creada["id"]).json()
    assert leida["estado"] == "caducada"
    sin_contenido(leida)
    r = vendedor.salida(creada["id"], "copiar", 2, clave)  # Misma clave original.
    assert r.status_code == 409
    sin_contenido(r.json())


def test_n06_no_se_prepara_una_oferta_no_elegible(
    vendedor: Sesion, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-031")
    cambiar(administrador, oferta, "disponibilidad", "reservada")
    r = vendedor.preparar(oferta, version + 1)
    assert r.status_code == 422, r.text
    sin_contenido(r.json())

    borrador = vendedor.pedir(
        "POST", "/inmuebles", {"codigo": "la-032", "tipo": "campo", "fuente": "Panel"}
    )
    r = vendedor.pedir(
        "POST",
        "/ofertas",
        {"inmueble_id": borrador.json()["id"], "referencia": "la-032", "operacion": "venta"},
    )
    nueva = r.json()
    r = vendedor.preparar(nueva["id"], nueva["version_comercial"])
    assert r.status_code == 422, r.text


def test_n07_una_oferta_oculta_despues_de_preparar_no_se_copia(
    vendedor: Sesion, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-033")
    creada = preparada(vendedor, oferta, version)
    cambiar(administrador, oferta, "visibilidad", "oculta")
    r = vendedor.salida(creada["id"], "copiar", 1)
    assert r.status_code == 409
    sin_contenido(r.json())


# --- C-19b: un cambio desde otra sesión y la conciliación de un intento ---
#
# La reserva, el retiro y el precio pasan por sus propias operaciones, hechas por otra persona.


def reservar_desde_otra(vendedor: Sesion, encargada: Sesion, oferta: str) -> None:
    version = vendedor.pedir("GET", f"/ofertas/{oferta}").json()["version"]
    r = encargada.pedir(
        "POST", f"/ofertas/{oferta}/reservas", {"confirmado": True}, version=version
    )
    assert r.status_code == 200, r.text


def retirar_desde_otra(vendedor: Sesion, encargada: Sesion, oferta: str) -> None:
    version = vendedor.pedir("GET", f"/ofertas/{oferta}").json()["version"]
    cuerpo = {"accion": "retirar", "motivo": "Lo pidió el propietario"}
    r = encargada.pedir("POST", f"/ofertas/{oferta}/visibilidad", cuerpo, version=version)
    assert r.status_code == 200, r.text


def cambiar_precio_desde_otra(vendedor: Sesion, encargada: Sesion, oferta: str) -> None:
    precio = COMPLETO["precio"] | {"importe": "8100.00"}
    republicar(vendedor, encargada, oferta, COMPLETO["titulo"], precio)


CAMBIOS = {
    "reserva": reservar_desde_otra,
    "retiro": retirar_desde_otra,
    "precio": cambiar_precio_desde_otra,
}


@pytest.mark.parametrize("cambio", CAMBIOS)
def test_un_cambio_de_otra_sesion_bloquea_la_copia(
    cambio: str, vendedor: Sesion, encargada: Sesion
) -> None:
    oferta, version = publicar(vendedor, encargada, f"la-{cambio}")
    sin_copiar = preparada(vendedor, oferta, version)
    ya_copiada = preparada(vendedor, oferta, version)
    clave = uuid4()
    assert vendedor.salida(ya_copiada["id"], "copiar", 1, clave).status_code == 200

    CAMBIOS[cambio](vendedor, encargada, oferta)

    # Copiar por primera vez, repetir la clave que ya había salido bien y copiar otra vez.
    for preparacion, esperada, intento in (
        (sin_copiar["id"], 1, uuid4()),
        (ya_copiada["id"], 1, clave),
        (ya_copiada["id"], 2, uuid4()),
    ):
        r = vendedor.salida(preparacion, "copiar", esperada, intento)
        assert r.status_code == 409, r.text
        sin_contenido(r.json())
        assert "Campo La Aurora" not in r.text
        leida = vendedor.preparacion(preparacion).json()
        assert leida["estado"] == "caducada"
        sin_contenido(leida)


def test_conciliar_preparar_y_copiar_no_crea_un_segundo_efecto(
    vendedor: Sesion,
    encargada: Sesion,
    otra: Sesion,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    oferta, version = publicar(vendedor, encargada, "la-conciliar")
    de_preparar, de_copiar = uuid4(), uuid4()
    # Antes de llegar, la clave no se conoce: eso no prueba que haya fallado.
    assert vendedor.pedir("GET", f"/comandos/{de_preparar}").status_code == 404
    creada = vendedor.preparar(oferta, version, de_preparar).json()
    assert vendedor.salida(creada["id"], "copiar", 1, de_copiar).status_code == 200

    for clave, operacion, codigo, resultante in (
        (de_preparar, "E04_04", 201, 1),
        (de_copiar, "E04_06", 200, 2),
    ):
        r = vendedor.pedir("GET", f"/comandos/{clave}")
        assert r.status_code == 200, r.text
        validador(contrato, "Resultado").validate(r.json())
        assert r.json() == {
            "estado": "confirmado",
            "operacion": operacion,
            "recurso_id": creada["id"],
            "codigo": codigo,
            "version_resultado": resultante,
        }
        # El comando es de quien lo mandó, en su agencia.
        assert encargada.pedir("GET", f"/comandos/{clave}").status_code == 404
        assert otra.pedir("GET", f"/comandos/{clave}").status_code == 404

    assert vendedor.salida(creada["id"], "copiar", 1, de_copiar).json()["version"] == 2
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text(
                "SELECT count(*) AS cuantas, max(version) AS version FROM preparacion"
                " WHERE oferta_id = :o"
            ),
            {"o": oferta},
        ).one()
    assert (fila.cuantas, fila.version) == (1, 2)

    # Confirmado, pero la oferta cambió después: conciliar no recupera el texto.
    reservar_desde_otra(vendedor, encargada, oferta)
    assert vendedor.pedir("GET", f"/comandos/{de_copiar}").json()["estado"] == "confirmado"
    r = vendedor.salida(creada["id"], "copiar", 1, de_copiar)
    assert r.status_code == 409
    sin_contenido(r.json())
    sin_contenido(vendedor.preparacion(creada["id"]).json())
