"""Aceptación de C-13: ocultar, proteger, mostrar y retirar, y la exacta con permiso.

Con dos agencias y la base real. Los puntos son inventados.
"""

import io
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion, lista_para_enviar, sumar
from sqlalchemy import Engine, text

import inmorural_api
from comparacion import validador
from ensayo import DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos
from inmorural_api.reglas import rn08
from inmorural_api.ubicacion import permiso

pytestmark = pytest.mark.integracion

PRIVADO: dict[str, Any] = {"type": "Point", "coordinates": [-59.137654, -37.321098]}
ENTRADA = {"type": "Point", "coordinates": [-59.142345, -37.328765]}
VISIBLE = {"type": "Point", "coordinates": [-59.140111, -37.325222]}
ZONA = {"type": "Point", "coordinates": [-59.201234, -37.301234]}
ZONAL = {
    "precision": "zona",
    "punto_privado": PRIVADO,
    "punto_publico": ZONA,
    "entrada": ENTRADA,
    "permitir_llegada": False,
    "confirmar_entrada": False,
}
EXACTA = ZONAL | {"precision": "exacta", "punto_publico": VISIBLE, "confirmar_entrada": True}
MOTIVO = "Lo pidió el propietario"
MOTIVO_PRIVADO = "Se mudó un vecino conflictivo"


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
def vendedor(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias, administrador: Engine
) -> Sesion:
    return Sesion(cliente, firmante, agencias[0].id, sumar(administrador, agencias[0], "vendedor"))


@pytest.fixture
def otra(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


def cambiar(
    sesion: Sesion,
    oferta: str,
    accion: str,
    version: int,
    clave: UUID | None = None,
    motivo: str = MOTIVO,
) -> Any:  # noqa: ANN401
    cuerpo = {"accion": accion, "motivo": motivo}
    return sesion.pedir("POST", f"/ofertas/{oferta}/visibilidad", cuerpo, clave, version)


def hecho(r: Any) -> dict[str, Any]:  # noqa: ANN401
    assert r.status_code == 200, r.text
    return dict(r.json())


def rechazo(r: Any, codigo: str) -> None:  # noqa: ANN401
    assert r.status_code == 422, r.text
    assert r.json()["campos"] == [codigo]


def aprobar(encargada: Sesion, oferta: str, revision: str, version: int) -> int:
    hecho(encargada.decidir(oferta, revision, "enviar", version))
    return int(hecho(encargada.decidir(oferta, revision, "aprobar", version + 1))["version"])


def publicada(encargada: Sesion, referencia: str = "v-1") -> tuple[str, int]:
    oferta, revision, version = lista_para_enviar(encargada, encargada, referencia)
    return oferta, aprobar(encargada, oferta, revision, version)


def reservar(sesion: Sesion, oferta: str, version: int) -> str:
    r = sesion.pedir("POST", f"/ofertas/{oferta}/reservas", {"confirmado": True}, version=version)
    return str(hecho(r)["id"])


def cerrar(encargada: Sesion, oferta: str, version: int) -> None:
    cuerpo = {"tipo": "venta", "fecha": "2026-12-27T15:00:00Z"}
    hecho(encargada.pedir("POST", f"/ofertas/{oferta}/cierres", cuerpo, version=version))


def ficha(cliente: TestClient, sesion: Sesion, referencia: str = "v-1") -> Any:  # noqa: ANN401
    slug = f"ensayo-{sesion.agencia.hex[:12]}"
    return cliente.get(f"/api/v1/publico/{slug}/ofertas/{referencia}")


def eventos(sesion: Sesion, oferta: str) -> list[tuple[str, int]]:
    """Acción y versión, de la más nueva a la más vieja."""
    r = hecho(sesion.pedir("GET", f"/ofertas/{oferta}/publicaciones"))
    return [(e["accion"], e["version_resultado"]) for e in r["items"]]


def estado(sesion: Sesion, oferta: str) -> tuple[str, str]:
    leida = sesion.leer(oferta)
    return leida["visibilidad"], leida["disponibilidad"]


def comando(
    grupos: Grupos, sesion: Sesion, accion: str, revision: str, version: int, texto: str
) -> int:
    ahora = datetime.now(UTC)
    argumentos = [
        accion,
        f"--agencia={sesion.agencia}",
        f"--revision={revision}",
        f"--persona={sesion.persona}",
        f"--version={version}",
        f"--clave={uuid4()}",
    ]
    if accion == "alta":
        argumentos.append(f"--desde={(ahora - timedelta(days=1)).isoformat()}")
        argumentos.append(f"--hasta={(ahora + timedelta(days=30)).isoformat()}")
    return permiso.correr(argumentos, io.StringIO(texto), grupos.escritura)


def ubicar(sesion: Sesion, oferta: str, revision: str, version: int, lugar: dict[str, Any]) -> int:
    ruta = f"/ofertas/{oferta}/revisiones/{revision}/lugar"
    return int(hecho(sesion.pedir("PUT", ruta, lugar, version=version))["version_oferta"])


def difundir(encargada: Sesion, oferta: str, revision: str, version: int) -> int:
    return int(hecho(encargada.permiso(oferta, revision, version))["version_oferta"])


def con_exacta(
    grupos: Grupos, encargada: Sesion, oferta: str, revision: str, version: int, **cambios: bool
) -> int:
    """Deja una revisión en borrador con exacta, permiso del propietario y de difusión."""
    version = ubicar(encargada, oferta, revision, version, ZONAL)
    assert comando(grupos, encargada, "alta", revision, version, "Folio 9, firmado") == 0
    version = ubicar(encargada, oferta, revision, version + 1, EXACTA | cambios)
    return difundir(encargada, oferta, revision, version)


def exacta_publicada(
    grupos: Grupos, encargada: Sesion, referencia: str = "v-1", **cambios: bool
) -> tuple[str, str, int]:
    oferta = encargada.oferta(referencia)["id"]
    guardado = encargada.guardar(oferta, 1, COMPLETO)
    revision, version = guardado["id"], guardado["version_oferta"]
    version = con_exacta(grupos, encargada, oferta, revision, version, **cambios)
    return oferta, revision, aprobar(encargada, oferta, revision, version)


def otra_revision(encargada: Sesion, oferta: str, version: int, titulo: str) -> tuple[str, int]:
    guardado = encargada.guardar(oferta, version, COMPLETO | {"titulo": titulo})
    return guardado["id"], guardado["version_oferta"]


def aproximada(encargada: Sesion, oferta: str, version: int, titulo: str) -> tuple[str, int]:
    """Otra revisión con zona, lista para enviar."""
    revision, version = otra_revision(encargada, oferta, version, titulo)
    version = ubicar(encargada, oferta, revision, version, ZONAL)
    return revision, difundir(encargada, oferta, revision, version)


def vencer(administrador: Engine, revision: str) -> None:
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE permiso_precision SET hasta = now() WHERE revision_id = :r"),
            {"r": revision},
        )


def en_catalogo(cliente: TestClient, sesion: Sesion) -> list[dict[str, Any]]:
    r = cliente.get(f"/api/v1/publico/ensayo-{sesion.agencia.hex[:12]}/ofertas")
    assert r.status_code == 200, r.text
    return list(r.json()["items"])


# Ocultar, proteger, mostrar y retirar ----------------------------------------------------


def test_ocultar_y_volver_a_mostrar(
    cliente: TestClient, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicada(encargada)
    antes = encargada.leer(oferta)
    r = cambiar(encargada, oferta, "ocultar", version)
    leida = hecho(r)
    validador(contrato, "Oferta").validate(leida)
    assert r.headers["cache-control"] == "no-store"
    assert (leida["visibilidad"], leida["disponibilidad"]) == ("oculta", "disponible")
    assert (leida["version"], leida["version_comercial"]) == (
        version + 1,
        antes["version_comercial"] + 1,
    )
    assert ficha(cliente, encargada).status_code == 404

    leida = hecho(cambiar(encargada, oferta, "mostrar", version + 1))
    assert (leida["visibilidad"], leida["version"]) == ("publicada", version + 2)
    assert leida["version_comercial"] == antes["version_comercial"] + 2
    assert ficha(cliente, encargada).status_code == 200
    assert eventos(encargada, oferta)[:2] == [("mostrar", version + 2), ("ocultar", version + 1)]


def test_el_motivo_queda_en_el_historial_y_no_en_la_ficha(
    cliente: TestClient, encargada: Sesion
) -> None:
    oferta, version = publicada(encargada)
    hecho(cambiar(encargada, oferta, "retirar", version))
    historial = hecho(encargada.pedir("GET", f"/ofertas/{oferta}/publicaciones"))
    assert historial["items"][0]["motivo"] == MOTIVO
    publica = ficha(cliente, encargada)
    assert publica.status_code == 410
    assert MOTIVO not in publica.text


@pytest.mark.parametrize("accion", ["ocultar", "proteger_ubicacion"])
def test_con_reserva_se_oculta_y_la_reserva_sigue(accion: str, encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    reserva = reservar(encargada, oferta, version)
    rechazo(cambiar(encargada, oferta, "retirar", version + 1), "reserva_activa")
    hecho(cambiar(encargada, oferta, accion, version + 1))
    assert estado(encargada, oferta) == ("oculta", "reservada")
    rechazo(cambiar(encargada, oferta, "retirar", version + 2), "reserva_activa")
    operaciones = hecho(encargada.pedir("GET", f"/ofertas/{oferta}/operaciones"))
    assert [(x["id"], x["estado"]) for x in operaciones["reservas"]] == [(reserva, "activa")]
    # Liberar no la muestra.
    ruta = f"/ofertas/{oferta}/reservas/{reserva}/liberacion"
    hecho(encargada.pedir("POST", ruta, {"motivo": MOTIVO}, version=version + 2))
    assert estado(encargada, oferta) == ("oculta", "disponible")


def test_una_reservada_oculta_se_muestra_como_antecedente(
    cliente: TestClient, encargada: Sesion
) -> None:
    oferta, version = publicada(encargada)
    reservar(encargada, oferta, version)
    hecho(cambiar(encargada, oferta, "ocultar", version + 1))
    assert ficha(cliente, encargada).status_code == 404
    hecho(cambiar(encargada, oferta, "mostrar", version + 2))
    assert ficha(cliente, encargada).json()["estado"] == "reservada"


def test_una_vendida_se_oculta_pero_no_se_vuelve_a_mostrar(
    cliente: TestClient, encargada: Sesion
) -> None:
    oferta, version = publicada(encargada)
    cerrar(encargada, oferta, version)
    assert ficha(cliente, encargada).json()["estado"] == "vendida"
    hecho(cambiar(encargada, oferta, "ocultar", version + 1))
    assert ficha(cliente, encargada).status_code == 404
    rechazo(cambiar(encargada, oferta, "mostrar", version + 2), "no_se_puede_mostrar")
    hecho(cambiar(encargada, oferta, "retirar", version + 2))
    assert ficha(cliente, encargada).status_code == 410


def test_retirada_no_admite_nada(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    hecho(cambiar(encargada, oferta, "retirar", version))
    for accion, codigo in (
        ("ocultar", "no_se_puede_ocultar"),
        ("mostrar", "no_se_puede_mostrar"),
        ("proteger_ubicacion", "no_se_puede_proteger"),
        ("retirar", "no_se_puede_retirar"),
    ):
        rechazo(cambiar(encargada, oferta, accion, version + 1), codigo)
    assert encargada.leer(oferta)["version"] == version + 1


def test_estados_que_no_se_ocultan_ni_se_muestran(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    rechazo(cambiar(encargada, oferta, "mostrar", version), "no_se_puede_mostrar")
    hecho(cambiar(encargada, oferta, "ocultar", version))
    rechazo(cambiar(encargada, oferta, "ocultar", version + 1), "no_se_puede_ocultar")
    borrador = encargada.oferta("v-2")["id"]
    encargada.guardar(borrador, 1, COMPLETO)
    for accion, codigo in (
        ("ocultar", "no_se_puede_ocultar"),
        ("mostrar", "no_se_puede_mostrar"),
        ("proteger_ubicacion", "no_se_puede_proteger"),
    ):
        rechazo(cambiar(encargada, borrador, accion, 2), codigo)


def test_descartar_un_borrador(cliente: TestClient, encargada: Sesion) -> None:
    vacia = encargada.oferta("v-0")["id"]
    rechazo(cambiar(encargada, vacia, "retirar", 1), "sin_respaldo")

    oferta, revision, version = lista_para_enviar(encargada, encargada, "v-1")
    hecho(encargada.decidir(oferta, revision, "enviar", version))
    rechazo(cambiar(encargada, oferta, "retirar", version + 1), "revision_en_decision")
    hecho(encargada.decidir(oferta, revision, "rechazar", version + 1, MOTIVO))
    antes = encargada.leer(oferta)
    leida = hecho(cambiar(encargada, oferta, "retirar", antes["version"]))
    assert leida["visibilidad"] == "retirada"
    # Nunca fue pública: no hay respuestas que invalidar.
    assert leida["version_comercial"] == antes["version_comercial"]
    assert eventos(encargada, oferta)[0] == ("retirar", antes["version"] + 1)
    assert ficha(cliente, encargada).status_code == 410


def test_rn08_caida_no_impide_ocultar(encargada: Sesion, monkeypatch: pytest.MonkeyPatch) -> None:
    oferta, version = publicada(encargada)
    segunda, version_2 = publicada(encargada, "v-2")
    tercera, version_3 = publicada(encargada, "v-3")

    def rota(*_: object, **__: object) -> rn08.Resultado:
        raise rn08.ReglaNoDisponible

    monkeypatch.setattr("inmorural_api.revision.faltantes.faltantes", rota)
    hecho(cambiar(encargada, oferta, "ocultar", version))
    hecho(cambiar(encargada, segunda, "proteger_ubicacion", version_2))
    hecho(cambiar(encargada, tercera, "retirar", version_3))
    # Mostrar sí la necesita: si falla, sigue oculta y sin evento.
    antes = eventos(encargada, oferta)
    assert cambiar(encargada, oferta, "mostrar", version + 1).status_code == 503
    assert estado(encargada, oferta) == ("oculta", "disponible")
    assert eventos(encargada, oferta) == antes
    monkeypatch.undo()
    hecho(cambiar(encargada, oferta, "mostrar", version + 1))


def test_mostrar_vuelve_a_comprobar(encargada: Sesion, administrador: Engine) -> None:
    oferta, version = publicada(encargada)
    hecho(cambiar(encargada, oferta, "ocultar", version))
    publica = encargada.leer(oferta)["revision_publica_id"]
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE autorizacion SET decision = 'bloqueada' WHERE revision_id = :r"),
            {"r": publica},
        )
    rechazo(cambiar(encargada, oferta, "mostrar", version + 1), "permiso_difusion")


# Permisos, repetición y concurrencia -----------------------------------------------------


@pytest.mark.parametrize("perfil", ["vendedor", "colaborador"])
def test_solo_el_encargado(
    perfil: str,
    cliente: TestClient,
    firmante: Firmante,
    agencias: DosAgencias,
    administrador: Engine,
    encargada: Sesion,
) -> None:
    oferta, version = publicada(encargada)
    persona = sumar(administrador, agencias[0], perfil)
    sesion = Sesion(cliente, firmante, agencias[0].id, persona)
    for accion in ("ocultar", "mostrar", "proteger_ubicacion", "retirar"):
        assert cambiar(sesion, oferta, accion, version).status_code == 403
    assert estado(encargada, oferta) == ("publicada", "disponible")


def test_otra_agencia_no_la_cambia(encargada: Sesion, otra: Sesion) -> None:
    oferta, version = publicada(encargada)
    for accion in ("ocultar", "mostrar", "proteger_ubicacion", "retirar"):
        assert cambiar(otra, oferta, accion, version).status_code == 404
    assert encargada.leer(oferta)["version"] == version


@pytest.mark.parametrize(
    "cuerpo",
    [
        {"accion": "ocultar"},
        {"accion": "ocultar", "motivo": "..."},
        {"accion": "ocultar", "motivo": "x" * 501},
        {"accion": "borrar", "motivo": MOTIVO},
        {"accion": "ocultar", "motivo": MOTIVO, "otro": 1},
    ],
)
def test_un_cuerpo_invalido_da_400(cuerpo: dict[str, Any], encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    r = encargada.pedir("POST", f"/ofertas/{oferta}/visibilidad", cuerpo, version=version)
    assert r.status_code == 400, r.text
    assert estado(encargada, oferta) == ("publicada", "disponible")


def test_repetir_el_pedido_no_lo_hace_dos_veces(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    clave = uuid4()
    hecho(cambiar(encargada, oferta, "ocultar", version, clave))
    hecho(cambiar(encargada, oferta, "mostrar", version + 1))
    # Repetir el primero devuelve la oferta como está ahora.
    repetida = hecho(cambiar(encargada, oferta, "ocultar", version, clave))
    assert (repetida["visibilidad"], repetida["version"]) == ("publicada", version + 2)
    assert [a for a, _ in eventos(encargada, oferta)].count("ocultar") == 1
    # La misma clave para otra intención es un conflicto.
    assert cambiar(encargada, oferta, "retirar", version, clave).status_code == 409
    vieja = cambiar(encargada, oferta, "ocultar", version)
    assert vieja.status_code == 409
    assert vieja.json()["version_actual"] == version + 2


@pytest.mark.parametrize("rival", ["retirar", "reservar"])
def test_dos_a_la_vez(rival: str, encargada: Sesion, vendedor: Sesion) -> None:
    oferta, version = publicada(encargada)

    def otro() -> Any:  # noqa: ANN401
        if rival == "retirar":
            return cambiar(encargada, oferta, "retirar", version)
        cuerpo = {"confirmado": True}
        return vendedor.pedir("POST", f"/ofertas/{oferta}/reservas", cuerpo, version=version)

    with ThreadPoolExecutor(2) as hilos:
        pedidos = [hilos.submit(cambiar, encargada, oferta, "ocultar", version), hilos.submit(otro)]
        codigos = sorted(p.result().status_code for p in pedidos)
    assert codigos == [200, 409]
    assert encargada.leer(oferta)["version"] == version + 1


# La barrera sobre la ubicación -----------------------------------------------------------


def test_proteger_no_se_deshace_mostrando(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    hecho(cambiar(encargada, oferta, "proteger_ubicacion", version))
    rechazo(cambiar(encargada, oferta, "mostrar", version + 1), "ubicacion_protegida")
    # Tampoco si antes se ocultó, ni protegiendo dos veces.
    hecho(cambiar(encargada, oferta, "proteger_ubicacion", version + 1))
    rechazo(cambiar(encargada, oferta, "mostrar", version + 2), "ubicacion_protegida")


def test_la_barrera_termina_al_mostrar_otra_aproximada(
    grupos: Grupos, cliente: TestClient, encargada: Sesion
) -> None:
    oferta, _, version = exacta_publicada(grupos, encargada)
    version = hecho(cambiar(encargada, oferta, "proteger_ubicacion", version))["version"]
    rechazo(cambiar(encargada, oferta, "mostrar", version), "ubicacion_protegida")

    # Otra exacta, con su propio permiso vigente, no se aprueba.
    exacta, version = otra_revision(encargada, oferta, version, "Otra exacta")
    version = con_exacta(grupos, encargada, oferta, exacta, version)
    hecho(encargada.decidir(oferta, exacta, "enviar", version))
    rechazo(encargada.decidir(oferta, exacta, "aprobar", version + 1), "ubicacion_protegida")
    version = hecho(encargada.decidir(oferta, exacta, "rechazar", version + 1, MOTIVO))["version"]

    zona, version = aproximada(encargada, oferta, version, "Con zona")
    version = aprobar(encargada, oferta, zona, version)
    assert estado(encargada, oferta) == ("oculta", "disponible")
    assert ficha(cliente, encargada).status_code == 404

    # Aprobada la aproximada pero sin mostrar, la barrera sigue.
    exacta, version = otra_revision(encargada, oferta, version, "Exacta de nuevo")
    version = con_exacta(grupos, encargada, oferta, exacta, version)
    hecho(encargada.decidir(oferta, exacta, "enviar", version))
    rechazo(encargada.decidir(oferta, exacta, "aprobar", version + 1), "ubicacion_protegida")

    version = hecho(cambiar(encargada, oferta, "mostrar", version + 1))["version"]
    publica = ficha(cliente, encargada).json()
    assert (publica["titulo"], publica["ubicacion"]) == (
        "Con zona",
        {"precision": "zona", "punto": ZONA},
    )
    # Mostrada, la exacta con permiso vigente se puede aprobar.
    hecho(encargada.decidir(oferta, exacta, "aprobar", version))
    assert ficha(cliente, encargada).json()["ubicacion"]["precision"] == "exacta"


def test_proteger_conserva_la_revision_enviada(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    revision, version = aproximada(encargada, oferta, version, "Enviada")
    hecho(encargada.decidir(oferta, revision, "enviar", version))
    leida = hecho(cambiar(encargada, oferta, "proteger_ubicacion", version + 1))
    assert leida["revision_trabajo_id"] == revision
    hecho(encargada.decidir(oferta, revision, "aprobar", version + 2))
    assert estado(encargada, oferta) == ("oculta", "disponible")
    hecho(cambiar(encargada, oferta, "mostrar", version + 3))


# La exacta publicada y su permiso --------------------------------------------------------


@pytest.mark.parametrize("llegada", [False, True])
def test_la_exacta_con_permiso_se_publica(
    llegada: bool,
    grupos: Grupos,
    cliente: TestClient,
    encargada: Sesion,
    contrato: dict[str, Any],
) -> None:
    exacta_publicada(grupos, encargada, permitir_llegada=llegada)
    r = ficha(cliente, encargada)
    assert r.status_code == 200, r.text
    validador(contrato, "Ficha").validate(r.json())
    esperada = {"precision": "exacta", "punto": VISIBLE}
    assert r.json()["ubicacion"] == esperada | ({"llegada": ENTRADA} if llegada else {})
    for cifra in PRIVADO["coordinates"]:
        assert str(abs(cifra)) not in r.text


def test_la_previa_muestra_lo_mismo_que_la_ficha(
    grupos: Grupos, cliente: TestClient, encargada: Sesion, administrador: Engine
) -> None:
    oferta, revision, _ = exacta_publicada(grupos, encargada, permitir_llegada=True)
    previa = hecho(encargada.previa(oferta, revision))
    assert previa["ficha"]["ubicacion"] == ficha(cliente, encargada).json()["ubicacion"]
    vencer(administrador, revision)
    previa = hecho(encargada.previa(oferta, revision))
    assert previa["faltantes"] == ["permiso_precision"]
    assert "ficha" not in previa


def test_vencida_deja_de_verse_sola(
    grupos: Grupos, cliente: TestClient, encargada: Sesion, administrador: Engine
) -> None:
    oferta, revision, version = exacta_publicada(grupos, encargada)
    vencer(administrador, revision)
    assert ficha(cliente, encargada).status_code == 404
    # Nadie la ocultó: sigue figurando publicada, pero no se ve ni como antecedente.
    assert estado(encargada, oferta) == ("publicada", "disponible")
    reservar(encargada, oferta, version)
    assert ficha(cliente, encargada).status_code == 404
    # Ocultarla no permite volver a mostrarla.
    hecho(cambiar(encargada, oferta, "ocultar", version + 1))
    rechazo(cambiar(encargada, oferta, "mostrar", version + 2), "permiso_precision")


def test_el_catalogo_sigue_la_regla_de_la_ficha(
    grupos: Grupos, cliente: TestClient, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicada(encargada, "aproximada")
    _, vencida, _ = exacta_publicada(grupos, encargada, "por-vencer")
    _, baja, version_baja = exacta_publicada(grupos, encargada, "de-baja")
    exacta_publicada(grupos, encargada, "vigente")
    items = {i["referencia"]: i.get("ubicacion") for i in en_catalogo(cliente, encargada)}
    assert set(items) == {"aproximada", "por-vencer", "de-baja", "vigente"}
    # El catálogo lista la exacta autorizada, pero su punto sale solo en la ficha.
    assert items["vigente"] is None

    vencer(administrador, vencida)
    assert comando(grupos, encargada, "baja", baja, version_baja, MOTIVO_PRIVADO) == 0
    hecho(cambiar(encargada, oferta, "ocultar", version))
    quedan = {i["referencia"] for i in en_catalogo(cliente, encargada)}
    assert quedan == {"vigente"}
    for referencia in items:
        esperado = 200 if referencia in quedan else 404
        assert ficha(cliente, encargada, referencia).status_code == esperado


def test_una_retirada_con_permiso_vencido_sigue_en_410(
    grupos: Grupos, cliente: TestClient, encargada: Sesion, administrador: Engine
) -> None:
    oferta, revision, version = exacta_publicada(grupos, encargada)
    hecho(cambiar(encargada, oferta, "retirar", version))
    vencer(administrador, revision)
    assert ficha(cliente, encargada).status_code == 410


def test_aprobar_sobre_una_vencida_la_deja_oculta(
    grupos: Grupos, cliente: TestClient, encargada: Sesion, administrador: Engine
) -> None:
    oferta, vieja, version = exacta_publicada(grupos, encargada)
    vencer(administrador, vieja)
    exacta, version = otra_revision(encargada, oferta, version, "Otra exacta")
    version = con_exacta(grupos, encargada, oferta, exacta, version)
    hecho(encargada.decidir(oferta, exacta, "enviar", version))
    rechazo(encargada.decidir(oferta, exacta, "aprobar", version + 1), "ubicacion_protegida")
    version = hecho(encargada.decidir(oferta, exacta, "rechazar", version + 1, MOTIVO))["version"]

    zona, version = aproximada(encargada, oferta, version, "Con zona")
    hecho(encargada.decidir(oferta, zona, "enviar", version))
    clave = uuid4()
    leida = hecho(encargada.decidir(oferta, zona, "aprobar", version + 1, clave=clave))
    assert leida["visibilidad"] == "oculta"
    # Dos hechos, cada uno con su versión: se protegió la vieja y se aprobó la nueva.
    assert leida["version"] == version + 3
    assert eventos(encargada, oferta)[:2] == [
        ("publicar", version + 3),
        ("proteger_ubicacion", version + 2),
    ]
    repetida = hecho(encargada.decidir(oferta, zona, "aprobar", version + 1, clave=clave))
    assert repetida["version"] == version + 3
    hecho(cambiar(encargada, oferta, "mostrar", version + 3))
    assert ficha(cliente, encargada).status_code == 200


@pytest.mark.parametrize("antes", ["publicada", "reservada", "oculta"])
def test_la_baja_corta_lo_publicado(
    antes: str, grupos: Grupos, cliente: TestClient, encargada: Sesion
) -> None:
    oferta, revision, version = exacta_publicada(grupos, encargada)
    if antes == "reservada":
        reservar(encargada, oferta, version)
        version += 1
    elif antes == "oculta":
        version = hecho(cambiar(encargada, oferta, "ocultar", version))["version"]
    comercial = encargada.leer(oferta)["version_comercial"]
    assert comando(grupos, encargada, "baja", revision, version, MOTIVO_PRIVADO) == 0
    leida = encargada.leer(oferta)
    assert (leida["visibilidad"], leida["version"]) == ("oculta", version + 1)
    assert leida["version_comercial"] == comercial + 1
    assert leida["disponibilidad"] == ("reservada" if antes == "reservada" else "disponible")
    assert ficha(cliente, encargada).status_code == 404
    assert eventos(encargada, oferta)[0] == ("proteger_ubicacion", version + 1)
    # El motivo del propietario no llega al historial, que lee todo el equipo.
    historial = encargada.pedir("GET", f"/ofertas/{oferta}/publicaciones")
    assert MOTIVO_PRIVADO not in historial.text
    rechazo(cambiar(encargada, oferta, "mostrar", version + 1), "ubicacion_protegida")


def test_la_baja_de_un_borrador_no_toca_lo_publicado(
    grupos: Grupos, cliente: TestClient, encargada: Sesion
) -> None:
    oferta, _, version = exacta_publicada(grupos, encargada)
    borrador, version = otra_revision(encargada, oferta, version, "En preparación")
    version = con_exacta(grupos, encargada, oferta, borrador, version)
    assert comando(grupos, encargada, "baja", borrador, version, MOTIVO_PRIVADO) == 0
    assert estado(encargada, oferta) == ("publicada", "disponible")
    assert ficha(cliente, encargada).status_code == 200


def test_la_baja_no_reabre_una_retirada(
    grupos: Grupos, cliente: TestClient, encargada: Sesion
) -> None:
    oferta, revision, version = exacta_publicada(grupos, encargada)
    hecho(cambiar(encargada, oferta, "retirar", version))
    assert comando(grupos, encargada, "baja", revision, version + 1, MOTIVO_PRIVADO) == 0
    assert estado(encargada, oferta) == ("retirada", "disponible")
    assert ficha(cliente, encargada).status_code == 410


# La respuesta copiable -------------------------------------------------------------------


@pytest.mark.parametrize("como", ["ocultar", "proteger_ubicacion", "retirar", "vencer"])
@pytest.mark.parametrize("habilitada", [False, True])
def test_la_respuesta_caduca(
    como: str, habilitada: bool, grupos: Grupos, encargada: Sesion, administrador: Engine
) -> None:
    oferta, revision, version = exacta_publicada(grupos, encargada)
    comercial = encargada.leer(oferta)["version_comercial"]
    r = encargada.pedir(
        "POST", "/preparaciones", {"oferta_id": oferta, "version_oferta": comercial}
    )
    assert r.status_code == 201, r.text
    preparada = r.json()
    ruta = f"/preparaciones/{preparada['id']}"
    if habilitada:
        hecho(encargada.pedir("POST", f"{ruta}/salida", {"accion": "copiar"}, version=1))
    if como == "vencer":
        vencer(administrador, revision)
    else:
        hecho(cambiar(encargada, oferta, como, version))
    leida = hecho(encargada.pedir("GET", ruta))
    assert leida["estado"] == "caducada"
    assert preparada["texto"] not in str(leida)
    pedido = {"oferta_id": oferta, "version_oferta": comercial}
    assert encargada.pedir("POST", "/preparaciones", pedido).status_code in (409, 422)


def test_volver_a_mostrar_no_revive_la_respuesta(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    pedido = {
        "oferta_id": oferta,
        "version_oferta": encargada.leer(oferta)["version_comercial"],
    }
    preparada = encargada.pedir("POST", "/preparaciones", pedido).json()
    hecho(cambiar(encargada, oferta, "ocultar", version))
    hecho(cambiar(encargada, oferta, "mostrar", version + 1))
    leida = hecho(encargada.pedir("GET", f"/preparaciones/{preparada['id']}"))
    assert leida["estado"] == "caducada"


# La base ---------------------------------------------------------------------------------


def test_la_regla_publica_no_alcanza_lo_privado(administrador: Engine) -> None:
    with administrador.connect() as conexion:
        permitidas = set(
            conexion.scalars(
                text(
                    "SELECT attname FROM pg_attribute"
                    " WHERE attrelid = 'permiso_precision'::regclass AND attnum > 0"
                    " AND has_column_privilege('inmorural_funciones', attrelid, attnum, 'SELECT')"
                )
            )
        )
        assert permitidas == {
            "agencia_id",
            "revision_id",
            "entrada",
            "desde",
            "hasta",
            "revocada_en",
        }
        fila = conexion.execute(
            text(
                "SELECT proowner::regrole::text AS duenio, prosecdef,"
                " has_function_privilege('inmorural_api', oid, 'EXECUTE') AS api,"
                " has_function_privilege('inmorural_trabajador', oid, 'EXECUTE') AS trabajador"
                " FROM pg_proc WHERE proname = 'situacion_publica'"
            )
        ).one()
    assert tuple(fila) == ("inmorural_funciones", True, True, False)
