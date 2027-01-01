"""Pruebas de apoyo de C-11b: la base también cuida las fotos de cada revisión.

Usan el ensayo de la aceptación (`test_publicar_fotos.py`) sin cambiarlo.
"""

import importlib.util
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from typing import Any
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text
from sqlalchemy.exc import IntegrityError

from ensayo import DosAgencias
from inmorural_api.db.grupos import Grupos


def _modulo(nombre: str) -> Any:  # noqa: ANN401
    """Otro módulo de pruebas, cargado aparte: así no depende de cómo lo nombre pytest."""
    especificacion = importlib.util.spec_from_file_location(
        f"apoyo_c11b_{nombre}", Path(__file__).with_name(f"{nombre}.py")
    )
    assert especificacion and especificacion.loader
    modulo = importlib.util.module_from_spec(especificacion)
    especificacion.loader.exec_module(modulo)
    return modulo


aceptacion = _modulo("test_publicar_fotos")
visibilidad = _modulo("test_visibilidad")
Ensayo = Any
asociadas = aceptacion.asociadas
# Las fixtures del ensayo, por nombre.
app = aceptacion.app
almacen = aceptacion.almacen
cliente = aceptacion.cliente
trabajador = aceptacion.trabajador
encargada = aceptacion.encargada
vendedor = aceptacion.vendedor
ensayo = aceptacion.ensayo

pytestmark = pytest.mark.integracion


def test_revocar_la_portada_deja_primera_a_la_siguiente(
    ensayo: Ensayo, administrador: Engine
) -> None:
    a, b, c = ensayo.foto(), ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b, c])
    ensayo.aprobar()
    nueva = ensayo.nuevo_borrador([c, a, b])
    assert ensayo.encargada.permiso(a, "revocar").status_code == 200
    assert asociadas(administrador, ensayo.revision) == [(b, 1), (c, 2)]
    assert asociadas(administrador, nueva) == [(c, 1), (b, 2)]


def test_la_base_no_asocia_una_foto_sin_autorizar(ensayo: Ensayo, grupos: Grupos) -> None:
    lista = ensayo.foto("listo")
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=ensayo.vendedor.agencia) as conexion,
    ):
        conexion.execute(
            text(
                "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
                " VALUES (:a, gen_random_uuid(), :r, :f, 1)"
            ),
            {"a": ensayo.vendedor.agencia, "r": ensayo.revision, "f": lista},
        )
    assert getattr(error.value.orig, "sqlstate", None) == "23514"


def test_la_base_no_saca_fotos_de_una_aprobada(
    ensayo: Ensayo, grupos: Grupos, administrador: Engine
) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    ensayo.aprobar()
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=ensayo.vendedor.agencia) as conexion,
    ):
        conexion.execute(
            text("DELETE FROM foto_revision WHERE revision_id = :r"), {"r": ensayo.revision}
        )
    assert getattr(error.value.orig, "sqlstate", None) == "23514"
    assert asociadas(administrador, ensayo.revision) == [(a, 1)]


def test_el_relevo_conserva_las_fotos(ensayo: Ensayo, administrador: Engine) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([b, a])
    v = ensayo.vendedor.oferta(ensayo.oferta)["version"]
    r = ensayo.encargada.pedir(
        "POST",
        f"/ofertas/{ensayo.oferta}/revision",
        {"revision_id": ensayo.revision, "accion": "reemplazar_borrador", "motivo": "Corregir"},
        version=v,
    )
    assert r.status_code == 200, r.text
    assert asociadas(administrador, r.json()["revision_trabajo_id"]) == [(b, 1), (a, 2)]


# --- Lo que ve el visitante: mismas reglas que la ficha, portada y carga ---


def publicada_con_fotos(ensayo: Ensayo, cuantas: int = 2) -> list[str]:
    fotos = [ensayo.foto() for _ in range(cuantas)]
    ensayo.con_fotos(fotos)
    ensayo.aprobar()
    return fotos


def catalogo(cliente: TestClient, agencias: DosAgencias, n: int = 0) -> dict[str, list[str]]:
    r = cliente.get(f"/api/v1/publico/{aceptacion.slug(agencias[n])}/ofertas")
    assert r.status_code == 200, r.text
    return {item["referencia"]: item["imagenes"] for item in r.json()["items"]}


def sin_fotos_para_nadie(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias, fotos: list[str]
) -> None:
    for archivo in fotos:
        r = aceptacion.imagen(cliente, agencias[0], ensayo.referencia, archivo)
        assert r.status_code in {404, 410}, r.text
        assert not r.headers["content-type"].startswith("image/")
    assert ensayo.referencia not in catalogo(cliente, agencias)


def test_el_catalogo_muestra_la_portada_de_cada_oferta(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias
) -> None:
    a, b = publicada_con_fotos(ensayo)
    ref = ensayo.referencia
    assert catalogo(cliente, agencias)[ref] == [aceptacion.url(agencias[0], ref, a)]
    assert ref not in catalogo(cliente, agencias, 1)

    assert ensayo.encargada.permiso(a, "revocar").status_code == 200
    assert catalogo(cliente, agencias)[ref] == [aceptacion.url(agencias[0], ref, b)]

    assert ensayo.encargada.permiso(b, "revocar").status_code == 200
    assert catalogo(cliente, agencias)[ref] == []


@pytest.mark.parametrize("accion", ["ocultar", "retirar", "proteger_ubicacion"])
def test_las_acciones_de_la_inmobiliaria_cortan_las_fotos(
    accion: str,
    ensayo: Ensayo,
    cliente: TestClient,
    agencias: DosAgencias,
    grupos: Grupos,
) -> None:
    """Con la operación real (E02_13), también por un enlace que ya circulaba."""
    fotos = [ensayo.foto(), ensayo.foto()]
    ensayo.con_fotos(fotos)
    if accion == "proteger_ubicacion":
        con_exacta(ensayo, grupos)
    ensayo.aprobar()
    assert aceptacion.imagen(cliente, agencias[0], ensayo.referencia, fotos[0]).status_code == 200
    version = ensayo.encargada.oferta(ensayo.oferta)["version"]
    cuerpo = {"accion": accion, "motivo": "Lo pidió el propietario"}
    r = ensayo.encargada.pedir(
        "POST", f"/ofertas/{ensayo.oferta}/visibilidad", cuerpo, version=version
    )
    assert r.status_code == 200, r.text
    sin_fotos_para_nadie(ensayo, cliente, agencias, fotos)


def con_exacta(ensayo: Ensayo, grupos: Grupos) -> None:
    """Deja el primer borrador con ubicación exacta y el permiso del propietario."""
    encargada, oferta, revision = ensayo.encargada, ensayo.oferta, ensayo.revision
    version = encargada.oferta(oferta)["version"]
    version = visibilidad.ubicar(encargada, oferta, revision, version, visibilidad.ZONAL)
    assert visibilidad.comando(grupos, encargada, "alta", revision, version, "Folio 9") == 0
    visibilidad.ubicar(encargada, oferta, revision, version + 1, visibilidad.EXACTA)


def test_al_vencer_el_permiso_de_una_exacta_no_sale_ninguna_foto(
    ensayo: Ensayo,
    cliente: TestClient,
    agencias: DosAgencias,
    grupos: Grupos,
    administrador: Engine,
) -> None:
    fotos = [ensayo.foto(), ensayo.foto()]
    ensayo.con_fotos(fotos)
    con_exacta(ensayo, grupos)
    ensayo.aprobar()
    assert aceptacion.imagen(cliente, agencias[0], ensayo.referencia, fotos[0]).status_code == 200
    assert len(catalogo(cliente, agencias)[ensayo.referencia]) == 1

    visibilidad.vencer(administrador, ensayo.revision)

    assert aceptacion.ficha(cliente, agencias[0], ensayo.referencia).status_code == 404
    sin_fotos_para_nadie(ensayo, cliente, agencias, fotos)


def test_una_inmobiliaria_suspendida_no_sirve_fotos(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias, administrador: Engine
) -> None:
    a, _ = publicada_con_fotos(ensayo)
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "UPDATE agencia SET estado = 'suspendida', motivo_estado = 'ensayo' WHERE id = :id"
            ),
            {"id": agencias[0].id},
        )
    assert aceptacion.imagen(cliente, agencias[0], ensayo.referencia, a).status_code == 404


def test_una_galeria_completa_se_pide_de_una_vez(
    ensayo: Ensayo, cliente: TestClient, agencias: DosAgencias, grupos: Grupos
) -> None:
    """30 fotos a la vez (RN14), y las fotos no le quitan lugar a la ficha ni al revés."""
    a, _ = publicada_con_fotos(ensayo)
    ref = ensayo.referencia
    barrera = Barrier(30)

    def pedir(_: int) -> int:
        barrera.wait(timeout=10)
        return int(aceptacion.imagen(cliente, agencias[0], ref, a).status_code)

    with ThreadPoolExecutor(30) as hilos:
        assert list(hilos.map(pedir, range(30))) == [200] * 30

    tomados = 0
    while grupos.publica._lugares.acquire(blocking=False):
        tomados += 1
    try:
        assert aceptacion.ficha(cliente, agencias[0], ref).status_code == 429
        assert aceptacion.imagen(cliente, agencias[0], ref, a).status_code == 200
    finally:
        for _ in range(tomados):
            grupos.publica._lugares.release()


def test_la_base_no_reordena_las_fotos_de_una_aprobada(
    ensayo: Ensayo, grupos: Grupos, administrador: Engine
) -> None:
    a, b = publicada_con_fotos(ensayo)
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=ensayo.vendedor.agencia) as conexion,
    ):
        conexion.execute(
            text("UPDATE foto_revision SET posicion = 3 - posicion WHERE revision_id = :r"),
            {"r": ensayo.revision},
        )
    assert getattr(error.value.orig, "sqlstate", None) == "23514"
    assert asociadas(administrador, ensayo.revision) == [(a, 1), (b, 2)]


def test_revocar_y_guardar_a_la_vez_no_deja_la_revocada(
    ensayo: Ensayo, administrador: Engine
) -> None:
    a, b = publicada_con_fotos(ensayo)
    nueva = ensayo.nuevo_borrador([b])
    version = ensayo.encargada.archivo(a)["version"]
    oferta = ensayo.vendedor.oferta(ensayo.oferta)["version"]
    barrera = Barrier(2)

    def revocar() -> int:
        barrera.wait(timeout=10)
        cuerpo = {"accion": "revocar", "evidencia": "Lo pidió el propietario"}
        r = ensayo.encargada.pedir("POST", f"/archivos/{a}/permiso", cuerpo, version)
        return int(r.status_code)

    def guardar() -> int:
        barrera.wait(timeout=10)
        cuerpo = aceptacion.COMPLETO | {"fotos": [a, b]}
        ruta = f"/ofertas/{ensayo.oferta}/borrador"
        return int(ensayo.vendedor.pedir("PUT", ruta, cuerpo, oferta).status_code)

    with ThreadPoolExecutor(2) as hilos:
        baja, escritura = hilos.submit(revocar), hilos.submit(guardar)
        assert baja.result() == 200
        assert escritura.result() in {200, 409, 422}
    for revision in (ensayo.revision, nueva):
        assert a not in [archivo for archivo, _ in asociadas(administrador, revision)]


def test_galeria_por_oferta_y_cursor(ensayo: Ensayo, agencias: DosAgencias) -> None:
    anterior = ensayo.foto()
    ensayo.con_fotos([anterior])
    ensayo.aprobar()
    nueva = ensayo.nuevo_borrador([])
    ajena = ensayo.foto(revision=str(agencias[0].revision))
    actual = ensayo.foto(revision=nueva)
    otra = aceptacion.Sesion(
        ensayo.vendedor.cliente, ensayo.vendedor.firmante, agencias[1].id, agencias[1].persona
    )
    control = otra.subir(aceptacion.png(91), str(agencias[1].revision))
    ruta = f"/archivos?ofertaId={ensayo.oferta}"
    primera = ensayo.vendedor.pedir("GET", ruta + "&limite=1").json()
    assert [a["id"] for a in primera["items"]] == [anterior]
    assert primera["siguiente"] == anterior
    segunda = ensayo.vendedor.pedir("GET", ruta + f"&limite=1&cursor={anterior}").json()
    assert [a["id"] for a in segunda["items"]] == [actual]
    assert "siguiente" not in segunda
    for cursor in (ajena, control):
        assert ensayo.vendedor.pedir("GET", ruta + f"&cursor={cursor}").status_code == 400
    assert otra.pedir("GET", ruta).json()["items"] == []
    todos = ensayo.vendedor.pedir("GET", "/archivos").json()
    assert {a["id"] for a in todos["items"]} == {anterior, actual, ajena}
    assert ensayo.encargada.permiso(actual, "revocar").status_code == 200
    assert [a["id"] for a in ensayo.vendedor.pedir("GET", ruta).json()["items"]] == [anterior]


def test_portada_del_resumen_sigue_el_orden_y_la_revocacion(ensayo: Ensayo) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b])
    assert ensayo.vendedor.oferta(ensayo.oferta)["resumen"]["portada_id"] == a
    ensayo.con_fotos([b, a])
    assert ensayo.vendedor.oferta(ensayo.oferta)["resumen"]["portada_id"] == b
    assert ensayo.encargada.permiso(b, "revocar").status_code == 200
    assert ensayo.vendedor.oferta(ensayo.oferta)["resumen"]["portada_id"] == a


def test_revocar_durante_la_revision_impide_aprobar_la_version_anterior(
    ensayo: Ensayo, administrador: Engine
) -> None:
    foto = ensayo.foto()
    ensayo.con_fotos([foto])
    ruta = f"/ofertas/{ensayo.oferta}"
    revision = ensayo.revision
    v = ensayo.vendedor.oferta(ensayo.oferta)["version"]
    permiso = ensayo.encargada.pedir(
        "PUT", f"{ruta}/revisiones/{revision}/difusion", aceptacion.PERMISO, version=v
    )
    assert permiso.status_code == 200
    enviada = ensayo.vendedor.pedir(
        "POST",
        f"{ruta}/revision",
        {"revision_id": revision, "accion": "enviar"},
        version=permiso.json()["version_oferta"],
    )
    assert enviada.status_code == 200
    assert ensayo.encargada.permiso(foto, "revocar").status_code == 200
    intento = ensayo.encargada.pedir(
        "POST",
        f"{ruta}/revision",
        {"revision_id": revision, "accion": "aprobar"},
        version=enviada.json()["version"],
    )
    assert intento.status_code == 409
    assert asociadas(administrador, revision) == []
    actual = ensayo.vendedor.oferta(ensayo.oferta)
    assert actual["resumen"]["estado"] == "en_revision"
    assert "revision_publica_id" not in actual


def test_consulta_recepcion_aislada(ensayo: Ensayo, agencias: DosAgencias) -> None:
    clave = str(uuid4())
    vendedor = ensayo.vendedor
    url = f"/api/v1/agencias/{vendedor.agencia}/archivos"
    cabeceras = {"Idempotency-Key": clave, "X-Revision-Id": ensayo.revision}
    foto = vendedor.cliente.post(
        url,
        headers=vendedor.firmante.cabeceras(str(vendedor.persona))
        | cabeceras
        | {"Content-Type": "image/png"},
        content=aceptacion.png(2901),
    )
    assert foto.status_code == 201
    vendedor.subir(aceptacion.png(2902), ensayo.revision)

    def consulta(persona: Ensayo, filtros: dict[str, str]) -> Any:  # noqa: ANN401
        return persona.cliente.get(
            f"/api/v1/agencias/{persona.agencia}/archivos",
            headers=persona.firmante.cabeceras(str(persona.persona)) | filtros,
        )

    assert len(consulta(vendedor, {}).json()["items"]) == 2
    for _ in range(2):
        r = consulta(vendedor, cabeceras)
        assert r.status_code == 200
        assert r.headers["cache-control"] == "no-store"
        assert r.json() == {"items": [foto.json()], "recepcion_verificada": True}
        assert clave not in r.text
    otra = aceptacion.Sesion(
        vendedor.cliente, vendedor.firmante, agencias[1].id, agencias[1].persona
    )
    for actor, filtros in [
        (ensayo.encargada, cabeceras),
        (otra, cabeceras),
        (vendedor, cabeceras | {"Idempotency-Key": str(uuid4())}),
        (vendedor, cabeceras | {"X-Revision-Id": str(uuid4())}),
    ]:
        assert consulta(actor, filtros).json() == {"items": [], "recepcion_verificada": True}
    for campo in cabeceras:
        assert consulta(vendedor, {campo: cabeceras[campo]}).status_code == 400
    assert len(consulta(vendedor, {}).json()["items"]) == 2
    assert ensayo.encargada.permiso(foto.json()["id"], "revocar").status_code == 200
    assert consulta(vendedor, cabeceras).json()["items"] == []
