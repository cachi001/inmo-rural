"""C-22c: el almacén real guarda, pero su respuesta se pierde o llega tarde."""

from collections.abc import Iterator
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from intermediario import Intermediario, guardar_una
from sqlalchemy import Engine, text
from test_fotos import (  # noqa: F401 # las fixtures se usan por su nombre
    JPEG,
    Sesion,
    app,
    cliente,
    efectos,
    encargada,
    fila,
    png,
    subido,
    trabajador,
    trabajadores,
    trabajo_de,
    vencer,
)

from ensayo import DosAgencias
from inmorural_comun.almacen import AlmacenNoDisponible, AlmacenS3, clave_de_la_copia
from inmorural_comun.base import Grupo
from inmorural_worker.cola import SEGUNDOS_ANTES_DE_REINTENTAR, Trabajo, atender, tomar
from inmorural_worker.fotos import PrepararCopia, huerfanos

pytestmark = pytest.mark.integracion


@pytest.fixture
def almacen(app: FastAPI, agencias: DosAgencias) -> Iterator[AlmacenS3]:  # noqa: F811
    """El almacén de Compose. Al terminar borra lo de estas dos agencias."""
    real = AlmacenS3.desde_entorno()
    app.state.almacen = real
    yield real
    for agencia in agencias:
        for clave in real.claves(f"{agencia.id}/"):
            real.borrar(clave)


@pytest.fixture
def intermediario(almacen: AlmacenS3) -> Iterator[Intermediario]:
    with Intermediario(almacen.url) as uno:
        yield uno


@pytest.fixture
def por_el_medio(intermediario: Intermediario) -> AlmacenS3:
    """El mismo almacén, pero pasando por el intermediario."""
    real = AlmacenS3.desde_entorno()
    return AlmacenS3(intermediario.url, real.cubeta, real.region, real.claves_en)


def estado_de_la_tarea(administrador: Engine, id_: UUID) -> tuple[str, int, float]:
    with administrador.connect() as conexion:
        fila_ = conexion.execute(
            text(
                "SELECT estado, intentos,"
                " CAST(extract(epoch FROM disponible_en - clock_timestamp()) AS float8)"
                " FROM trabajo WHERE id = :i"
            ),
            {"i": id_},
        ).one()
    return fila_[0], fila_[1], fila_[2]


def tomada(grupo: Grupo, agencia: UUID, id_: UUID) -> Trabajo:
    trabajo = tomar(grupo, agencia, id_)
    assert trabajo
    return trabajo


def test_el_objeto_queda_aunque_la_respuesta_se_pierda(
    almacen: AlmacenS3,
    por_el_medio: AlmacenS3,
    intermediario: Intermediario,
    agencias: DosAgencias,
) -> None:
    clave = clave_de_la_copia(agencias[0].id, uuid4(), uuid4())
    intermediario.perder = guardar_una("copia")
    with pytest.raises(AlmacenNoDisponible):
        por_el_medio.guardar(clave, JPEG, "image/jpeg")
    assert intermediario.perdidas == 3  # El adaptador insiste dos veces más por su cuenta.
    assert almacen.leer(clave) == JPEG
    # Sin perder nada, pasar por el medio no cambia el resultado.
    intermediario.perder = None
    por_el_medio.guardar(clave, JPEG * 2, "image/jpeg")
    assert por_el_medio.leer(clave) == JPEG * 2


def test_se_pierde_al_guardar_la_copia(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: AlmacenS3,
    por_el_medio: AlmacenS3,
    intermediario: Intermediario,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    agencia = agencias[0].id
    archivo = subido(encargada, agencias[0].revision, JPEG, "image/jpeg")
    tarea = trabajo_de(administrador, archivo)
    copiar = {"preparar_copia": PrepararCopia(por_el_medio)}

    intermediario.perder = guardar_una("copia")
    atender(trabajador, tomada(trabajador, agencia, tarea), copiar)
    assert intermediario.perdidas > 0
    estado, intentos, espera = estado_de_la_tarea(administrador, tarea)
    assert (estado, intentos) == ("pendiente", 1)
    assert 0 < espera <= SEGUNDOS_ANTES_DE_REINTENTAR[0]
    # La copia ya está guardada, pero no se da por hecha.
    assert len(almacen.claves(f"{agencia}/{archivo}/")) == 2
    assert encargada.leer(f"/{archivo}").json()["estado"] == "pendiente"
    assert encargada.leer(f"/{archivo}/contenido").status_code == 404

    intermediario.perder = None
    vencer(administrador, tarea)
    atender(trabajador, tomada(trabajador, agencia, tarea), copiar)
    assert estado_de_la_tarea(administrador, tarea)[:2] == ("completo", 2)
    leido = encargada.leer(f"/{archivo}").json()
    assert (leido["estado"], leido["version"]) == ("listo", 2)
    assert encargada.leer(f"/{archivo}/contenido").status_code == 200
    # El original y una sola copia, los dos registrados.
    guardado = fila(administrador, archivo)
    assert sorted(almacen.claves(f"{agencia}/{archivo}/")) == sorted(
        [guardado.clave, guardado.copia]
    )
    assert huerfanos(trabajador, almacen, agencia) == []


def test_se_pierde_al_subir_el_original(
    app: FastAPI,  # noqa: F811
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: AlmacenS3,
    por_el_medio: AlmacenS3,
    intermediario: Intermediario,
    trabajador: Grupo,  # noqa: F811
    administrador: Engine,
) -> None:
    agencia, revision = agencias[0].id, agencias[0].revision
    app.state.almacen = por_el_medio
    clave, contenido = uuid4(), png(7)

    intermediario.perder = guardar_una("original")
    r = encargada.subir(contenido, revision, clave=clave)
    assert r.status_code == 503, r.text
    assert efectos(administrador, agencia) == (0, 0)
    sueltos = almacen.claves(f"{agencia}/")
    assert len(sueltos) == 1

    intermediario.perder = None
    primera = encargada.subir(contenido, revision, clave=clave)
    segunda = encargada.subir(contenido, revision, clave=clave)
    assert primera.status_code == segunda.status_code == 201, segunda.text
    assert primera.json() == segunda.json()
    assert efectos(administrador, agencia) == (1, 1)
    assert huerfanos(trabajador, almacen, agencia) == sueltos


def test_una_revocacion_gana_a_una_escritura_tardia(
    encargada: Sesion,  # noqa: F811
    agencias: DosAgencias,
    almacen: AlmacenS3,
    trabajadores: tuple[Grupo, Grupo],  # noqa: F811
    administrador: Engine,
) -> None:
    """El primer intento vence antes de escribir; la foto se revoca y otro cierra la tarea."""
    agencia = agencias[0].id
    archivo = subido(encargada, agencias[0].revision, JPEG, "image/jpeg")
    tarea = trabajo_de(administrador, archivo)
    uno, otro = trabajadores
    escritas: list[str] = []

    class Tardio(AlmacenS3):
        def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
            vencer(administrador, tarea)
            assert encargada.permiso(archivo, "revocar", 1).status_code == 200
            atender(otro, tomada(otro, agencia, tarea), {"preparar_copia": PrepararCopia(almacen)})
            assert len(almacen.claves(f"{agencia}/{archivo}/")) == 1  # El otro borró su copia.
            super().guardar(clave, contenido, tipo)
            escritas.append(clave)

    tardio = Tardio(almacen.url, almacen.cubeta, almacen.region, almacen.claves_en)
    atender(uno, tomada(uno, agencia, tarea), {"preparar_copia": PrepararCopia(tardio)})

    assert len(escritas) == 1 and almacen.leer(escritas[0])
    assert estado_de_la_tarea(administrador, tarea)[:2] == ("completo", 2)
    leido = encargada.leer(f"/{archivo}").json()
    assert (leido["estado"], leido["version"]) == ("revocado", 2)
    assert encargada.leer(f"/{archivo}/contenido").status_code == 404
    assert encargada.permiso(archivo, "autorizar", 2).status_code == 409
    # La foto pública busca solo las autorizadas de una revisión publicada: esta no llega a serlo.
    guardado = fila(administrador, archivo)
    assert guardado.copia is None
    assert huerfanos(uno, almacen, agencia) == escritas
