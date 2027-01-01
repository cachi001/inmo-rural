"""Aceptación de C-11b: las fotos autorizadas se ven y las revocadas no.

Estas pruebas son la aceptación aprobada de la ficha. No se modifican al implementar.

Fijan, además de lo que dice el contrato:
- La ficha pública lista cada imagen como
  `{SITIO}/api/v1/publico/{slug}/ofertas/{ref}/imagenes/{id}`.
- Ocultar, retirar o reservar se simulan en la base, como en C-09: las acciones son de C-13.
"""

import struct
import zlib
from collections.abc import Iterator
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
from inmorural_api.db.usuarios import TRABAJADOR
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos
from inmorural_comun.base import Grupo, crear_motor
from inmorural_worker.cola import atender, tomar
from inmorural_worker.fotos import PrepararCopia

pytestmark = pytest.mark.integracion

SITIO = "https://inmorural.localhost"
EVIDENCIA = "Folio 31 firmado por el propietario"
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


def png(n: int) -> bytes:
    """Un PNG de 2x2 distinto para cada n."""

    def trozo(tipo: bytes, datos: bytes) -> bytes:
        cuerpo = tipo + datos
        return struct.pack(">I", len(datos)) + cuerpo + struct.pack(">I", zlib.crc32(cuerpo))

    fila = b"\x00" + bytes([n % 256, (n // 256) % 256, 60]) * 2
    return (
        b"\x89PNG\r\n\x1a\n"
        + trozo(b"IHDR", struct.pack(">IIBBBBB", 2, 2, 8, 2, 0, 0, 0))
        + trozo(b"IDAT", zlib.compress(fila * 2))
        + trozo(b"IEND", b"")
    )


class Almacen:
    """Doble en memoria del almacén privado, con la forma del adaptador S3."""

    def __init__(self) -> None:
        self.objetos: dict[str, bytes] = {}

    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        self.objetos[clave] = contenido

    def leer(self, clave: str) -> bytes:
        return self.objetos[clave]

    def borrar(self, clave: str) -> None:
        self.objetos.pop(clave, None)

    def claves(self, prefijo: str = "") -> list[str]:
        return [clave for clave in self.objetos if clave.startswith(prefijo)]


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def almacen(app: FastAPI) -> Almacen:
    doble = Almacen()
    app.state.almacen = doble
    return doble


@pytest.fixture
def cliente(
    app: FastAPI, firmante: Firmante, almacen: Almacen, monkeypatch: pytest.MonkeyPatch
) -> TestClient:
    monkeypatch.setenv("INMORURAL_SITIO", SITIO)
    app.state.clerk = firmante.configuracion()
    return TestClient(app, follow_redirects=False)


@pytest.fixture(scope="module")
def trabajador(base: str, claves: dict[str, str]) -> Iterator[Grupo]:
    motor = crear_motor(usuario=TRABAJADOR, clave=claves[TRABAJADOR], base=base)
    yield Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
    motor.dispose()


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
        self, metodo: str, ruta: str, cuerpo: object = None, version: int | None = None
    ) -> Any:  # noqa: ANN401
        cabeceras = self.firmante.cabeceras(str(self.persona))
        if metodo != "GET":
            cabeceras["Idempotency-Key"] = str(uuid4())
        if version is not None:
            cabeceras["X-Version-Esperada"] = str(version)
        return self.cliente.request(
            metodo, f"/api/v1/agencias/{self.agencia}{ruta}", headers=cabeceras, json=cuerpo
        )

    def subir(self, contenido: bytes, revision: str) -> str:
        cabeceras = self.firmante.cabeceras(str(self.persona)) | {
            "Content-Type": "image/png",
            "Idempotency-Key": str(uuid4()),
            "X-Revision-Id": revision,
        }
        r = self.cliente.post(
            f"/api/v1/agencias/{self.agencia}/archivos", headers=cabeceras, content=contenido
        )
        assert r.status_code == 201, r.text
        return str(r.json()["id"])

    def archivo(self, archivo: str) -> dict[str, Any]:
        r = self.pedir("GET", f"/archivos/{archivo}")
        assert r.status_code == 200, r.text
        return dict(r.json())

    def permiso(self, archivo: str, accion: str) -> Any:  # noqa: ANN401
        version = self.archivo(archivo)["version"]
        cuerpo = {"accion": accion, "evidencia": EVIDENCIA}
        return self.pedir("POST", f"/archivos/{archivo}/permiso", cuerpo, version)

    def oferta(self, oferta: str) -> dict[str, Any]:
        r = self.pedir("GET", f"/ofertas/{oferta}")
        assert r.status_code == 200, r.text
        return dict(r.json())

    def borrador(self, oferta: str, fotos: list[str], **cambios: object) -> Any:  # noqa: ANN401
        version = self.oferta(oferta)["version"]
        cuerpo = COMPLETO | {"fotos": fotos} | cambios
        return self.pedir("PUT", f"/ofertas/{oferta}/borrador", cuerpo, version)

    def revision(self, oferta: str, revision: str) -> dict[str, Any]:
        r = self.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}")
        assert r.status_code == 200, r.text
        return dict(r.json())


def sumar(administrador: Engine, agencia: Agencia, perfil: str) -> UUID:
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
def otra(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    """La encargada de la otra agencia."""
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


class Ensayo:
    """Una oferta de la agencia con su primer borrador y fotos que se cargan y autorizan."""

    def __init__(
        self,
        vendedor: Sesion,
        encargada: Sesion,
        administrador: Engine,
        trabajador: Grupo,
        almacen: Almacen,
        referencia: str,
    ) -> None:
        self.vendedor, self.encargada = vendedor, encargada
        self.administrador, self.trabajador, self.almacen = administrador, trabajador, almacen
        self.referencia = referencia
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
        self.oferta = str(r.json()["id"])
        r = vendedor.pedir("PUT", f"/ofertas/{self.oferta}/borrador", COMPLETO, version=1)
        assert r.status_code == 200, r.text
        self.revision = str(r.json()["id"])
        self.contador = 0

    def foto(self, estado: str = "autorizado", revision: str | None = None) -> str:
        """Una foto subida a la revisión dada (o al primer borrador) y llevada al estado."""
        self.contador += 1
        n = hash((self.referencia, self.contador)) % 60000
        archivo = self.vendedor.subir(png(n), revision or self.revision)
        if estado != "pendiente":
            with self.administrador.connect() as conexion:
                id_ = conexion.execute(
                    text(
                        "SELECT id FROM trabajo WHERE tipo = 'preparar_copia' AND recurso_id = :r"
                    ),
                    {"r": archivo},
                ).scalar_one()
            trabajo = tomar(self.trabajador, self.vendedor.agencia, id_)
            assert trabajo
            atender(self.trabajador, trabajo, {"preparar_copia": PrepararCopia(self.almacen)})
        if estado in ("autorizado", "revocado"):
            assert self.encargada.permiso(archivo, "autorizar").status_code == 200
        if estado == "revocado":
            assert self.encargada.permiso(archivo, "revocar").status_code == 200
        assert self.encargada.archivo(archivo)["estado"] == estado
        return archivo

    def con_fotos(self, fotos: list[str]) -> dict[str, Any]:
        r = self.vendedor.borrador(self.oferta, fotos)
        assert r.status_code == 200, r.text
        return dict(r.json())

    def aprobar(self, revision: str | None = None) -> int:
        """Permiso, envío y aprobación. Devuelve la versión comercial publicada."""
        revision = revision or self.revision
        v = self.vendedor.oferta(self.oferta)["version"]
        r = self.encargada.pedir(
            "PUT", f"/ofertas/{self.oferta}/revisiones/{revision}/difusion", PERMISO, version=v
        )
        assert r.status_code == 200, r.text
        v = r.json()["version_oferta"]
        for quien, accion in ((self.vendedor, "enviar"), (self.encargada, "aprobar")):
            r = quien.pedir(
                "POST",
                f"/ofertas/{self.oferta}/revision",
                {"revision_id": revision, "accion": accion},
                version=v,
            )
            assert r.status_code == 200, r.text
            v = r.json()["version"]
        assert r.json()["visibilidad"] == "publicada"
        return int(r.json()["version_comercial"])

    def nuevo_borrador(self, fotos: list[str]) -> str:
        """Sobre la oferta publicada abre otra revisión con las fotos dadas."""
        r = self.vendedor.borrador(self.oferta, fotos, titulo="Campo La Aurora II")
        assert r.status_code == 200, r.text
        assert r.json()["id"] != self.revision
        return str(r.json()["id"])

    def copia(self, archivo: str) -> bytes:
        with self.administrador.connect() as conexion:
            clave = conexion.execute(
                text("SELECT copia FROM archivo WHERE id = :id"), {"id": archivo}
            ).scalar_one()
        return self.almacen.objetos[clave]


@pytest.fixture
def ensayo(
    vendedor: Sesion,
    encargada: Sesion,
    administrador: Engine,
    trabajador: Grupo,
    almacen: Almacen,
) -> Ensayo:
    return Ensayo(vendedor, encargada, administrador, trabajador, almacen, f"fo-{uuid4().hex[:8]}")


def slug(agencia: Agencia) -> str:
    return f"ensayo-{agencia.id.hex[:12]}"


def ficha(cliente: TestClient, agencia: Agencia, referencia: str) -> Any:  # noqa: ANN401
    return cliente.get(f"/api/v1/publico/{slug(agencia)}/ofertas/{referencia}")


def url(agencia: Agencia, referencia: str, archivo: str) -> str:
    return f"{SITIO}/api/v1/publico/{slug(agencia)}/ofertas/{referencia}/imagenes/{archivo}"


def imagen(cliente: TestClient, agencia: Agencia, referencia: str, archivo: str) -> Any:  # noqa: ANN401
    return cliente.get(url(agencia, referencia, archivo).removeprefix(SITIO))


def asociadas(administrador: Engine, revision: str) -> list[tuple[str, int]]:
    with administrador.connect() as conexion:
        filas = conexion.execute(
            text(
                "SELECT archivo_id, posicion FROM foto_revision WHERE revision_id = :r"
                " ORDER BY posicion"
            ),
            {"r": revision},
        ).all()
    return [(str(f.archivo_id), f.posicion) for f in filas]


def cambiar(administrador: Engine, oferta: str, columna: str, valor: str) -> None:
    """Simula ocultar, retirar o reservar (fichas C-12 y C-13) directo en la base."""
    assert columna in {"visibilidad", "disponibilidad"}
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                f"UPDATE oferta SET {columna} = :valor,"  # noqa: S608
                " version_comercial = version_comercial + 1 WHERE id = :id"
            ),
            {"valor": valor, "id": oferta},
        )


# --- C01 a C04: asociar, ordenar, reusar y vista previa ---


def test_c01_el_borrador_asocia_las_fotos_en_orden(
    ensayo: Ensayo, administrador: Engine, contrato: dict[str, Any]
) -> None:
    a, b, c = ensayo.foto(), ensayo.foto(), ensayo.foto()
    revision = ensayo.con_fotos([a, b, c])
    validador(contrato, "Revision").validate(revision)
    assert revision["contenido"]["fotos"] == [a, b, c]
    assert ensayo.vendedor.revision(ensayo.oferta, ensayo.revision)["contenido"]["fotos"] == [
        a,
        b,
        c,
    ]
    assert asociadas(administrador, ensayo.revision) == [(a, 1), (b, 2), (c, 3)]


def test_c02_reordenar_o_quitar_cambia_la_portada_sin_duplicar(
    ensayo: Ensayo, administrador: Engine
) -> None:
    a, b, c = ensayo.foto(), ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b, c])
    assert ensayo.con_fotos([c, a])["contenido"]["fotos"] == [c, a]
    assert asociadas(administrador, ensayo.revision) == [(c, 1), (a, 2)]
    ensayo.con_fotos([c, a])
    assert asociadas(administrador, ensayo.revision) == [(c, 1), (a, 2)]
    assert ensayo.con_fotos([])["contenido"].get("fotos", []) == []
    assert asociadas(administrador, ensayo.revision) == []


@pytest.mark.parametrize("cambio", ["orden", "quitar", "agregar", "revocar"])
def test_cambiar_fotos_del_borrador_exige_renovar_difusion(ensayo: Ensayo, cambio: str) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    borrador = ensayo.con_fotos([a, b])
    ruta = f"/ofertas/{ensayo.oferta}"
    r = ensayo.encargada.pedir(
        "PUT",
        f"{ruta}/revisiones/{ensayo.revision}/difusion",
        PERMISO,
        version=borrador["version_oferta"],
    )
    assert r.status_code == 200, r.text
    igual = ensayo.con_fotos([a, b])
    assert igual["autorizacion"]["decision"] == "autorizada"
    if cambio == "revocar":
        assert ensayo.encargada.permiso(a, "revocar").status_code == 200
        actual = ensayo.vendedor.revision(ensayo.oferta, ensayo.revision)
    else:
        fotos = [b, a] if cambio == "orden" else [a]
        if cambio == "agregar":
            fotos = [a, b, ensayo.foto()]
        actual = ensayo.con_fotos(fotos)
    envio = ensayo.vendedor.pedir(
        "POST",
        f"{ruta}/revision",
        {"revision_id": ensayo.revision, "accion": "enviar"},
        version=actual["version_oferta"],
    )
    assert envio.status_code == 422, envio.text
    assert "permiso_difusion" in envio.json()["campos"]
    assert not actual.get("autorizacion")
    ensayo.aprobar()


def test_cambiar_fotos_no_levanta_un_bloqueo_del_encargado(ensayo: Ensayo) -> None:
    borrador = ensayo.con_fotos([ensayo.foto()])
    r = ensayo.encargada.pedir(
        "PUT",
        f"/ofertas/{ensayo.oferta}/revisiones/{ensayo.revision}/difusion",
        PERMISO | {"decision": "bloqueada"},
        version=borrador["version_oferta"],
    )
    assert r.status_code == 200, r.text
    assert ensayo.con_fotos([])["autorizacion"]["decision"] == "bloqueada"


def test_c03_una_foto_de_la_aprobada_se_reusa_sin_tocarla(
    ensayo: Ensayo, administrador: Engine
) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b])
    ensayo.aprobar()
    nueva = ensayo.nuevo_borrador([b])
    assert ensayo.vendedor.revision(ensayo.oferta, nueva)["contenido"]["fotos"] == [b]
    assert ensayo.vendedor.revision(ensayo.oferta, ensayo.revision)["contenido"]["fotos"] == [
        a,
        b,
    ]
    assert asociadas(administrador, ensayo.revision) == [(a, 1), (b, 2)]
    assert asociadas(administrador, nueva) == [(b, 1)]


def test_c04_la_vista_previa_trae_las_imagenes_en_orden(
    ensayo: Ensayo, agencias: DosAgencias, contrato: dict[str, Any]
) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([b, a])
    r = ensayo.vendedor.pedir(
        "GET", f"/ofertas/{ensayo.oferta}/revisiones/{ensayo.revision}/previa"
    )
    assert r.status_code == 200, r.text
    validador(contrato, "VistaPrevia").validate(r.json())
    imagenes = r.json()["ficha"]["imagenes"]
    assert [u.rsplit("/", 1)[-1] for u in imagenes] == [b, a]


# --- C05 a C08: ficha pública, revocación y baja ---


def test_c05_la_ficha_publica_entrega_las_copias_en_orden(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias, contrato: dict[str, Any]
) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([b, a])
    ensayo.aprobar()
    r = ficha(cliente, agencias[0], ensayo.referencia)
    assert r.status_code == 200, r.text
    validador(contrato, "VistaPublica").validate(r.json())
    ref = ensayo.referencia
    assert r.json()["imagenes"] == [url(agencias[0], ref, b), url(agencias[0], ref, a)]
    for archivo in (b, a):
        r = imagen(cliente, agencias[0], ref, archivo)
        assert r.status_code == 200, r.text
        assert r.headers["content-type"] == "image/png"
        assert r.content == ensayo.copia(archivo)


def test_c06_revocar_saca_la_foto_de_todas_las_revisiones_y_del_enlace_viejo(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b])
    ensayo.aprobar()
    nueva = ensayo.nuevo_borrador([a])
    viejo = url(agencias[0], ensayo.referencia, a)
    assert imagen(cliente, agencias[0], ensayo.referencia, a).status_code == 200

    assert ensayo.encargada.permiso(a, "revocar").status_code == 200

    aprobada = ensayo.vendedor.revision(ensayo.oferta, ensayo.revision)
    assert aprobada["autorizacion"]["decision"] == "autorizada"
    r = ficha(cliente, agencias[0], ensayo.referencia)
    assert r.status_code == 200, r.text
    assert r.json()["titulo"] == "Campo La Aurora"
    assert r.json()["imagenes"] == [url(agencias[0], ensayo.referencia, b)]
    sin_imagen = cliente.get(viejo.removeprefix(SITIO))
    assert sin_imagen.status_code in {404, 410}
    assert not sin_imagen.headers["content-type"].startswith("image/")
    for revision in (ensayo.revision, nueva):
        assert a not in ensayo.vendedor.revision(ensayo.oferta, revision)["contenido"].get(
            "fotos", []
        )


def test_c07_revocar_caduca_la_respuesta_preparada(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    version = ensayo.aprobar()
    r = ensayo.vendedor.pedir(
        "POST", "/preparaciones", {"oferta_id": ensayo.oferta, "version_oferta": version}
    )
    assert r.status_code == 201, r.text
    preparacion = r.json()["id"]

    assert ensayo.encargada.permiso(a, "revocar").status_code == 200

    leida = ensayo.vendedor.pedir("GET", f"/preparaciones/{preparacion}")
    assert leida.json()["estado"] == "caducada"
    copiar = ensayo.vendedor.pedir(
        "POST", f"/preparaciones/{preparacion}/salida", {"accion": "copiar"}, 1
    )
    assert copiar.status_code == 409
    assert "texto" not in copiar.json()


@pytest.mark.parametrize(
    ("columna", "valor"),
    [("visibilidad", "oculta"), ("visibilidad", "retirada"), ("disponibilidad", "reservada")],
)
def test_c08_ocultar_retirar_o_reservar_corta_la_descarga(
    columna: str,
    valor: str,
    ensayo: Ensayo,
    cliente: TestClient,
    agencias: DosAgencias,
    administrador: Engine,
) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b])
    ensayo.aprobar()
    assert imagen(cliente, agencias[0], ensayo.referencia, a).status_code == 200
    cambiar(administrador, ensayo.oferta, columna, valor)
    for archivo in (a, b):
        r = imagen(cliente, agencias[0], ensayo.referencia, archivo)
        assert r.status_code in {404, 410}, r.text
        assert not r.headers["content-type"].startswith("image/")


# --- Negativos ---


def test_n01_hasta_30_fotos(ensayo: Ensayo, administrador: Engine) -> None:
    fotos = [ensayo.foto() for _ in range(31)]
    assert ensayo.con_fotos(fotos[:30])["contenido"]["fotos"] == fotos[:30]
    assert ensayo.vendedor.borrador(ensayo.oferta, fotos).status_code == 422
    assert [f for f, _ in asociadas(administrador, ensayo.revision)] == fotos[:30]


def test_n02_solo_se_asocian_fotos_autorizadas(ensayo: Ensayo, administrador: Engine) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    for estado in ("pendiente", "listo", "revocado"):
        otra_foto = ensayo.foto(estado)
        assert ensayo.vendedor.borrador(ensayo.oferta, [a, otra_foto]).status_code == 422
    assert asociadas(administrador, ensayo.revision) == [(a, 1)]


def test_n03_fotos_de_otra_oferta_o_agencia_no_se_asocian(
    ensayo: Ensayo,
    vendedor: Sesion,
    encargada: Sesion,
    otra: Sesion,
    agencias: DosAgencias,
    administrador: Engine,
    trabajador: Grupo,
    almacen: Almacen,
) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    otra_oferta = Ensayo(
        vendedor, encargada, administrador, trabajador, almacen, f"fo-{uuid4().hex[:8]}"
    )
    de_otra_oferta = otra_oferta.foto()
    assert ensayo.vendedor.borrador(ensayo.oferta, [a, de_otra_oferta]).status_code in {404, 422}
    ajena = Ensayo(otra, otra, administrador, trabajador, almacen, f"fo-{uuid4().hex[:8]}")
    de_otra_agencia = ajena.foto()
    assert ensayo.vendedor.borrador(ensayo.oferta, [a, de_otra_agencia]).status_code in {404, 422}
    assert asociadas(administrador, ensayo.revision) == [(a, 1)]
    # Tampoco se publica bajo el nombre de la otra agencia.
    ensayo.aprobar()
    assert ficha(ensayo.vendedor.cliente, agencias[1], ensayo.referencia).status_code == 404


def test_n04_una_revision_enviada_o_aprobada_no_cambia_sus_fotos(
    ensayo: Ensayo, administrador: Engine
) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a])
    ensayo.aprobar()
    assert asociadas(administrador, ensayo.revision) == [(a, 1)]
    nueva = ensayo.nuevo_borrador([a, b])
    v = ensayo.vendedor.oferta(ensayo.oferta)["version"]
    r = ensayo.encargada.pedir(
        "PUT", f"/ofertas/{ensayo.oferta}/revisiones/{nueva}/difusion", PERMISO, version=v
    )
    v = r.json()["version_oferta"]
    r = ensayo.vendedor.pedir(
        "POST",
        f"/ofertas/{ensayo.oferta}/revision",
        {"revision_id": nueva, "accion": "enviar"},
        version=v,
    )
    assert r.status_code == 200, r.text
    assert ensayo.vendedor.borrador(ensayo.oferta, [b]).status_code in {409, 422}
    assert asociadas(administrador, nueva) == [(a, 1), (b, 2)]
    assert asociadas(administrador, ensayo.revision) == [(a, 1)]


def test_n05_la_imagen_publica_solo_sale_de_la_revision_publicada(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    a = ensayo.foto()
    suelta = ensayo.foto()  # Autorizada, pero no asociada a la revisión publicada.
    ensayo.con_fotos([a])
    ensayo.aprobar()
    ref = ensayo.referencia
    assert imagen(cliente, agencias[0], ref, a).status_code == 200
    rechazos = [
        imagen(cliente, agencias[0], ref, suelta),
        imagen(cliente, agencias[1], ref, a),
        imagen(cliente, agencias[0], "no-existe", a),
        imagen(cliente, agencias[0], ref, str(uuid4())),
    ]
    for r in rechazos:
        assert r.status_code == 404, r.text
        assert not r.headers["content-type"].startswith("image/")


def test_n07_un_texto_autorizado_se_publica_sin_fotos(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    ensayo.aprobar()
    nueva = ensayo.nuevo_borrador([])
    ensayo.aprobar(nueva)
    r = ficha(cliente, agencias[0], ensayo.referencia)
    assert r.status_code == 200, r.text
    assert r.json()["titulo"] == "Campo La Aurora II"
    assert r.json()["imagenes"] == []
    assert imagen(cliente, agencias[0], ensayo.referencia, a).status_code in {404, 410}


def test_n08_la_imagen_publica_no_admite_cache_compartida_ni_redirige(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    ensayo.aprobar()
    r = imagen(cliente, agencias[0], ensayo.referencia, a)
    assert r.status_code == 200, r.text
    assert "location" not in r.headers
    directivas = {d.strip() for d in r.headers["cache-control"].split(",")}
    assert "no-store" in directivas
    assert "public" not in directivas


def test_la_portada_en_el_catalogo_general_es_de_su_agencia(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    """E04_07 pide las portadas por agencia: cada foto queda con la suya."""
    archivo = ensayo.foto()
    ensayo.con_fotos([archivo])
    ensayo.aprobar()
    r = cliente.get("/api/v1/publico/ofertas", params={"limite": 100})
    assert r.status_code == 200, r.text
    propia = url(agencias[0], ensayo.referencia, archivo)
    con_ella = [i["url"] for i in r.json()["items"] if propia in i["imagenes"]]
    assert [u.split("/")[-2] for u in con_ella] == [slug(agencias[0])]
