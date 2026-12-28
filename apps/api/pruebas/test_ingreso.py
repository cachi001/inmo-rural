"""Validación del token y lectura de la configuración. Sin base ni red."""

from pathlib import Path
from time import time

import jwt
import pytest

from firma import EMISOR, ORIGEN, Firmante
from inmorural_api.auth.configuracion import ConfiguracionClerk
from inmorural_api.auth.token import TokenInvalido, verificar


def rechazado(token: str, firmante: Firmante) -> bool:
    try:
        verificar(token, firmante.configuracion())
    except TokenInvalido:
        return True
    return False


def test_token_vigente_identifica_a_la_persona(firmante: Firmante) -> None:
    identidad = verificar(firmante.token("user_1"), firmante.configuracion())
    assert (identidad.emisor, identidad.sujeto, identidad.segundo_factor) == (
        EMISOR,
        "user_1",
        False,
    )


@pytest.mark.parametrize(
    "cambios",
    [
        {"exp": int(time()) - 60},
        # Lejos en el futuro: la hora se calcula al juntar las pruebas, no al correr esta.
        {"nbf": int(time()) + 3600},
        {"iss": "https://otro.invalid"},
        {"azp": "https://ajeno.invalid"},
        {"azp": None},
        {"azp": ["https://sitio.ensayo.invalid"]},
        {"exp": None},
        {"nbf": None},
        {"iat": None},
        {"iss": None},
        {"sub": None},
        {"sub": ""},
        {"aud": "otra-aplicacion"},
        {"sts": "pending"},
    ],
    ids=str,
)
def test_token_rechazado(cambios: dict[str, object], firmante: Firmante) -> None:
    datos = {"sujeto": "user_1"} | cambios
    assert rechazado(firmante.token(**datos), firmante)  # type: ignore[arg-type]


def test_otra_firma(firmante: Firmante) -> None:
    assert rechazado(Firmante().token("user_1"), firmante)


def test_el_token_no_elige_como_se_lo_verifica(firmante: Firmante) -> None:
    datos = {"iss": EMISOR, "sub": "user_1", "azp": ORIGEN, "nbf": 0, "exp": int(time()) + 60}
    sin_firma = jwt.encode(datos, None, algorithm="none")  # type: ignore[arg-type]
    compartida = jwt.encode(datos, "x" * 64, algorithm="HS256")
    for token in (sin_firma, compartida, "no-es-un-token", ""):
        assert rechazado(token, firmante)


@pytest.mark.parametrize(
    ("fva", "esperado"),
    [([1, 1], True), ([1, 0], True), ([1, -1], False), ([1], False), ("1,1", False), (None, False)],
)
def test_segundo_factor_segun_la_sesion(fva: object, esperado: bool, firmante: Firmante) -> None:
    identidad = verificar(firmante.token("user_1", fva=fva), firmante.configuracion())
    assert identidad.segundo_factor is esperado


def test_lee_la_configuracion_y_el_segundo_factor_apagado(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, firmante: Firmante
) -> None:
    firmante.instalar(tmp_path, monkeypatch)
    monkeypatch.setenv("INMORURAL_CLERK_ORIGENES", "https://Sitio.invalid:443, https://b.invalid:8")
    monkeypatch.delenv("INMORURAL_EXIGIR_SEGUNDO_FACTOR", raising=False)
    configuracion = ConfiguracionClerk.leer()
    assert configuracion.origenes == {"https://sitio.invalid", "https://b.invalid:8"}
    assert configuracion.exigir_segundo_factor is False
    monkeypatch.setenv("INMORURAL_EXIGIR_SEGUNDO_FACTOR", "si")
    assert ConfiguracionClerk.leer().exigir_segundo_factor is True


@pytest.mark.parametrize(
    ("variable", "valor"),
    [
        ("INMORURAL_CLERK_ORIGENES", ""),
        ("INMORURAL_CLERK_ORIGENES", "*"),
        ("INMORURAL_CLERK_ORIGENES", "https://sitio.invalid/ruta"),
        ("INMORURAL_EXIGIR_SEGUNDO_FACTOR", "true"),
    ],
)
def test_configuracion_mal_escrita_no_arranca(
    variable: str,
    valor: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    firmante: Firmante,
) -> None:
    firmante.instalar(tmp_path, monkeypatch)
    monkeypatch.setenv(variable, valor)
    with pytest.raises(ValueError, match=variable):
        ConfiguracionClerk.leer()
