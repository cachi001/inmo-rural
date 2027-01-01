"""Aceptación de C-11a: una foto se guarda en privado y se procesa una sola vez.

Estas pruebas son la aceptación aprobada de la ficha. No se modifican al implementar.

Fijan tres puntos de contacto con el código:
- La API toma el almacén de objetos de `app.state.almacen`.
- El trabajador expone `inmorural_worker.fotos.PrepararCopia(almacen)`, la tarea `preparar_copia`.
- `inmorural_worker.fotos.huerfanos(grupo, almacen, agencia)` nombra los objetos sin registro.

El almacén de acá es un doble en memoria con la misma forma que el adaptador S3.
"""

import base64
import importlib
import importlib.util
import struct
import zlib
from collections.abc import Callable, Iterator
from types import ModuleType
from typing import Any
from urllib.parse import quote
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

pytestmark = pytest.mark.integracion

METADATO = b"METADATO-PRIVADO"
LIMITE_DE_BYTES = 10 * 1024 * 1024
EVIDENCIA = "Folio 22 firmado por el propietario"
# JPEG de 8x8 con METADATO en la descripción y el autor (EXIF).
JPEG = base64.b64decode(
    "/9j/4AAQSkZJRgABAQAAAQABAAD/4QBSRXhpZgAATU0AKgAAAAgAAgEOAAIAAAARAAAAJgE7AAIAAAARAAAAOAAAAABN"
    "RVRBREFUTy1QUklWQURPAABNRVRBREFUTy1QUklWQURPAAD/2wBDAAYEBQYFBAYGBQYHBwYIChAKCgkJChQODwwQFxQY"
    "GBcUFhYaHSUfGhsjHBYWICwgIyYnKSopGR8tMC0oMCUoKSj/2wBDAQcHBwoIChMKChMoGhYaKCgoKCgoKCgoKCgoKCgo"
    "KCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCj/wAARCAAIAAgDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEA"
    "AAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS"
    "0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKT"
    "lJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEA"
    "AwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEI"
    "FEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6"
    "goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3"
    "+Pn6/9oADAMBAAIRAxEAPwDPooor5o8o/9k="
)
ARCHIVO = {"id", "tipo", "bytes", "estado", "version"}


def png(color: int) -> bytes:
    """PNG de 2x2 con METADATO en un bloque de texto. Cada color da otro contenido."""

    def trozo(tipo: bytes, datos: bytes) -> bytes:
        cuerpo = tipo + datos
        return struct.pack(">I", len(datos)) + cuerpo + struct.pack(">I", zlib.crc32(cuerpo))

    fila = b"\x00" + bytes([color % 256, 120, 60]) * 2
    return (
        b"\x89PNG\r\n\x1a\n"
        + trozo(b"IHDR", struct.pack(">IIBBBBB", 2, 2, 8, 2, 0, 0, 0))
        + trozo(b"tEXt", b"Comment\x00" + METADATO)
        + trozo(b"IDAT", zlib.compress(fila * 2))
        + trozo(b"IEND", b"")
    )


class Almacen:
    """Doble en memoria del almacén privado. `al_leer` simula algo que pasa mientras se procesa."""

    def __init__(self) -> None:
        self.objetos: dict[str, bytes] = {}
        self.al_leer: Callable[[], None] | None = None

    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        self.objetos[clave] = contenido

    def leer(self, clave: str) -> bytes:
        if self.al_leer:
            accion, self.al_leer = self.al_leer, None
            accion()
        return self.objetos[clave]

    def borrar(self, clave: str) -> None:
        self.objetos.pop(clave, None)

    def claves(self, prefijo: str = "") -> list[str]:
        return [clave for clave in self.objetos if clave.startswith(prefijo)]


def fotos() -> ModuleType:
    assert importlib.util.find_spec("inmorural_worker.fotos"), "falta inmorural_worker.fotos"
    return importlib.import_module("inmorural_worker.fotos")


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
def cliente(app: FastAPI, firmante: Firmante, almacen: Almacen) -> TestClient:
    app.state.clerk = firmante.configuracion()
    return TestClient(app)


@pytest.fixture(scope="module")
def trabajadores(base: str, claves: dict[str, str]) -> Iterator[tuple[Grupo, Grupo]]:
    def uno() -> Grupo:
        motor = crear_motor(usuario=TRABAJADOR, clave=claves[TRABAJADOR], base=base)
        return Grupo(motor, conexiones=1, cola=0, solo_lectura=False)

    dos = uno(), uno()
    yield dos
    for grupo in dos:
        grupo.motor.dispose()


@pytest.fixture
def trabajador(trabajadores: tuple[Grupo, Grupo]) -> Grupo:
    return trabajadores[0]


class Sesion:
    """Pedidos de una persona dentro de una agencia."""

    def __init__(
        self, cliente: TestClient, firmante: Firmante, agencia: UUID, persona: UUID
    ) -> None:
        self.cliente = cliente
        self.firmante = firmante
        self.agencia = agencia
        self.persona = persona

    def ruta(self, resto: str = "") -> str:
        return f"/api/v1/agencias/{self.agencia}/archivos{resto}"

    def subir(
        self,
        contenido: bytes,
        revision: UUID | None,
        tipo: str = "image/png",
        clave: UUID | None = None,
        con_clave: bool = True,
        nombre: str | None = None,
    ) -> Any:  # noqa: ANN401
        cabeceras = self.firmante.cabeceras(str(self.persona)) | {"Content-Type": tipo}
        if nombre is not None:
            cabeceras["X-Nombre-Archivo"] = nombre
        if con_clave:
            cabeceras["Idempotency-Key"] = str(clave or uuid4())
        if revision is not None:
            cabeceras["X-Revision-Id"] = str(revision)
        return self.cliente.post(self.ruta(), headers=cabeceras, content=contenido)

    def leer(self, resto: str = "") -> Any:  # noqa: ANN401
        return self.cliente.get(
            self.ruta(resto), headers=self.firmante.cabeceras(str(self.persona))
        )

    def permiso(self, archivo: str, accion: str, version: int, evidencia: str = EVIDENCIA) -> Any:  # noqa: ANN401
        cabeceras = self.firmante.cabeceras(str(self.persona)) | {
            "Idempotency-Key": str(uuid4()),
            "X-Version-Esperada": str(version),
        }
        cuerpo = {"accion": accion, "evidencia": evidencia}
        return self.cliente.post(self.ruta(f"/{archivo}/permiso"), headers=cabeceras, json=cuerpo)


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


def borrador(administrador: Engine, agencia: Agencia, estado: str = "borrador") -> UUID:
    """Otra oferta de la misma agencia, con una revisión abierta en el estado pedido."""
    inmueble, oferta, revision = uuid4(), uuid4(), uuid4()
    valores = {
        "a": agencia.id,
        "i": inmueble,
        "o": oferta,
        "r": revision,
        "m": agencia.membresia,
        "e": estado,
        "ref": f"foto-{oferta.hex[:8]}",
    }
    with administrador.begin() as conexion:
        for orden in (
            "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
            " VALUES (:a, :i, 'campo', :ref, 'inventada')",
            "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
            " disponibilidad) VALUES (:a, :o, :i, :ref, 'venta', 'borrador', 'disponible')",
            "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id,"
            " precio_tipo) VALUES (:a, :r, :o, 1, :e, :m, 'pendiente')",
        ):
            conexion.execute(text(orden), valores)
    return revision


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


def fila(administrador: Engine, archivo: str) -> Any:  # noqa: ANN401
    with administrador.connect() as conexion:
        return conexion.execute(text("SELECT * FROM archivo WHERE id = :id"), {"id": archivo}).one()


def efectos(administrador: Engine, agencia: UUID) -> tuple[int, int]:
    """Archivos y tareas de copia de la agencia."""
    with administrador.connect() as conexion:
        archivos = conexion.execute(
            text("SELECT count(*) FROM archivo WHERE agencia_id = :a"), {"a": agencia}
        ).scalar_one()
        trabajos = conexion.execute(
            text("SELECT count(*) FROM trabajo WHERE agencia_id = :a AND tipo = 'preparar_copia'"),
            {"a": agencia},
        ).scalar_one()
    return archivos, trabajos


def trabajo_de(administrador: Engine, archivo: str) -> UUID:
    with administrador.connect() as conexion:
        id_: UUID = conexion.execute(
            text("SELECT id FROM trabajo WHERE tipo = 'preparar_copia' AND recurso_id = :r"),
            {"r": archivo},
        ).scalar_one()
    return id_


def vencer(administrador: Engine, id_: UUID) -> None:
    with administrador.begin() as conexion:
        conexion.execute(text("UPDATE trabajo SET disponible_en = now() WHERE id = :i"), {"i": id_})


def procesar(
    administrador: Engine, trabajador: Grupo, almacen: Almacen, agencia: UUID, archivo: str
) -> None:
    trabajo = tomar(trabajador, agencia, trabajo_de(administrador, archivo))
    assert trabajo, "la tarea de copia no estaba disponible"
    atender(trabajador, trabajo, {"preparar_copia": fotos().PrepararCopia(almacen)})


def subido(sesion: Sesion, revision: UUID, contenido: bytes, tipo: str = "image/png") -> str:
    r = sesion.subir(contenido, revision, tipo)
    assert r.status_code == 201, r.text
    return str(r.json()["id"])


def listo(
    administrador: Engine,
    trabajador: Grupo,
    almacen: Almacen,
    sesion: Sesion,
    revision: UUID,
    contenido: bytes = JPEG,
    tipo: str = "image/jpeg",
) -> str:
    archivo = subido(sesion, revision, contenido, tipo)
    procesar(administrador, trabajador, almacen, sesion.agencia, archivo)
    assert sesion.leer(f"/{archivo}").json()["estado"] == "listo"
    return archivo


# --- C01 a C03: recibir, repetir y consultar ---


def test_c01_subir_registra_archivo_comando_y_tarea_juntos(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    contenido = png(1)
    r = encargada.subir(contenido, agencias[0].revision)
    assert r.status_code == 201, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Archivo").validate(r.json())
    cuerpo = r.json()
    assert set(cuerpo) == ARCHIVO
    assert (cuerpo["estado"], cuerpo["version"]) == ("pendiente", 1)
    assert (cuerpo["tipo"], cuerpo["bytes"]) == ("image/png", len(contenido))

    guardado = fila(administrador, cuerpo["id"])
    assert guardado.revision_origen_id == agencias[0].revision
    assert guardado.copia is None and guardado.derecho is None
    assert almacen.objetos[guardado.clave] == contenido
    with administrador.connect() as conexion:
        tarea = conexion.execute(
            text("SELECT comando_id, estado FROM trabajo WHERE recurso_id = :r"),
            {"r": cuerpo["id"]},
        ).one()
        comando = conexion.execute(
            text("SELECT operacion, estado, recurso_id FROM comando WHERE id = :c"),
            {"c": tarea.comando_id},
        ).one()
    assert tarea.estado == "pendiente"
    assert (comando.operacion, comando.estado) == ("E07_01", "confirmado")
    assert str(comando.recurso_id) == cuerpo["id"]


def test_c02_repetir_clave_y_contenido_no_duplica(
    encargada: Sesion, agencias: DosAgencias, administrador: Engine
) -> None:
    clave, contenido = uuid4(), png(2)
    primera = encargada.subir(contenido, agencias[0].revision, clave=clave)
    segunda = encargada.subir(contenido, agencias[0].revision, clave=clave)
    assert primera.status_code == segunda.status_code == 201, segunda.text
    assert primera.json() == segunda.json()
    assert efectos(administrador, agencias[0].id) == (1, 1)


def test_c03_listar_y_consultar_sin_claves_de_almacenamiento(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    pendiente = subido(encargada, agencias[0].revision, png(3))
    preparado = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)

    r = encargada.leer()
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "PaginaArchivo").validate(r.json())
    estados = {item["id"]: item["estado"] for item in r.json()["items"]}
    assert estados == {pendiente: "pendiente", preparado: "listo"}

    for archivo in (pendiente, preparado):
        r = encargada.leer(f"/{archivo}")
        assert r.status_code == 200, r.text
        assert r.headers["cache-control"] == "no-store"
        validador(contrato, "Archivo").validate(r.json())
        assert set(r.json()) == ARCHIVO
        guardado = fila(administrador, archivo)
        for clave in (guardado.clave, guardado.copia):
            if clave:
                assert clave not in r.text
                assert clave not in encargada.leer().text


# --- C04 y C05: la copia depurada ---


def test_c04_el_trabajador_deja_una_sola_copia_depurada(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    for contenido, tipo, firma in (
        (JPEG, "image/jpeg", b"\xff\xd8\xff"),
        (png(4), "image/png", b"\x89PNG"),
    ):
        archivo = subido(encargada, agencias[0].revision, contenido, tipo)
        procesar(administrador, trabajador, almacen, agencias[0].id, archivo)

        leido = encargada.leer(f"/{archivo}").json()
        assert (leido["estado"], leido["version"], leido["tipo"]) == ("listo", 2, tipo)
        guardado = fila(administrador, archivo)
        assert guardado.copia and guardado.copia != guardado.clave
        assert almacen.objetos[guardado.clave] == contenido
        copia = almacen.objetos[guardado.copia]
        assert copia.startswith(firma)
        assert METADATO not in copia
        assert copia != contenido
    # Dos originales y dos copias: nada más.
    assert len(almacen.objetos) == 4


def test_c05_el_contenido_es_la_copia_y_nunca_el_original(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    sin_procesar = subido(encargada, agencias[0].revision, png(5))
    assert encargada.leer(f"/{sin_procesar}/contenido").status_code == 404

    archivo = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    r = encargada.leer(f"/{archivo}/contenido")
    assert r.status_code == 200, r.text
    assert r.headers["content-type"] == "image/jpeg"
    assert r.headers["cache-control"] == "no-store"
    assert r.content == almacen.objetos[fila(administrador, archivo).copia]
    assert r.content != JPEG
    assert METADATO not in r.content


# --- C06 a C09: permiso, revocación e intentos ---


def test_c06_la_encargada_autoriza_desde_listo_con_evidencia(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    pendiente = subido(encargada, agencias[0].revision, png(6))
    r = encargada.permiso(pendiente, "autorizar", 1)
    assert r.status_code in {409, 422}, r.text
    assert fila(administrador, pendiente).estado == "pendiente"

    archivo = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    r = encargada.permiso(archivo, "autorizar", 2)
    assert r.status_code == 200, r.text
    validador(contrato, "Archivo").validate(r.json())
    assert (r.json()["estado"], r.json()["version"]) == ("autorizado", 3)
    assert fila(administrador, archivo).derecho == EVIDENCIA
    assert encargada.leer(f"/{archivo}/contenido").status_code == 200


def test_c07_revocar_desde_pendiente_listo_o_autorizado(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    pendiente = subido(encargada, agencias[0].revision, png(7))
    preparado = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    autorizado = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    assert encargada.permiso(autorizado, "autorizar", 2).status_code == 200

    for archivo, version in ((pendiente, 1), (preparado, 2), (autorizado, 3)):
        r = encargada.permiso(archivo, "revocar", version)
        assert r.status_code == 200, r.text
        assert (r.json()["estado"], r.json()["version"]) == ("revocado", version + 1)
        assert encargada.leer(f"/{archivo}/contenido").status_code == 404

    # La revocada en pendiente no se procesa después, si es que su tarea sigue disponible.
    trabajo = tomar(trabajador, agencias[0].id, trabajo_de(administrador, pendiente))
    if trabajo:
        atender(trabajador, trabajo, {"preparar_copia": fotos().PrepararCopia(almacen)})
    assert fila(administrador, pendiente).estado == "revocado"
    assert fila(administrador, pendiente).copia is None


def test_c08_revocar_mientras_se_procesa_impide_confirmar(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    archivo = subido(encargada, agencias[0].revision, JPEG, "image/jpeg")
    original = fila(administrador, archivo).clave
    revocada: list[int] = []
    almacen.al_leer = lambda: revocada.append(encargada.permiso(archivo, "revocar", 1).status_code)

    procesar(administrador, trabajador, almacen, agencias[0].id, archivo)

    assert revocada == [200]
    guardado = fila(administrador, archivo)
    assert (guardado.estado, guardado.version, guardado.copia) == ("revocado", 2, None)
    assert encargada.leer(f"/{archivo}/contenido").status_code == 404
    # Un resto de copia queda aislado: el trabajador lo nombra como huérfano.
    restos = set(almacen.objetos) - {original}
    assert restos <= set(fotos().huerfanos(trabajador, almacen, agencias[0].id))


def test_c09_un_intento_vencido_no_confirma_y_queda_una_copia(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajadores: tuple[Grupo, Grupo],
    administrador: Engine,
) -> None:
    primero, segundo = trabajadores
    archivo = subido(encargada, agencias[0].revision, JPEG, "image/jpeg")
    id_ = trabajo_de(administrador, archivo)
    tarea = {"preparar_copia": fotos().PrepararCopia(almacen)}

    viejo = tomar(primero, agencias[0].id, id_)
    assert viejo
    vencer(administrador, id_)
    nuevo = tomar(segundo, agencias[0].id, id_)
    assert nuevo and nuevo.intento == viejo.intento + 1

    atender(primero, viejo, tarea)
    assert fila(administrador, archivo).estado == "pendiente"
    atender(segundo, nuevo, tarea)

    guardado = fila(administrador, archivo)
    assert (guardado.estado, guardado.version) == ("listo", 2)
    assert set(almacen.objetos) == {guardado.clave, guardado.copia}


# --- C10: carga cortada ---


def test_c10_una_carga_cortada_no_deja_registros_y_el_objeto_es_huerfano(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    agencia = agencias[0].id
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "CREATE FUNCTION ensayo_cortar() RETURNS trigger LANGUAGE plpgsql"
                " AS $$ BEGIN RAISE EXCEPTION 'carga cortada'; END $$"
            )
        )
        conexion.execute(
            text(
                "CREATE TRIGGER ensayo_cortar BEFORE INSERT ON trabajo FOR EACH ROW"
                f" WHEN (NEW.agencia_id = '{agencia}'::uuid) EXECUTE FUNCTION ensayo_cortar()"
            )
        )
    clave, contenido = uuid4(), png(10)
    try:
        r = encargada.subir(contenido, agencias[0].revision, clave=clave)
        assert r.status_code == 503, r.text
    finally:
        with administrador.begin() as conexion:
            conexion.execute(text("DROP TRIGGER ensayo_cortar ON trabajo"))
            conexion.execute(text("DROP FUNCTION ensayo_cortar()"))

    assert efectos(administrador, agencia) == (0, 0)
    with administrador.connect() as conexion:
        confirmados = conexion.execute(
            text(
                "SELECT count(*) FROM comando WHERE agencia_id = :a AND operacion = 'E07_01'"
                " AND estado = 'confirmado'"
            ),
            {"a": agencia},
        ).scalar_one()
    assert confirmados == 0
    cortados = set(almacen.objetos)
    assert cortados, "el original tendría que haber llegado al almacén antes del corte"
    assert set(fotos().huerfanos(trabajador, almacen, agencia)) == cortados

    # Repetir con la misma clave sale una sola vez y no borra la evidencia del corte.
    r = encargada.subir(contenido, agencias[0].revision, clave=clave)
    assert r.status_code == 201, r.text
    assert encargada.subir(contenido, agencias[0].revision, clave=clave).json() == r.json()
    assert efectos(administrador, agencia) == (1, 1)
    assert cortados <= set(almacen.objetos)
    assert fila(administrador, r.json()["id"]).clave not in fotos().huerfanos(
        trabajador, almacen, agencia
    )


# --- Negativos ---


def test_n01_sin_cabeceras_da_400_sin_efectos(
    encargada: Sesion, agencias: DosAgencias, almacen: Almacen, administrador: Engine
) -> None:
    assert encargada.subir(png(11), None).status_code == 400
    assert encargada.subir(png(11), agencias[0].revision, con_clave=False).status_code == 400
    assert efectos(administrador, agencias[0].id) == (0, 0)
    assert almacen.objetos == {}


def test_n02_misma_clave_con_otra_revision_da_409(
    encargada: Sesion, agencias: DosAgencias, administrador: Engine
) -> None:
    clave, contenido = uuid4(), png(12)
    assert encargada.subir(contenido, agencias[0].revision, clave=clave).status_code == 201
    otra_revision = borrador(administrador, agencias[0])
    assert encargada.subir(contenido, otra_revision, clave=clave).status_code == 409
    assert efectos(administrador, agencias[0].id) == (1, 1)


def test_n02b_una_revision_que_no_es_borrador_no_recibe_fotos(
    encargada: Sesion, agencias: DosAgencias, almacen: Almacen, administrador: Engine
) -> None:
    en_revision = borrador(administrador, agencias[0], "en_revision")
    assert encargada.subir(png(13), en_revision).status_code in {409, 422}
    assert encargada.subir(png(13), uuid4()).status_code == 404
    assert efectos(administrador, agencias[0].id) == (0, 0)


def test_n03_otra_agencia_no_sube_ni_ve(
    encargada: Sesion,
    otra: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    archivo = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    objetos = set(almacen.objetos)
    # Con una revisión ajena, rechazo sin efectos.
    assert otra.subir(png(14), agencias[0].revision).status_code == 404
    assert efectos(administrador, agencias[1].id) == (0, 0)
    assert set(almacen.objetos) == objetos

    propio = subido(otra, agencias[1].revision, png(15))
    for resto in (f"/{archivo}", f"/{archivo}/contenido"):
        assert otra.leer(resto).status_code == 404
    assert otra.permiso(archivo, "revocar", 2).status_code == 404
    assert [item["id"] for item in otra.leer().json()["items"]] == [propio]
    assert [item["id"] for item in encargada.leer().json()["items"]] == [archivo]
    assert fila(administrador, archivo).estado == "listo"


def test_n04_solo_jpeg_o_png_reales_y_dentro_del_limite(
    encargada: Sesion, agencias: DosAgencias, almacen: Almacen, administrador: Engine
) -> None:
    revision = agencias[0].revision
    gif = b"GIF89a\x01\x00\x01\x00\x00\x00\x00;"
    assert encargada.subir(b"no soy una imagen", revision, "image/png").status_code == 415
    assert encargada.subir(gif, revision, "image/jpeg").status_code == 415
    assert encargada.subir(png(16), revision, "text/plain").status_code == 415
    enorme = png(16) + b"\x00" * LIMITE_DE_BYTES
    assert encargada.subir(enorme, revision, "image/png").status_code == 413
    assert efectos(administrador, agencias[0].id) == (0, 0)
    assert almacen.objetos == {}


def test_n05_solo_la_encargada_autoriza_o_revoca(
    encargada: Sesion,
    vendedor: Sesion,
    colaborador: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    archivo = listo(administrador, trabajador, almacen, vendedor, agencias[0].revision)
    for quien in (vendedor, colaborador):
        for accion in ("autorizar", "revocar"):
            assert quien.permiso(archivo, accion, 2).status_code == 403
    guardado = fila(administrador, archivo)
    assert (guardado.estado, guardado.version, guardado.derecho) == ("listo", 2, None)
    # Vendedor y colaborador sí suben y consultan.
    assert colaborador.subir(png(17), agencias[0].revision).status_code == 201
    assert colaborador.leer(f"/{archivo}").status_code == 200


def test_n06_evidencia_vacia_o_de_blancos_da_400(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    archivo = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    for accion in ("autorizar", "revocar"):
        for evidencia in ("", "   \t\n"):
            assert encargada.permiso(archivo, accion, 2, evidencia).status_code == 400
    guardado = fila(administrador, archivo)
    assert (guardado.estado, guardado.version, guardado.derecho) == ("listo", 2, None)


def test_n07_revocado_es_terminal(
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    archivo = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    assert encargada.permiso(archivo, "autorizar", 1).status_code == 409  # versión vieja
    assert encargada.permiso(archivo, "revocar", 2).status_code == 200
    assert encargada.permiso(archivo, "autorizar", 3).status_code in {409, 422}
    assert encargada.permiso(archivo, "revocar", 3).status_code in {409, 422}
    guardado = fila(administrador, archivo)
    assert (guardado.estado, guardado.version) == ("revocado", 3)
    assert encargada.leer(f"/{archivo}/contenido").status_code == 404


def test_n08_listo_no_difunde_y_el_original_no_sale(
    app: FastAPI,
    encargada: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
) -> None:
    archivo = listo(administrador, trabajador, almacen, encargada, agencias[0].revision)
    assert fila(administrador, archivo).derecho is None
    respuestas = [
        encargada.leer(),
        encargada.leer(f"/{archivo}"),
        encargada.leer(f"/{archivo}/contenido"),
    ]
    for r in respuestas:
        assert r.status_code == 200, r.text
        assert JPEG not in r.content
        assert METADATO not in r.content
    # Las rutas de los módulos quedan dentro de un router incluido: se leen del documento.
    rutas = list(app.openapi()["paths"])
    de_archivos = [ruta for ruta in rutas if "archivo" in ruta]
    assert de_archivos, "no hay rutas de archivos"
    # La única puerta pública es E04_03 (C-11b), que entrega sólo la copia depurada.
    e04_03 = "/api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId}"
    assert all(ruta.startswith("/api/v1/agencias/") or ruta == e04_03 for ruta in de_archivos)


def test_nombre_privado_al_reabrir_y_autorizar(
    vendedor: Sesion,
    encargada: Sesion,
    otra: Sesion,
    agencias: DosAgencias,
    almacen: Almacen,
    trabajador: Grupo,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    nombre = "Casa con ñ y 50% + sol.JPG"
    clave, contenido = uuid4(), png(41)
    revision = agencias[0].revision
    r = vendedor.subir(contenido, revision, clave=clave, nombre=quote(nombre, safe=""))
    assert r.status_code == 201
    imagen = r.json()
    assert imagen["nombre_original"] == nombre
    validador(contrato, "Archivo").validate(imagen)
    foto = imagen["id"]
    assert nombre not in fila(administrador, foto).clave
    repetida = vendedor.subir(contenido, revision, clave=clave, nombre="cambio.png")
    assert repetida.json() == imagen
    assert efectos(administrador, agencias[0].id) == (1, 1)
    procesar(administrador, trabajador, almacen, agencias[0].id, foto)
    decision = encargada.permiso(foto, "autorizar", 2)
    assert decision.status_code == 200
    assert "nombre_original" not in decision.json()
    assert vendedor.leer(f"/{foto}").json()["nombre_original"] == nombre
    assert vendedor.leer().json()["items"][0]["nombre_original"] == nombre
    assert "nombre_original" not in encargada.leer(f"/{foto}").json()
    assert "nombre_original" not in encargada.leer().json()["items"][0]
    assert otra.leer(f"/{foto}").status_code == 404
    headers = vendedor.firmante.cabeceras(str(vendedor.persona)) | {
        "Idempotency-Key": str(clave),
        "X-Revision-Id": str(revision),
    }
    recibida = vendedor.cliente.get(vendedor.ruta(), headers=headers)
    assert recibida.json()["items"][0]["nombre_original"] == nombre
    assert encargada.permiso(foto, "revocar", 3).status_code == 200
    assert "nombre_original" not in vendedor.leer(f"/{foto}").json()


@pytest.mark.parametrize(
    "nombre",
    [
        "..%2Fcasa.jpg",
        "C%3A%5Cprueba.png",
        "a%00.jpg",
        "a%0D%0A.jpg",
        "%FF.png",
        "campo%ZZ.jpg",
        "%20",
        "..",
        "a" * 256,
        "x%E2%80%AE.jpg",
    ],
)
def test_nombre_de_archivo_invalido_no_se_almacena(
    vendedor: Sesion, agencias: DosAgencias, administrador: Engine, nombre: str
) -> None:
    r = vendedor.subir(png(42), agencias[0].revision, nombre=nombre)
    assert r.status_code == 400
    assert efectos(administrador, agencias[0].id) == (0, 0)
