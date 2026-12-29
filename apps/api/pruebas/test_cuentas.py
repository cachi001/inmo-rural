"""El módulo que usa la clave secreta de Clerk, contra un servidor local que lo imita."""

import json
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Event, Thread
from urllib.parse import parse_qs, urlsplit
from uuid import uuid4

import pytest

from inmorural_api.auth.cuentas import (
    ClaveNoAdmitida,
    CorreoEnUso,
    CuentasDeClerk,
    CuentasDeEnsayo,
    CuentasNoDisponibles,
    abrir_cuentas,
)
from inmorural_comun.secretos import SecretoFaltante

SECRETA = "sk_test_" + "a1" * 12
CORREO = "diego.sosa+campo@example.com"
CLAVE = "Hq7m-Xw3R-tK9f-Np4d-Vc6y"


@dataclass
class Imitacion:
    """Responde lo que se le indica y guarda lo que recibió."""

    direccion: str = ""
    estado: int = 200
    datos: object = None
    cabeceras: dict[str, str] = field(default_factory=dict)
    recibidos: list[tuple[str, str, dict[str, str], object]] = field(default_factory=list)
    soltar: Event = field(default_factory=Event)
    demorar: bool = False


@pytest.fixture
def clerk() -> Iterator[Imitacion]:
    imitacion = Imitacion()

    class Atender(BaseHTTPRequestHandler):
        def _responder(self) -> None:
            largo = int(self.headers.get("Content-Length", 0))
            cuerpo = json.loads(self.rfile.read(largo)) if largo else None
            imitacion.recibidos.append((self.command, self.path, dict(self.headers), cuerpo))
            if imitacion.demorar:
                imitacion.soltar.wait(5)
            contenido = (
                imitacion.datos
                if isinstance(imitacion.datos, bytes)
                else json.dumps(imitacion.datos).encode()
            )
            self.send_response(imitacion.estado)
            for nombre, valor in imitacion.cabeceras.items():
                self.send_header(nombre, valor)
            self.send_header("Content-Length", str(len(contenido)))
            self.end_headers()
            self.wfile.write(contenido)

        do_GET = do_POST = do_PATCH = _responder

        def log_message(self, *_: object) -> None:
            """Sin salida."""

    servidor = ThreadingHTTPServer(("127.0.0.1", 0), Atender)
    imitacion.direccion = f"http://127.0.0.1:{servidor.server_port}/v1"
    Thread(target=servidor.serve_forever, daemon=True).start()
    yield imitacion
    imitacion.soltar.set()
    servidor.shutdown()
    servidor.server_close()


@pytest.fixture
def cuentas(clerk: Imitacion) -> CuentasDeClerk:
    return CuentasDeClerk(SECRETA, clerk.direccion, espera=1)


OTRO = {"id": "idn_2", "email_address": "otro@example.com", "verification": None}


def usuario(
    correo: str = CORREO, estado: str = "verified", estrategia: str = "email_code", **mas: object
) -> dict[str, object]:
    verificacion = {"status": estado, "strategy": estrategia}
    return {
        "id": "user_2abc",
        "primary_email_address_id": "idn_1",
        "email_addresses": [{"id": "idn_1", "email_address": correo, "verification": verificacion}],
        "private_metadata": {},
    } | mas


def errores(*codigos: str) -> dict[str, object]:
    # Los textos repiten lo enviado, como puede pasar en una respuesta real.
    return {"errors": [{"code": c, "message": CORREO, "long_message": CLAVE} for c in codigos]}


def test_busca_por_correo_exacto(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    alta = uuid4()
    clerk.datos = [usuario(private_metadata={"inmorural_alta": str(alta)})]
    cuenta = cuentas.buscar(CORREO.upper())
    assert cuenta is not None
    assert (cuenta.sujeto, cuenta.correo_verificado, cuenta.alta) == ("user_2abc", True, alta)
    metodo, ruta, cabeceras, _ = clerk.recibidos[0]
    assert (metodo, urlsplit(ruta).path) == ("GET", "/v1/users")
    assert parse_qs(urlsplit(ruta).query) == {"email_address": [CORREO.upper()]}
    assert cabeceras["Authorization"] == f"Bearer {SECRETA}"


def test_admite_la_respuesta_por_paginas(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.datos = {"data": [usuario()], "cursor": None}
    assert cuentas.buscar(CORREO) is not None


@pytest.mark.parametrize("datos", [[], [usuario("otra@example.com")], [{"id": 3}, "x"]])
def test_no_confunde_con_otra_cuenta(
    datos: object, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.datos = datos
    assert cuentas.buscar(CORREO) is None


@pytest.mark.parametrize(
    ("estado", "estrategia", "verificado"),
    [
        ("verified", "email_code", True),
        ("verified", "reset_password_email_code", True),
        ("unverified", "email_code", False),
        ("expired", "email_code", False),
        # Lo cargó una API: nadie probó que el correo sea suyo.
        ("verified", "admin", False),
    ],
)
def test_solo_cuenta_como_verificado_si_lo_confirmo_la_persona(
    estado: str, estrategia: str, verificado: bool, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.datos = [usuario(estado=estado, estrategia=estrategia)]
    cuenta = cuentas.buscar(CORREO)
    assert cuenta is not None
    assert cuenta.correo_verificado is verificado


def test_sin_verificacion_no_esta_verificado(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.datos = [
        usuario(email_addresses=[{"email_address": CORREO, "verification": None}]),
    ]
    cuenta = cuentas.buscar(CORREO)
    assert cuenta is not None
    assert not cuenta.correo_verificado


def test_prefiere_la_verificada(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.datos = [usuario(estado="unverified", id="user_sin"), usuario(id="user_con")]
    cuenta = cuentas.buscar(CORREO)
    assert cuenta is not None
    assert cuenta.sujeto == "user_con"


def test_crea_la_cuenta_sin_dar_el_correo_por_verificado(
    clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.datos, alta = usuario(), uuid4()
    assert cuentas.crear(correo=CORREO, clave=CLAVE, alta=alta) == "user_2abc"
    metodo, ruta, _, cuerpo = clerk.recibidos[0]
    assert (metodo, ruta) == ("POST", "/v1/users")
    assert cuerpo == {
        "email_address": [CORREO],
        "email_address_identification_status": ["reserved"],
        "password": CLAVE,
        "private_metadata": {"inmorural_alta": str(alta)},
    }


def test_cambia_la_clave_y_cierra_las_sesiones(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.datos = usuario()
    cuentas.cambiar_clave("user_2abc", CLAVE)
    metodo, ruta, _, cuerpo = clerk.recibidos[0]
    assert (metodo, ruta) == ("PATCH", "/v1/users/user_2abc")
    assert cuerpo == {"password": CLAVE, "sign_out_of_other_sessions": True}


def test_un_sujeto_no_cambia_la_ruta(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.datos = usuario()
    cuentas.cambiar_clave("../organizations?x=1", CLAVE)
    assert clerk.recibidos[0][1] == "/v1/users/..%2Forganizations%3Fx%3D1"


@pytest.mark.parametrize(("estado", "actual"), [(200, True), (422, False), (400, False)])
def test_comprueba_la_clave_vigente(
    estado: int, actual: bool, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.estado, clerk.datos = estado, {"verified": True} if actual else errores("x")
    assert cuentas.es_la_actual("user_2abc", CLAVE) is actual
    assert clerk.recibidos[0][1] == "/v1/users/user_2abc/verify_password"


@pytest.mark.parametrize(
    ("cambios", "otros"),
    [
        ({}, False),
        ({"totp_enabled": False, "passkeys": [], "external_accounts": []}, False),
        ({"email_addresses": [OTRO, OTRO]}, True),
        ({"email_addresses": []}, True),
        ({"external_accounts": [{"provider": "oauth_google"}]}, True),
        ({"passkeys": [{"id": "idn_9"}]}, True),
        ({"phone_numbers": [{"id": "idn_9"}]}, True),
        ({"totp_enabled": True}, True),
    ],
)
def test_reconoce_otros_medios_de_ingreso(
    cambios: dict[str, object], otros: bool, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.datos = usuario() | cambios
    assert cuentas.tiene_otros_medios("user_2abc") is otros
    assert clerk.recibidos[0][:2] == ("GET", "/v1/users/user_2abc")


@pytest.mark.parametrize(
    ("estado", "estrategia", "principal", "confirmado"),
    [
        ("verified", "email_code", "idn_1", True),
        ("unverified", "email_code", "idn_1", False),
        # Cargado por la API: no prueba que la persona reciba ese correo.
        ("verified", "admin", "idn_1", False),
        ("verified", "email_code", "idn_7", False),
    ],
)
def test_reconoce_el_correo_confirmado(
    estado: str,
    estrategia: str,
    principal: str,
    confirmado: bool,
    clerk: Imitacion,
    cuentas: CuentasDeClerk,
) -> None:
    clerk.datos = usuario(estado=estado, estrategia=estrategia) | {
        "primary_email_address_id": principal
    }
    assert cuentas.correo_confirmado("user_2abc") is confirmado


def test_distingue_el_correo_principal(clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.datos = [usuario()]
    propio = cuentas.buscar(CORREO)
    clerk.datos = [usuario(primary_email_address_id="idn_7")]
    agregado = cuentas.buscar(CORREO)
    assert propio is not None
    assert agregado is not None
    assert (propio.correo_principal, agregado.correo_principal) == (True, False)


ACCIONES: dict[str, Callable[[CuentasDeClerk], object]] = {
    "buscar": lambda c: c.buscar(CORREO),
    "crear": lambda c: c.crear(correo=CORREO, clave=CLAVE, alta=uuid4()),
    "cambiar_clave": lambda c: c.cambiar_clave("user_2abc", CLAVE),
    "es_la_actual": lambda c: c.es_la_actual("user_2abc", CLAVE),
    "tiene_otros_medios": lambda c: c.tiene_otros_medios("user_2abc"),
    "correo_confirmado": lambda c: c.correo_confirmado("user_2abc"),
}


@pytest.mark.parametrize("accion", ACCIONES)
@pytest.mark.parametrize("estado", [401, 403, 404, 429, 500, 503])
def test_una_falla_de_clerk_no_se_toma_por_respuesta(
    accion: str, estado: int, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.estado, clerk.datos = estado, errores("algo")
    with pytest.raises(CuentasNoDisponibles):
        ACCIONES[accion](cuentas)


@pytest.mark.parametrize("accion", ["buscar", "crear", "tiene_otros_medios", "correo_confirmado"])
@pytest.mark.parametrize("datos", [b"<html>", None, 3, {"otra": 1}])
def test_una_respuesta_rara_no_se_toma_por_buena(
    accion: str, datos: object, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.datos = datos
    with pytest.raises(CuentasNoDisponibles):
        ACCIONES[accion](cuentas)


@pytest.mark.parametrize("codigo", ["form_identifier_exists", "email_address_exists"])
@pytest.mark.parametrize("estado", [400, 422])
def test_correo_en_uso(codigo: str, estado: int, clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.estado, clerk.datos = estado, errores(codigo)
    with pytest.raises(CorreoEnUso):
        ACCIONES["crear"](cuentas)


@pytest.mark.parametrize("codigo", ["form_password_pwned", "form_password_length_too_short"])
@pytest.mark.parametrize("accion", ["crear", "cambiar_clave"])
def test_clave_no_admitida(
    codigo: str, accion: str, clerk: Imitacion, cuentas: CuentasDeClerk
) -> None:
    clerk.estado, clerk.datos = 422, errores(codigo)
    with pytest.raises(ClaveNoAdmitida):
        ACCIONES[accion](cuentas)


@pytest.mark.parametrize("accion", ACCIONES)
def test_no_espera_para_siempre(accion: str, clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.demorar = True
    with pytest.raises(CuentasNoDisponibles):
        ACCIONES[accion](CuentasDeClerk(SECRETA, clerk.direccion, espera=0.2))


@pytest.mark.parametrize("estado", [301, 302, 307, 308])
def test_no_sigue_redirecciones(estado: int, clerk: Imitacion, cuentas: CuentasDeClerk) -> None:
    clerk.estado, clerk.datos = estado, {}
    clerk.cabeceras["Location"] = f"{clerk.direccion}/otro"
    with pytest.raises(CuentasNoDisponibles):
        ACCIONES["buscar"](cuentas)
    assert len(clerk.recibidos) == 1


@pytest.mark.parametrize("accion", ACCIONES)
def test_ni_el_error_ni_la_salida_muestran_datos(
    accion: str,
    clerk: Imitacion,
    cuentas: CuentasDeClerk,
    capsys: pytest.CaptureFixture[str],
) -> None:
    clerk.estado, clerk.datos = 500, errores("algo")
    sin_servidor = CuentasDeClerk(SECRETA, "http://127.0.0.1:1/v1", espera=0.2)
    for cual in (cuentas, sin_servidor):
        with pytest.raises(CuentasNoDisponibles) as error:
            ACCIONES[accion](cual)
        assert error.value.__cause__ is None
        assert error.value.__suppress_context__ or error.value.__context__ is None
        texto = repr(error.value) + repr(cual)
        assert not any(dato in texto for dato in (SECRETA, CORREO, CLAVE))
    salida = capsys.readouterr()
    assert not any(dato in salida.out + salida.err for dato in (SECRETA, CORREO, CLAVE))


# Apertura y reemplazo de ensayo


def test_sin_la_clave_no_abre(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("INMORURAL_CLERK_GESTION", str(tmp_path))
    for emisor in ("https://ensayo.invalid", "https://real.clerk.accounts.dev"):
        with pytest.raises(SecretoFaltante, match="clerk_clave_secreta"):
            abrir_cuentas(emisor)


def test_el_reemplazo_es_solo_para_ensayo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("INMORURAL_CLERK_GESTION", str(tmp_path))
    archivo = tmp_path / "clerk_clave_secreta"
    archivo.write_text(SECRETA, encoding="utf-8")
    assert isinstance(abrir_cuentas("https://identidad.ensayo.invalid"), CuentasDeEnsayo)
    for emisor in ("https://real.clerk.accounts.dev", "https://ensayo.invalid.example.com"):
        assert isinstance(abrir_cuentas(emisor), CuentasDeClerk)
    archivo.write_text("otra-cosa", encoding="utf-8")
    with pytest.raises(ValueError, match="clerk_clave_secreta") as error:
        abrir_cuentas("https://real.clerk.accounts.dev")
    assert "otra-cosa" not in str(error.value)


def test_el_reemplazo_se_comporta_como_clerk() -> None:
    cuentas, alta = CuentasDeEnsayo(), uuid4()
    assert cuentas.buscar(CORREO) is None
    sujeto = cuentas.crear(correo=CORREO, clave=CLAVE, alta=alta)
    cuenta = cuentas.buscar(CORREO.upper())
    assert cuenta is not None
    assert (cuenta.sujeto, cuenta.correo_verificado, cuenta.alta) == (sujeto, False, alta)
    with pytest.raises(CorreoEnUso):
        cuentas.crear(correo=CORREO.upper(), clave=CLAVE, alta=alta)
    assert cuentas.es_la_actual(sujeto, CLAVE)
    cuentas.cambiar_clave(sujeto, "una frase larga y propia")
    assert not cuentas.es_la_actual(sujeto, CLAVE)
    with pytest.raises(CuentasNoDisponibles):
        cuentas.cambiar_clave("user_ajeno", CLAVE)
