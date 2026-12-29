"""Reservas, cierres, importes privados y reofertas (C-12), con dos agencias y la base real."""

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
from sqlalchemy.exc import DBAPIError

from comparacion import validador
from ensayo import DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.disponibilidad import rutas as disponibilidad
from inmorural_api.errores import instalar_errores
from inmorural_api.ofertas import rutas as ofertas
from inmorural_api.revision import rutas as revision

pytestmark = pytest.mark.integracion

AYER = "2026-12-27T15:00:00Z"
IMPORTE = "734519.25"


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    for modulo in (ofertas, revision, disponibilidad):
        aplicacion.include_router(modulo.router, prefix="/api/v1")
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
    persona = sumar(administrador, agencias[0], "vendedor")
    return Sesion(cliente, firmante, agencias[0].id, persona)


@pytest.fixture
def colaborador(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias, administrador: Engine
) -> Sesion:
    persona = sumar(administrador, agencias[0], "colaborador")
    return Sesion(cliente, firmante, agencias[0].id, persona)


@pytest.fixture
def otra(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    """La encargada de la otra agencia."""
    return Sesion(cliente, firmante, agencias[1].id, agencias[1].persona)


def publicada(encargada: Sesion, referencia: str = "la-014") -> tuple[str, int]:
    """Una oferta publicada y disponible. Devuelve su id y su versión."""
    oferta, borrador, version = lista_para_enviar(encargada, encargada, referencia)
    assert encargada.decidir(oferta, borrador, "enviar", version).status_code == 200
    r = encargada.decidir(oferta, borrador, "aprobar", version + 1)
    assert r.status_code == 200, r.text
    return oferta, r.json()["version"]


def poner(administrador: Engine, oferta: str, visibilidad: str, disponibilidad: str) -> None:
    """Ocultar y retirar llegan con C-17: acá el estado se siembra."""
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE oferta SET visibilidad = :v, disponibilidad = :d WHERE id = :o"),
            {"v": visibilidad, "d": disponibilidad, "o": oferta},
        )


def reservar(sesion: Sesion, oferta: str, version: int, clave: UUID | None = None) -> Any:  # noqa: ANN401
    return sesion.pedir("POST", f"/ofertas/{oferta}/reservas", {"confirmado": True}, clave, version)


def liberar(
    sesion: Sesion,
    oferta: str,
    reserva: str,
    version: int,
    motivo: str = "Se arrepintió",
    clave: UUID | None = None,
) -> Any:  # noqa: ANN401
    ruta = f"/ofertas/{oferta}/reservas/{reserva}/liberacion"
    return sesion.pedir("POST", ruta, {"motivo": motivo}, clave, version)


def cerrar(
    sesion: Sesion, oferta: str, version: int, clave: UUID | None = None, **datos: str
) -> Any:  # noqa: ANN401
    cuerpo = {"tipo": "venta", "fecha": AYER} | datos
    return sesion.pedir("POST", f"/ofertas/{oferta}/cierres", cuerpo, clave, version)


def corregir(
    sesion: Sesion,
    cierre: str,
    version: int,
    importe: str,
    motivo: str = "Escritura",
    clave: UUID | None = None,
) -> Any:  # noqa: ANN401
    cuerpo = {"importe_usd": importe, "motivo": motivo}
    return sesion.pedir("POST", f"/cierres/{cierre}/importes", cuerpo, clave, version)


def reofertar(
    sesion: Sesion, oferta: str, version: int, referencia: str, operacion: str = "venta"
) -> Any:  # noqa: ANN401
    cuerpo = {"referencia": referencia, "operacion": operacion}
    return sesion.pedir("POST", f"/ofertas/{oferta}/reofertas", cuerpo, version=version)


def operaciones(sesion: Sesion, oferta: str) -> dict[str, Any]:
    r = sesion.pedir("GET", f"/ofertas/{oferta}/operaciones")
    assert r.status_code == 200, r.text
    return dict(r.json())


# Reservar y liberar


def test_reservar_liberar_y_volver_a_reservar(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicada(encargada)
    clave = uuid4()
    r = reservar(vendedor, oferta, version, clave)
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Reserva").validate(r.json())
    reserva = r.json()
    assert reserva["estado"] == "activa"
    assert reserva["version_oferta"] == version + 1

    leida = vendedor.leer(oferta)
    assert (leida["disponibilidad"], leida["visibilidad"]) == ("reservada", "publicada")
    assert (leida["version"], leida["version_comercial"]) == (version + 1, 3)

    # Repetir la misma intención no reserva de nuevo, y se puede conciliar.
    assert reservar(vendedor, oferta, version, clave).json() == reserva
    conciliado = vendedor.pedir("GET", f"/comandos/{clave}").json()
    assert conciliado["recurso_id"] == reserva["id"]
    assert (conciliado["codigo"], conciliado["version_resultado"]) == (200, version + 1)

    assert liberar(vendedor, oferta, reserva["id"], version + 1).status_code == 403
    for vacio in ("", "   ", "..."):
        assert liberar(encargada, oferta, reserva["id"], version + 1, vacio).status_code == 400
    r = liberar(encargada, oferta, reserva["id"], version + 1)
    assert r.status_code == 200, r.text
    validador(contrato, "Reserva").validate(r.json())
    assert r.json()["estado"] == "liberada"
    assert "final_en" in r.json()
    assert encargada.leer(oferta)["disponibilidad"] == "disponible"

    otra_vez = liberar(encargada, oferta, reserva["id"], version + 2)
    assert otra_vez.status_code == 422
    assert otra_vez.json()["campos"] == ["reserva_terminada"]

    assert reservar(encargada, oferta, version + 2).status_code == 200
    historial = operaciones(vendedor, oferta)
    validador(contrato, "Historial").validate(historial)
    assert [r["estado"] for r in historial["reservas"]] == ["activa", "liberada"]
    assert "cierre" not in historial


def test_repetir_despues_de_otro_cambio_devuelve_lo_mismo(encargada: Sesion) -> None:
    """Se perdió la respuesta y la oferta siguió cambiando: repetir no puede negarlo."""
    oferta, version = publicada(encargada)
    de_reserva, de_liberacion = uuid4(), uuid4()
    reserva = reservar(encargada, oferta, version, de_reserva).json()["id"]
    v = encargada.guardar(oferta, version + 1, COMPLETO | {"zona": "Rojas"})["version_oferta"]
    r = reservar(encargada, oferta, version, de_reserva)
    assert r.status_code == 200, r.text
    repetida = r.json()
    assert (repetida["id"], repetida["estado"]) == (reserva, "activa")
    assert repetida["version_oferta"] == v
    # La misma clave para otra intención sigue siendo un conflicto.
    assert reservar(encargada, oferta, v, de_reserva).status_code == 409

    assert liberar(encargada, oferta, reserva, v, clave=de_liberacion).status_code == 200
    # Otra reserva después: repetir las dos primeras no la toca.
    nueva = reservar(encargada, oferta, v + 1).json()["id"]
    for r in (
        reservar(encargada, oferta, version, de_reserva),
        liberar(encargada, oferta, reserva, v, clave=de_liberacion),
    ):
        assert r.status_code == 200, r.text
        assert (r.json()["id"], r.json()["estado"]) == (reserva, "liberada")
    historial = operaciones(encargada, oferta)
    assert [(x["id"], x["estado"]) for x in historial["reservas"]] == [
        (nueva, "activa"),
        (reserva, "liberada"),
    ]
    assert historial["version"] == v + 2


def test_repetir_un_cierre_o_un_importe_despues_de_otro_cambio(
    encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicada(encargada)
    de_cierre, de_importe = uuid4(), uuid4()
    cierre = cerrar(encargada, oferta, version, de_cierre).json()["id"]
    assert corregir(encargada, cierre, 1, "1.00", clave=de_importe).status_code == 200
    assert corregir(encargada, cierre, 2, "2.00").status_code == 200
    # Ninguna operación de hoy cambia una cerrada: se siembra una versión posterior.
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE oferta SET version = version + 1 WHERE id = :o"), {"o": oferta}
        )
    r = cerrar(encargada, oferta, version, de_cierre)
    assert r.status_code == 200, r.text
    assert (r.json()["id"], r.json()["version_oferta"]) == (cierre, version + 2)
    r = corregir(encargada, cierre, 1, "1.00", clave=de_importe)
    assert r.status_code == 200, r.text
    assert [v["importe_usd"] for v in r.json()["historial"]] == ["1.00", "2.00"]


def test_dos_reservas_a_la_vez(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    with ThreadPoolExecutor(2) as hilos:
        pedidos = [hilos.submit(reservar, s, oferta, version) for s in (vendedor, encargada)]
        respuestas = [p.result() for p in pedidos]
    assert sorted(r.status_code for r in respuestas) == [200, 409]
    perdida = next(r for r in respuestas if r.status_code == 409)
    assert perdida.json()["version_actual"] == version + 1
    assert len(operaciones(encargada, oferta)["reservas"]) == 1


@pytest.mark.parametrize(
    ("visibilidad", "disponibilidad"),
    [
        ("borrador", "disponible"),
        ("oculta", "disponible"),
        ("retirada", "disponible"),
        ("publicada", "reservada"),
        ("publicada", "vendida"),
    ],
)
def test_estados_que_no_se_reservan(
    visibilidad: str, disponibilidad: str, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicada(encargada)
    poner(administrador, oferta, visibilidad, disponibilidad)
    r = reservar(encargada, oferta, version)
    assert r.status_code == 422
    assert r.json()["campos"] == ["no_se_puede_reservar"]
    assert operaciones(encargada, oferta)["reservas"] == []
    assert encargada.leer(oferta)["version"] == version


def test_reservar_pide_confirmacion(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    for cuerpo in (
        {},
        {"confirmado": False},
        {"confirmado": True, "otro": 1},
        {"confirmado": "si"},
        {"confirmado": 1},
    ):
        r = encargada.pedir("POST", f"/ofertas/{oferta}/reservas", cuerpo, version=version)
        assert r.status_code == 400, cuerpo


def test_liberar_una_oculta_la_deja_oculta(encargada: Sesion, administrador: Engine) -> None:
    oferta, version = publicada(encargada)
    reserva = reservar(encargada, oferta, version).json()["id"]
    poner(administrador, oferta, "oculta", "reservada")
    assert liberar(encargada, oferta, reserva, version + 1).status_code == 200
    leida = encargada.leer(oferta)
    assert (leida["visibilidad"], leida["disponibilidad"]) == ("oculta", "disponible")


def test_la_reserva_se_libera_desde_su_oferta(encargada: Sesion) -> None:
    una, version = publicada(encargada, "la-014")
    reserva = reservar(encargada, una, version).json()["id"]
    ajena, version_ajena = publicada(encargada, "la-015")
    assert liberar(encargada, ajena, reserva, version_ajena).status_code == 404
    assert operaciones(encargada, una)["reservas"][0]["estado"] == "activa"


# Cerrar


@pytest.mark.parametrize("visibilidad", ["publicada", "oculta"])
def test_cerrar_consume_la_reserva(
    visibilidad: str,
    vendedor: Sesion,
    encargada: Sesion,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    oferta, version = publicada(encargada)
    reserva = reservar(vendedor, oferta, version).json()["id"]
    poner(administrador, oferta, visibilidad, "reservada")
    assert cerrar(vendedor, oferta, version + 1).status_code == 403

    clave = uuid4()
    r = cerrar(encargada, oferta, version + 1, clave)
    assert r.status_code == 200, r.text
    cierre = r.json()
    validador(contrato, "Cierre").validate(cierre)
    assert cierre["reserva_id"] == reserva
    assert cierre["importe_pendiente"] is True
    assert (cierre["version"], cierre["version_oferta"]) == (1, version + 2)
    assert cerrar(encargada, oferta, version + 1, clave).json() == cierre

    leida = vendedor.leer(oferta)
    assert (leida["visibilidad"], leida["disponibilidad"]) == (visibilidad, "vendida")
    historial = operaciones(vendedor, oferta)
    validador(contrato, "Historial").validate(historial)
    assert historial["reservas"][0]["estado"] == "consumida"
    assert historial["cierre"] == cierre
    assert vendedor.pedir("GET", f"/cierres/{cierre['id']}").json() == cierre

    # Ya cerrada, no admite otro cierre ni otra reserva.
    assert cerrar(encargada, oferta, version + 2).status_code == 422
    assert reservar(encargada, oferta, version + 2).status_code == 422
    assert liberar(encargada, oferta, reserva, version + 2).status_code == 422


def test_cierre_directo_sin_reserva(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    r = cerrar(encargada, oferta, version)
    assert r.status_code == 200, r.text
    assert "reserva_id" not in r.json()
    assert operaciones(encargada, oferta)["reservas"] == []


@pytest.mark.parametrize(
    ("visibilidad", "disponibilidad"),
    [
        ("borrador", "disponible"),
        ("oculta", "disponible"),
        ("retirada", "disponible"),
        ("retirada", "vendida"),
        ("publicada", "vendida"),
    ],
)
def test_estados_que_no_se_cierran(
    visibilidad: str, disponibilidad: str, encargada: Sesion, administrador: Engine
) -> None:
    oferta, version = publicada(encargada)
    poner(administrador, oferta, visibilidad, disponibilidad)
    r = cerrar(encargada, oferta, version)
    assert r.status_code == 422
    assert r.json()["campos"] == ["no_se_puede_cerrar"]
    assert "cierre" not in operaciones(encargada, oferta)


def test_tipo_y_fecha_del_cierre(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    r = cerrar(encargada, oferta, version, tipo="alquiler")
    assert (r.status_code, r.json()["campos"]) == (422, ["tipo"])
    futura = (datetime.now(UTC) + timedelta(hours=1)).isoformat()
    r = cerrar(encargada, oferta, version, fecha=futura)
    assert (r.status_code, r.json()["campos"]) == (422, ["fecha"])
    for vieja in ("0001-01-01T00:00:00+14:00", "0206-12-27T00:00:00Z", "1999-12-31T23:59:59-03:00"):
        r = cerrar(encargada, oferta, version, fecha=vieja)
        assert (r.status_code, r.json()["campos"]) == (422, ["fecha"]), vieja
    assert encargada.leer(oferta)["version"] == version
    assert cerrar(encargada, oferta, version, fecha="2026-12-27T15:00:00").status_code == 400
    reloj_adelantado = (datetime.now(UTC) + timedelta(minutes=2)).isoformat()
    assert cerrar(encargada, oferta, version, fecha=reloj_adelantado).status_code == 200


def test_un_alquiler_no_lleva_importe(
    encargada: Sesion, administrador: Engine, contrato: dict[str, Any]
) -> None:
    oferta, version = publicada(encargada)
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE oferta SET operacion = 'alquiler' WHERE id = :o"), {"o": oferta}
        )
    con_importe = cerrar(encargada, oferta, version, tipo="alquiler", importe_usd=IMPORTE)
    assert con_importe.status_code == 400
    r = cerrar(encargada, oferta, version, tipo="alquiler")
    assert r.status_code == 200, r.text
    validador(contrato, "Cierre").validate(r.json())
    assert r.json()["importe_pendiente"] is False
    assert encargada.leer(oferta)["disponibilidad"] == "alquilada"
    cierre = r.json()["id"]
    assert encargada.pedir("GET", f"/cierres/{cierre}/importes").status_code == 404
    r = corregir(encargada, cierre, 1, IMPORTE)
    assert (r.status_code, r.json()["campos"]) == (422, ["solo_ventas"])


# Importes


def test_importe_con_correcciones(
    vendedor: Sesion, encargada: Sesion, administrador: Engine, contrato: dict[str, Any]
) -> None:
    oferta, version = publicada(encargada)
    r = cerrar(encargada, oferta, version, importe_usd="700000.00")
    assert r.status_code == 200, r.text
    assert r.json()["importe_pendiente"] is False
    assert "700000" not in r.text
    cierre = r.json()["id"]
    ruta = f"/cierres/{cierre}/importes"

    r = corregir(encargada, cierre, 1, IMPORTE, "Según la escritura")
    assert r.status_code == 200, r.text
    validador(contrato, "DetallePrivado").validate(r.json())
    assert r.json()["version"] == 2
    assert [(v["numero"], v["importe_usd"]) for v in r.json()["historial"]] == [
        (1, "700000.00"),
        (2, IMPORTE),
    ]
    assert encargada.pedir("GET", ruta).json() == r.json()

    vieja = corregir(encargada, cierre, 1, "1.00")
    assert (vieja.status_code, vieja.json()["version_actual"]) == (409, 2)
    for malo in ("0.00", "1000000000.00", "12500", "-1.00", "1.000,00"):
        assert corregir(encargada, cierre, 2, malo).status_code == 400, malo
    assert corregir(encargada, cierre, 2, "1.00", "  ").status_code == 400

    # El vendedor no ve ni carga importes, y ninguna otra respuesta los muestra.
    assert vendedor.pedir("GET", ruta).status_code == 403
    assert corregir(vendedor, cierre, 2, "1.00").status_code == 403
    for publico in (
        f"/ofertas/{oferta}/operaciones",
        f"/cierres/{cierre}",
        f"/ofertas/{oferta}",
        "/ofertas",
        f"/ofertas/{oferta}/publicaciones",
    ):
        assert "734519" not in encargada.pedir("GET", publico).text
    # Tampoco queda en la actividad ni en los comandos.
    with administrador.connect() as conexion:
        for tabla in ("actividad", "comando"):
            todo = conexion.scalar(text(f"SELECT string_agg(t::text, ' ') FROM {tabla} t"))  # noqa: S608
            assert "734519" not in todo


def test_venta_sin_importe_queda_pendiente(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    cierre = cerrar(encargada, oferta, version).json()["id"]
    detalle = encargada.pedir("GET", f"/cierres/{cierre}/importes").json()
    assert detalle == {"cierre_id": cierre, "version": 1, "historial": []}
    assert corregir(encargada, cierre, 1, "999999999.99").status_code == 200
    assert encargada.pedir("GET", f"/cierres/{cierre}").json()["importe_pendiente"] is False


def test_dos_correcciones_a_la_vez(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    cierre = cerrar(encargada, oferta, version).json()["id"]
    with ThreadPoolExecutor(2) as hilos:
        pedidos = [hilos.submit(corregir, encargada, cierre, 1, i) for i in ("1.00", "2.00")]
        assert sorted(p.result().status_code for p in pedidos) == [200, 409]


# Lo comprometido


def test_lo_comprometido_no_se_ofrece(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    revision_publica = encargada.leer(oferta)["revision_publica_id"]
    reservar(encargada, oferta, version)
    previa = encargada.previa(oferta, revision_publica).json()
    assert previa["faltantes"] == ["no_disponible"]
    assert "ficha" not in previa


def test_una_reservada_se_corrige_y_se_aprueba(vendedor: Sesion, encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    reservar(vendedor, oferta, version)
    nueva = vendedor.guardar(oferta, version + 1, COMPLETO | {"zona": "Rojas"})
    v = nueva["version_oferta"]
    assert encargada.permiso(oferta, nueva["id"], v).status_code == 200
    assert vendedor.decidir(oferta, nueva["id"], "enviar", v + 1).status_code == 200
    r = encargada.decidir(oferta, nueva["id"], "aprobar", v + 2)
    assert r.status_code == 200, r.text
    assert r.json()["disponibilidad"] == "reservada"
    assert r.json()["revision_publica_id"] == nueva["id"]


def test_una_cerrada_no_se_edita_y_conserva_lo_pendiente(encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    borrador = encargada.guardar(oferta, version, COMPLETO | {"zona": "Rojas"})
    r = cerrar(encargada, oferta, borrador["version_oferta"])
    assert r.status_code == 200, r.text
    v = r.json()["version_oferta"]
    editar = encargada.pedir("PUT", f"/ofertas/{oferta}/borrador", COMPLETO, version=v)
    assert editar.status_code == 422
    assert encargada.decidir(oferta, borrador["id"], "enviar", v).status_code == 422
    ruta = f"/ofertas/{oferta}/revisiones/{borrador['id']}"
    assert encargada.pedir("GET", ruta).json()["estado"] == "borrador"


# Volver a ofrecer


def test_reofertar_una_vendida(
    vendedor: Sesion, encargada: Sesion, contrato: dict[str, Any]
) -> None:
    oferta, version = publicada(encargada)
    # Un borrador posterior sin aprobar no pasa a la nueva: pasa lo aprobado.
    borrador = encargada.guardar(oferta, version, COMPLETO | {"zona": "Sin aprobar"})
    v = cerrar(encargada, oferta, borrador["version_oferta"]).json()["version_oferta"]
    antes = encargada.leer(oferta)
    assert reofertar(vendedor, oferta, v, "la-014-b").status_code == 403

    usada = reofertar(encargada, oferta, v, "la-014")
    assert (usada.status_code, usada.json()["campos"]) == (409, ["referencia"])
    r = reofertar(encargada, oferta, v, "la-014-b", "alquiler")
    assert r.status_code == 200, r.text
    nueva = r.json()
    validador(contrato, "Oferta").validate(nueva)
    assert nueva["origen_id"] == oferta
    assert nueva["inmueble_id"] == antes["inmueble_id"]
    assert (
        nueva["operacion"],
        nueva["visibilidad"],
        nueva["disponibilidad"],
        nueva["version"],
    ) == (
        "alquiler",
        "borrador",
        "disponible",
        1,
    )
    assert "revision_publica_id" not in nueva
    ruta = f"/ofertas/{nueva['id']}/revisiones/{nueva['revision_trabajo_id']}"
    copia = encargada.pedir("GET", ruta).json()
    assert copia["contenido"] == COMPLETO | {"precio": {"modo": "pendiente"}}
    assert (copia["numero"], copia["estado"]) == (1, "borrador")
    assert "autorizacion" not in copia
    assert operaciones(encargada, nueva["id"])["reservas"] == []
    assert encargada.leer(oferta) == antes

    # El inmueble ya tiene una oferta abierta.
    assert reofertar(encargada, oferta, v, "la-014-c").status_code == 409


def test_reofertar_una_retirada(encargada: Sesion, administrador: Engine) -> None:
    oferta, version = publicada(encargada)
    for visibilidad, estado in (
        ("publicada", "disponible"),
        ("oculta", "disponible"),
        ("publicada", "reservada"),
    ):
        poner(administrador, oferta, visibilidad, estado)
        r = reofertar(encargada, oferta, version, "la-014-b")
        assert (r.status_code, r.json()["campos"]) == (422, ["oferta_abierta"])
    poner(administrador, oferta, "retirada", "disponible")
    assert reofertar(encargada, oferta, version, "la-014-b").status_code == 200


# Permisos y separación


def test_el_colaborador_no_opera(colaborador: Sesion, encargada: Sesion) -> None:
    oferta, version = publicada(encargada)
    cierre = cerrar(encargada, oferta, version).json()["id"]
    assert colaborador.pedir("GET", f"/ofertas/{oferta}/operaciones").status_code == 403
    assert colaborador.pedir("GET", f"/cierres/{cierre}").status_code == 403
    assert colaborador.pedir("GET", f"/cierres/{cierre}/importes").status_code == 403
    assert reservar(colaborador, oferta, version + 1).status_code == 403
    assert cerrar(colaborador, oferta, version + 1).status_code == 403
    assert reofertar(colaborador, oferta, version + 1, "la-014-b").status_code == 403


def test_otra_agencia_no_ve_ni_opera(encargada: Sesion, otra: Sesion) -> None:
    oferta, version = publicada(encargada)
    reserva = reservar(encargada, oferta, version).json()["id"]
    assert otra.pedir("GET", f"/ofertas/{oferta}/operaciones").status_code == 404
    assert reservar(otra, oferta, version + 1).status_code == 404
    assert liberar(otra, oferta, reserva, version + 1).status_code == 404
    assert cerrar(otra, oferta, version + 1).status_code == 404
    r = cerrar(encargada, oferta, version + 1, importe_usd=IMPORTE)
    cierre = r.json()["id"]
    assert otra.pedir("GET", f"/cierres/{cierre}").status_code == 404
    assert otra.pedir("GET", f"/cierres/{cierre}/importes").status_code == 404
    assert corregir(otra, cierre, 1, "1.00").status_code == 404
    assert reofertar(otra, oferta, version + 2, "ajena").status_code == 404
    assert encargada.pedir("GET", f"/cierres/{cierre}/importes").json()["version"] == 1


# La base por sí sola


def error_de(excepcion: pytest.ExceptionInfo[DBAPIError]) -> str | None:
    estado: str | None = getattr(excepcion.value.orig, "sqlstate", None)
    return estado


INSERTAR_RESERVA = (
    "INSERT INTO reserva (agencia_id, id, oferta_id, responsable_id, estado)"
    " VALUES (:a, :id, :oferta, :membresia, 'activa')"
)
INSERTAR_CIERRE = (
    "INSERT INTO cierre (agencia_id, id, oferta_id, tipo, fecha, actor_id)"
    " VALUES (:a, :id, :oferta, :tipo, now(), :membresia)"
)
INSERTAR_IMPORTE = (
    "INSERT INTO importe_cierre (agencia_id, id, cierre_id, numero, importe, actor_id, motivo)"
    " VALUES (:a, gen_random_uuid(), :cierre, 1, :importe, :membresia, 'Carga')"
)


def test_la_base_separa_y_limita(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    ids = {}
    for agencia in agencias:
        valores: dict[str, object] = {
            "a": agencia.id,
            "oferta": agencia.oferta,
            "membresia": agencia.membresia,
        }
        ids[agencia.id] = uuid4()
        with grupos.escritura.transaccion(agencia=agencia.id) as conexion:
            conexion.execute(text(INSERTAR_RESERVA), {**valores, "id": uuid4()})
            conexion.execute(
                text(INSERTAR_CIERRE), {**valores, "id": ids[agencia.id], "tipo": "venta"}
            )
            conexion.execute(
                text(INSERTAR_IMPORTE), {**valores, "cierre": ids[agencia.id], "importe": 10}
            )
    de_a: dict[str, object] = {
        "a": a.id,
        "oferta": a.oferta,
        "membresia": a.membresia,
        "cierre": ids[a.id],
        "id": uuid4(),
        "tipo": "venta",
        "importe": 5,
    }
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        for tabla in ("reserva", "cierre", "importe_cierre"):
            assert conexion.scalar(text(f"SELECT count(*) FROM {tabla}")) == 1  # noqa: S608
        # Lo de la otra agencia no se ve ni se cambia.
        cambio = conexion.execute(
            text("UPDATE cierre SET version = 9 WHERE id = :id"), {"id": ids[b.id]}
        )
        assert cambio.rowcount == 0
    for orden, esperado in (
        (INSERTAR_RESERVA, "23505"),
        (INSERTAR_CIERRE, "23505"),
        (INSERTAR_IMPORTE, "23505"),
        ("UPDATE reserva SET estado = 'liberada'", "23514"),
        (
            "UPDATE reserva SET estado = 'liberada', final_en = now(), final_por = :membresia",
            "23514",
        ),
        ("UPDATE reserva SET oferta_id = oferta_id", "42501"),
        ("DELETE FROM reserva", "42501"),
        ("UPDATE cierre SET fecha = now()", "42501"),
        ("DELETE FROM cierre", "42501"),
        ("UPDATE importe_cierre SET importe = 1", "42501"),
        ("DELETE FROM importe_cierre", "42501"),
        (INSERTAR_CIERRE.replace(":a,", f"'{b.id}',"), "42501"),
    ):
        with (
            pytest.raises(DBAPIError) as error,
            grupos.escritura.transaccion(agencia=a.id) as conexion,
        ):
            conexion.execute(text(orden), de_a)
        assert error_de(error) == esperado, orden


@pytest.mark.parametrize(("tipo", "importe"), [("alquiler", 10), ("venta", 0), ("venta", 10**9)])
def test_la_base_rechaza_importes_invalidos(
    tipo: str, importe: int, grupos: Grupos, agencias: DosAgencias
) -> None:
    a = agencias[0]
    valores = {
        "a": a.id,
        "id": uuid4(),
        "oferta": a.oferta,
        "membresia": a.membresia,
        "tipo": tipo,
        "importe": importe,
    }
    with (
        pytest.raises(DBAPIError) as error,
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        conexion.execute(text(INSERTAR_CIERRE), valores)
        conexion.execute(text(INSERTAR_IMPORTE), {**valores, "cierre": valores["id"]})
    assert error_de(error) == "23514"
