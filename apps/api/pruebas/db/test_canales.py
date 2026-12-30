"""Canales externos y sus bajas con constancia (C-24a), con dos agencias y la base real."""

from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion, lista_para_enviar, sumar
from sqlalchemy import Engine, text
from sqlalchemy.exc import DBAPIError

import inmorural_api
from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import Firmante
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos

pytestmark = pytest.mark.integracion

CONSTANCIA = "El enlace del aviso dice que no está disponible."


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


class Integrante(Sesion):
    membresia: UUID


Crear = Callable[..., Integrante]


@pytest.fixture
def alguien(
    cliente: TestClient, firmante: Firmante, agencias: DosAgencias, administrador: Engine
) -> Crear:
    def crear(perfil: str = "vendedor", agencia: Agencia = agencias[0]) -> Integrante:
        persona = sumar(administrador, agencia, perfil)
        nueva = Integrante(cliente, firmante, agencia.id, persona)
        with administrador.connect() as conexion:
            nueva.membresia = conexion.execute(
                text("SELECT id FROM membresia WHERE agencia_id = :a AND persona_id = :p"),
                {"a": agencia.id, "p": persona},
            ).scalar_one()
        return nueva

    return crear


@pytest.fixture(autouse=True)
def sin_canales(administrador: Engine, agencias: DosAgencias) -> None:
    """Cada prueba empieza sin canales: hay solo dos lugares por agencia."""
    with administrador.begin() as conexion:
        conexion.execute(text("DELETE FROM baja_canal"))
        conexion.execute(text("DELETE FROM canal"))


def guardar(
    sesion: Sesion,
    titular: object,
    suplente: object,
    numero: int = 1,
    version: int | None = None,
    clave: UUID | None = None,
    **cambios: object,
) -> Any:  # noqa: ANN401
    cuerpo = {
        "nombre": f"Portal {numero}",
        "titular_id": str(titular),
        "suplente_id": str(suplente),
        "plazo_horas": 24,
    } | cambios
    return sesion.pedir("PUT", f"/canales/{numero}", cuerpo, clave, version)


def canales(sesion: Sesion) -> dict[str, Any]:
    r = sesion.pedir("GET", "/canales")
    assert r.status_code == 200, r.text
    return dict(r.json())


def bajas(sesion: Sesion, oferta: str) -> list[dict[str, Any]]:
    r = sesion.pedir("GET", f"/ofertas/{oferta}/bajas")
    assert r.status_code == 200, r.text
    return list(r.json()["items"])


def confirmar(
    sesion: Sesion, baja: dict[str, Any], clave: UUID | None = None, **cambios: object
) -> Any:  # noqa: ANN401
    cuerpo = {
        "canal_id": baja["canal_id"],
        "desde": baja["desde"],
        "resultado": "retirada",
        "constancia": CONSTANCIA,
    } | cambios
    return sesion.pedir("POST", f"/ofertas/{baja['oferta_id']}/bajas", cuerpo, clave)


def publicada(encargada: Sesion, referencia: str) -> str:
    oferta, borrador, version = lista_para_enviar(encargada, encargada, referencia)
    assert encargada.decidir(oferta, borrador, "enviar", version).status_code == 200
    assert encargada.decidir(oferta, borrador, "aprobar", version + 1).status_code == 200
    return oferta


def mover(sesion: Sesion, oferta: str, ruta: str, cuerpo: dict[str, Any]) -> dict[str, Any]:
    version = sesion.leer(oferta)["version"]
    r = sesion.pedir("POST", f"/ofertas/{oferta}/{ruta}", cuerpo, version=version)
    assert r.status_code == 200, r.text
    return dict(r.json())


def reservar(sesion: Sesion, oferta: str) -> str:
    return str(mover(sesion, oferta, "reservas", {"confirmado": True})["id"])


def liberar(sesion: Sesion, oferta: str, reserva: str) -> None:
    mover(sesion, oferta, f"reservas/{reserva}/liberacion", {"motivo": "Se arrepintió"})


def visibilidad(sesion: Sesion, oferta: str, accion: str) -> None:
    mover(sesion, oferta, "visibilidad", {"accion": accion, "motivo": "Lo pidió el dueño"})


def vender(sesion: Sesion, oferta: str) -> None:
    mover(sesion, oferta, "cierres", {"tipo": "venta", "fecha": "2026-12-27T15:00:00Z"})


# Canales


def test_cargar_y_cambiar_un_canal(
    encargada: Sesion, alguien: Crear, contrato: dict[str, Any]
) -> None:
    uno, dos, tres = alguien(), alguien(), alguien("encargado")
    clave = uuid4()
    r = guardar(encargada, uno.membresia, dos.membresia, clave=clave)
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Canal").validate(r.json())
    canal = r.json()
    assert (canal["version"], canal["listo"], canal["numero"]) == (1, True, 1)
    # Repetir el mismo pedido no crea otro.
    assert guardar(encargada, uno.membresia, dos.membresia, clave=clave).json() == canal

    # Sin versión o con una vieja no se pisa lo que cargó otra persona.
    for version in (None, 7):
        r = guardar(encargada, tres.membresia, dos.membresia, version=version)
        assert (r.status_code, r.json()["version_actual"]) == (409, 1)
    r = guardar(encargada, tres.membresia, dos.membresia, version=1, plazo_horas=48)
    assert r.status_code == 200, r.text
    assert (r.json()["id"], r.json()["version"]) == (canal["id"], 2)
    assert r.json()["titular"]["membresia_id"] == str(tres.membresia)

    assert guardar(encargada, uno.membresia, dos.membresia, numero=2).status_code == 200
    assert guardar(encargada, uno.membresia, dos.membresia, numero=3).status_code == 400
    # Los dos responsables ven los canales, aunque no los cambien.
    visto = canales(uno)
    validador(contrato, "Canales").validate(visto)
    assert [c["numero"] for c in visto["canales"]] == [1, 2]
    assert visto["total_de_bajas"] == 0


def test_quien_puede_ser_responsable(encargada: Sesion, otra: Sesion, alguien: Crear) -> None:
    vendedor, colaborador = alguien(), alguien("colaborador")
    ajeno = alguien(agencia=_de(otra))
    for titular, suplente, campos in (
        (vendedor.membresia, vendedor.membresia, ["suplente_id"]),
        (vendedor.membresia, colaborador.membresia, ["suplente_id"]),
        (ajeno.membresia, vendedor.membresia, ["titular_id"]),
        (uuid4(), uuid4(), ["titular_id", "suplente_id"]),
    ):
        r = guardar(encargada, titular, suplente)
        assert (r.status_code, r.json()["campos"]) == (422, campos)
    assert canales(encargada)["canales"] == []


def _de(sesion: Sesion) -> Agencia:
    nada = uuid4()
    return Agencia(sesion.agencia, sesion.persona, nada, nada, nada, nada, nada)


@pytest.mark.parametrize(
    "cambios",
    [
        {"plazo_horas": 0},
        {"plazo_horas": 169},
        {"plazo_horas": "24"},
        {"nombre": " .. "},
        {"nombre": ""},
        {"titular_id": None},
        {"horario": "8 a 12"},
    ],
)
def test_un_canal_mal_cargado(encargada: Sesion, alguien: Crear, cambios: dict[str, Any]) -> None:
    r = guardar(encargada, alguien().membresia, alguien().membresia, **cambios)
    assert r.status_code == 400, r.text


def test_permisos(encargada: Sesion, otra: Sesion, alguien: Crear) -> None:
    vendedor, colaborador = alguien(), alguien("colaborador")
    for sesion in (vendedor, colaborador):
        assert guardar(sesion, vendedor.membresia, uuid4()).status_code == 403
    assert colaborador.pedir("GET", "/canales").status_code == 403
    oferta = publicada(encargada, "cn-permisos")
    assert colaborador.pedir("GET", f"/ofertas/{oferta}/bajas").status_code == 403
    # Otra agencia no ve la oferta ni sus bajas.
    assert otra.pedir("GET", f"/ofertas/{oferta}/bajas").status_code == 404
    assert canales(otra)["canales"] == []


def test_dos_cargan_el_mismo_lugar_a_la_vez(encargada: Sesion, alguien: Crear) -> None:
    uno, dos = alguien(), alguien()
    with ThreadPoolExecutor(2) as hilos:
        codigos = [
            r.status_code
            for r in hilos.map(
                lambda n: guardar(encargada, uno.membresia, dos.membresia, nombre=n), "AB"
            )
        ]
    assert sorted(codigos) == [200, 409]


# Bajas


def test_una_reserva_deja_una_baja_por_canal(
    encargada: Sesion, alguien: Crear, contrato: dict[str, Any]
) -> None:
    titular, suplente = alguien(), alguien()
    guardar(encargada, titular.membresia, suplente.membresia, 1)
    guardar(encargada, suplente.membresia, titular.membresia, 2, plazo_horas=4)
    oferta = publicada(encargada, "cn-reserva")
    assert bajas(encargada, oferta) == []

    reserva = reservar(encargada, oferta)
    uno, dos = bajas(titular, oferta)
    validador(contrato, "BajasDeOferta").validate({"items": [uno, dos]})
    assert (uno["estado"], uno["puede_confirmar"], uno["titulo"]) == (
        "pendiente",
        True,
        COMPLETO["titulo"],
    )
    # La encargada las ve, pero no es responsable.
    lista = canales(encargada)
    assert lista["total_de_bajas"] == 2
    # Primero la que vence antes: la del plazo de 4 horas.
    assert [b["canal"] for b in lista["bajas"]] == ["Portal 2", "Portal 1"]
    assert not any(b["puede_confirmar"] for b in lista["bajas"])

    # Confirmar una no confirma la otra.
    r = confirmar(suplente, uno)
    assert r.status_code == 200, r.text
    validador(contrato, "BajaDeCanal").validate(r.json())
    assert (r.json()["estado"], r.json()["constancia"]) == ("confirmada", CONSTANCIA)
    assert [b["estado"] for b in bajas(encargada, oferta)] == ["confirmada", "pendiente"]
    assert canales(encargada)["total_de_bajas"] == 1

    # Venderla no vuelve a pedir la que ya se confirmó, ni cambia el plazo de la otra.
    vender(encargada, oferta)
    despues = bajas(encargada, oferta)
    assert [b["estado"] for b in despues] == ["confirmada", "pendiente"]
    assert (despues[1]["desde"], despues[1]["disponibilidad"]) == (dos["desde"], "vendida")
    assert reserva


def test_liberar_y_volver_a_reservar_pide_otra_baja(
    encargada: Sesion, alguien: Crear, administrador: Engine
) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia)
    oferta = publicada(encargada, "cn-otra-vez")
    reserva = reservar(encargada, oferta)
    (primera,) = bajas(titular, oferta)
    clave = uuid4()
    assert confirmar(titular, primera, clave).status_code == 200
    liberar(encargada, oferta, reserva)
    assert bajas(titular, oferta) == []
    # Mientras se ofrece no hay nada que confirmar, ni siquiera repitiendo el pedido anterior.
    assert confirmar(titular, primera).status_code == 409
    assert confirmar(titular, primera, clave).status_code == 409

    reservar(encargada, oferta)
    (segunda,) = bajas(titular, oferta)
    assert segunda["estado"] == "pendiente"
    assert segunda["desde"] != primera["desde"]
    # Una pantalla vieja no confirma la baja nueva.
    assert confirmar(titular, primera).status_code == 409
    assert confirmar(titular, segunda, resultado="no_publicada").status_code == 200
    with administrador.connect() as conexion:
        historial = conexion.scalar(
            text("SELECT count(*) FROM baja_canal WHERE oferta_id = :o"), {"o": oferta}
        )
    assert historial == 2


def test_ocultar_proteger_y_retirar_tambien_piden_la_baja(
    encargada: Sesion, alguien: Crear
) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia)
    for accion in ("ocultar", "proteger_ubicacion", "retirar"):
        oferta = publicada(encargada, f"cn-{accion.replace('_', '-')}")
        visibilidad(encargada, oferta, accion)
        (baja,) = bajas(titular, oferta)
        assert baja["estado"] == "pendiente", accion
        if accion != "ocultar":
            continue
        # Reservar no se puede oculta; mostrarla la vuelve a ofrecer.
        visibilidad(encargada, oferta, "mostrar")
        assert bajas(titular, oferta) == []


def test_ocultar_una_reservada_no_cambia_desde_cuando(encargada: Sesion, alguien: Crear) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia)
    oferta = publicada(encargada, "cn-oculta-reservada")
    reserva = reservar(encargada, oferta)
    (antes,) = bajas(titular, oferta)
    visibilidad(encargada, oferta, "ocultar")
    liberar(encargada, oferta, reserva)
    # Sigue oculta: nunca volvió a ofrecerse.
    (despues,) = bajas(titular, oferta)
    assert despues["desde"] == antes["desde"]


def test_lo_que_no_se_ofrecia_no_pide_bajas(encargada: Sesion, alguien: Crear) -> None:
    titular, suplente = alguien(), alguien()
    anterior = publicada(encargada, "cn-anterior")
    reservar(encargada, anterior)
    guardar(encargada, titular.membresia, suplente.membresia)
    # El canal se cargó después de reservarla.
    assert bajas(titular, anterior) == []
    # Un borrador descartado nunca se ofreció.
    borrador = encargada.oferta("cn-borrador")["id"]
    encargada.guardar(borrador, 1, COMPLETO)
    visibilidad(encargada, borrador, "retirar")
    assert bajas(titular, borrador) == []
    assert canales(titular)["total_de_bajas"] == 0


def test_solo_confirma_un_responsable_y_con_constancia(encargada: Sesion, alguien: Crear) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia)
    oferta = publicada(encargada, "cn-constancia")
    reservar(encargada, oferta)
    (baja,) = bajas(titular, oferta)
    for ajena in (encargada, alguien()):
        assert confirmar(ajena, baja).status_code == 403
    for vacia in ("", "   ", "...", None, "a" * 501):
        assert confirmar(titular, baja, constancia=vacia).status_code == 400
    assert confirmar(titular, baja, resultado="otra").status_code == 400
    assert confirmar(titular, baja, telefono="261").status_code == 400
    assert confirmar(titular, baja, canal_id=str(uuid4())).status_code == 404
    assert [b["estado"] for b in bajas(titular, oferta)] == ["pendiente"]


def test_dos_confirman_a_la_vez_y_repetir_no_duplica(encargada: Sesion, alguien: Crear) -> None:
    titular, suplente = alguien(), alguien()
    guardar(encargada, titular.membresia, suplente.membresia)
    oferta = publicada(encargada, "cn-a-la-vez")
    reservar(encargada, oferta)
    (baja,) = bajas(titular, oferta)
    clave = uuid4()
    with ThreadPoolExecutor(2) as hilos:
        respuestas = list(hilos.map(lambda s: confirmar(s, baja, clave), (titular, suplente)))
    assert sorted(r.status_code for r in respuestas) == [200, 409]
    gano = titular if respuestas[0].status_code == 200 else suplente
    repetida = confirmar(gano, baja, clave)
    assert (repetida.status_code, repetida.json()["estado"]) == (200, "confirmada")
    (final,) = bajas(encargada, oferta)
    assert "confirmada_por" in final


def test_un_canal_sin_responsable_queda_bloqueado(
    encargada: Sesion, alguien: Crear, administrador: Engine
) -> None:
    titular = alguien()
    for estado, perfil in (("suspendida", "vendedor"), ("activa", "colaborador")):
        suplente = alguien()
        version = next((c["version"] for c in canales(encargada)["canales"]), None)
        r = guardar(encargada, titular.membresia, suplente.membresia, version=version)
        assert r.status_code == 200, r.text
        oferta = publicada(encargada, f"cn-bloqueo-{estado}")
        reservar(encargada, oferta)
        with administrador.begin() as conexion:
            conexion.execute(
                text("UPDATE membresia SET estado = :e, perfil = :f WHERE id = :id"),
                {"e": estado, "f": perfil, "id": suplente.membresia},
            )
        (canal,) = canales(titular)["canales"]
        assert (canal["listo"], canal["suplente"]["activo"]) == (False, False)
        (baja,) = bajas(titular, oferta)
        assert (baja["estado"], baja["puede_confirmar"]) == ("pendiente", False)
        r = confirmar(titular, baja)
        assert (r.status_code, r.json()["campos"]) == (422, ["canal_bloqueado"])
        # Con otro suplente se puede confirmar.
        guardar(encargada, titular.membresia, alguien().membresia, version=canal["version"])
        assert confirmar(titular, baja).status_code == 200


def test_vence_sin_confirmarse_sola(
    encargada: Sesion, alguien: Crear, administrador: Engine
) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia)
    oferta = publicada(encargada, "cn-vencida")
    reservar(encargada, oferta)
    atras = "now() - interval '25 hours'"
    with administrador.begin() as conexion:
        # Sin disparadores: la fecha la mantiene la base.
        conexion.execute(text("SET LOCAL session_replication_role = replica"))
        conexion.execute(text(f"UPDATE canal SET creado_en = {atras}"))  # noqa: S608
        conexion.execute(
            text(f"UPDATE oferta SET no_se_ofrece_desde = {atras} WHERE id = :o"),  # noqa: S608
            {"o": oferta},
        )
    (baja,) = canales(titular)["bajas"]
    assert (baja["estado"], baja["puede_confirmar"]) == ("vencida", True)
    assert confirmar(titular, baja).status_code == 200


def test_cada_agencia_con_lo_suyo(
    encargada: Sesion, otra: Sesion, alguien: Crear, grupos: Grupos, agencias: DosAgencias
) -> None:
    propio = alguien()
    guardar(encargada, propio.membresia, alguien().membresia)
    oferta = publicada(encargada, "cn-aislada")
    reservar(encargada, oferta)
    (baja,) = bajas(propio, oferta)
    ajeno = alguien(agencia=agencias[1])
    guardar(otra, ajeno.membresia, alguien(agencia=agencias[1]).membresia)
    assert confirmar(ajeno, baja).status_code == 404
    # Con una sesión ajena sobre la ruta de esta agencia.
    intrusa = Sesion(ajeno.cliente, ajeno.firmante, encargada.agencia, ajeno.persona)
    assert confirmar(intrusa, baja).status_code == 404
    assert intrusa.pedir("GET", "/canales").status_code == 404
    with grupos.lectura.transaccion(agencia=agencias[1].id) as conexion:
        vistos = set(conexion.scalars(text("SELECT agencia_id FROM canal")))
    assert vistos == {agencias[1].id}


def test_la_base_no_deja_corregir_una_baja(
    encargada: Sesion, alguien: Crear, grupos: Grupos
) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia)
    oferta = publicada(encargada, "cn-fija")
    reservar(encargada, oferta)
    assert confirmar(titular, bajas(titular, oferta)[0]).status_code == 200
    for orden in ("UPDATE baja_canal SET constancia = 'otra'", "DELETE FROM baja_canal"):
        with (
            pytest.raises(DBAPIError) as error,
            grupos.escritura.transaccion(agencia=encargada.agencia) as conexion,
        ):
            conexion.execute(text(orden))
        assert getattr(error.value.orig, "sqlstate", None) == "42501"


def test_nada_de_esto_sale_en_publico(
    encargada: Sesion, alguien: Crear, cliente: TestClient, capfd: pytest.CaptureFixture[str]
) -> None:
    titular = alguien()
    guardar(encargada, titular.membresia, alguien().membresia, nombre="Portal secreto")
    oferta = publicada(encargada, "cn-publica")
    reservar(encargada, oferta)
    unica = "Constancia que no se difunde"
    assert confirmar(titular, bajas(titular, oferta)[0], constancia=unica).status_code == 200
    base = f"/api/v1/publico/ensayo-{encargada.agencia.hex[:12]}/ofertas"
    for ruta in (base, f"{base}/cn-publica"):
        r = cliente.get(ruta)
        assert r.status_code == 200, r.text
        assert unica not in r.text
        assert "Portal secreto" not in r.text
    salida = capfd.readouterr()
    assert unica not in salida.out + salida.err


def test_una_constancia_no_cambia_de_sitio(encargada: Sesion, alguien: Crear) -> None:
    titular, suplente = alguien(), alguien()
    guardar(encargada, titular.membresia, suplente.membresia, nombre="Portal Uno")
    oferta = publicada(encargada, "cn-renombrada")
    reservar(encargada, oferta)
    assert confirmar(titular, bajas(titular, oferta)[0]).json()["canal"] == "Portal Uno"
    # Sin nada pendiente, el lugar se puede usar para otro sitio.
    r = guardar(encargada, titular.membresia, suplente.membresia, version=1, nombre="Portal Dos")
    assert r.status_code == 200, r.text
    assert bajas(titular, oferta)[0]["canal"] == "Portal Uno"
    siguiente = publicada(encargada, "cn-despues")
    reservar(encargada, siguiente)
    assert bajas(titular, siguiente)[0]["canal"] == "Portal Dos"


def test_con_bajas_pendientes_no_cambia_el_nombre(encargada: Sesion, alguien: Crear) -> None:
    titular, suplente = alguien(), alguien()
    guardar(encargada, titular.membresia, suplente.membresia, nombre="Portal Uno")
    oferta = publicada(encargada, "cn-pendiente")
    reservar(encargada, oferta)
    r = guardar(encargada, titular.membresia, suplente.membresia, version=1, nombre="Portal Dos")
    assert (r.status_code, r.json()["campos"]) == (422, ["nombre"])
    (baja,) = bajas(titular, oferta)
    assert baja["canal"] == "Portal Uno"
    # Los responsables y el plazo sí: hace falta para destrabar un canal.
    otro = alguien().membresia
    r = guardar(encargada, titular.membresia, otro, version=1, nombre="Portal Uno", plazo_horas=48)
    assert (r.status_code, r.json()["plazo_horas"]) == (200, 48)
    # El otro canal se cargó después de reservarla: no tiene nada pendiente.
    assert guardar(encargada, titular.membresia, otro, 2, nombre="Redes").status_code == 200
    r = guardar(encargada, titular.membresia, otro, 2, version=1, nombre="Otras redes")
    assert r.status_code == 200, r.text
    assert confirmar(titular, baja).status_code == 200
    r = guardar(encargada, titular.membresia, otro, version=2, nombre="Portal Dos")
    assert r.status_code == 200, r.text
