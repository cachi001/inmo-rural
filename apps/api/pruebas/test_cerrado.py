"""Con la marca puesta, nada sale al público ni se copia, y el panel sigue (C-23)."""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from firma import Firmante
from inmorural_api import conciliacion
from inmorural_api.recuperacion import (
    ACCESO,
    BAJA,
    COLUMNAS,
    OFERTA,
    SIGUE,
    ListaInvalida,
    Renglon,
    diferencias,
    escribir,
    leer,
)

AGENCIA = "3f0c1d9e-0000-4000-8000-000000000001"
OTRO = "3f0c1d9e-0000-4000-8000-000000000002"
PUBLICAS = (
    "/api/v1/publico/ofertas",
    "/api/v1/publico/ensayo/ofertas",
    "/api/v1/publico/ensayo/ofertas/campo-1",
    "/api/v1/publico/ensayo/ofertas/campo-1/recorrido",
    f"/api/v1/publico/ensayo/ofertas/campo-1/imagenes/{OTRO}",
)


@pytest.fixture
def cerrado(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    carpeta = tmp_path / "conciliacion"
    carpeta.mkdir()
    (carpeta / conciliacion.MARCA).touch()
    monkeypatch.setenv("INMORURAL_CONCILIACION", str(carpeta))
    return carpeta


def test_cerrado_no_consulta_ni_muestra_nada(cliente_sin_base: TestClient, cerrado: Path) -> None:
    for ruta in PUBLICAS:
        r = cliente_sin_base.get(ruta)
        assert (r.status_code, r.headers["retry-after"]) == (503, "60"), ruta
        assert r.json()["code"] == "no_disponible"


def test_las_respuestas_tambien_se_cierran(
    cliente_sin_base: TestClient, clerk: Firmante, cerrado: Path
) -> None:
    base = f"/api/v1/agencias/{AGENCIA}/preparaciones"
    cabeceras = clerk.cabeceras("user_1") | {"Idempotency-Key": OTRO}
    for metodo, ruta in (
        ("POST", base),
        ("GET", f"{base}/{OTRO}"),
        ("POST", f"{base}/{OTRO}/salida"),
    ):
        r = cliente_sin_base.request(metodo, ruta, headers=cabeceras, json={})
        assert (r.status_code, r.headers.get("retry-after")) == (503, "60"), ruta


def test_solo_se_cierra_lo_que_se_publica(cerrado: Path) -> None:
    assert conciliacion.en_conciliacion()
    assert {"E02_13", "E05_02", "E07_05", "E09_05", "E01_14"}.isdisjoint(conciliacion.CERRADAS)
    (cerrado / conciliacion.MARCA).unlink()
    assert not conciliacion.en_conciliacion()


def test_si_no_se_puede_saber_queda_cerrado(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    archivo = tmp_path / "archivo"
    archivo.touch()
    # Buscar la marca dentro de un archivo falla sin decir que no existe.
    monkeypatch.setenv("INMORURAL_CONCILIACION", str(archivo))
    assert conciliacion.en_conciliacion()


def renglon(clase: str = OFERTA, estado: str = "publicada:disponible:1", **cambios: str) -> Renglon:
    datos = {"decision": SIGUE, "quien": "Encargada", "cuando": "14:10"} | cambios
    return Renglon("norte", clase, "CAMPO-1", "detalle", AGENCIA, estado, **datos)


def comparar(anotado: Renglon | None, actual: Renglon) -> list[str]:
    return diferencias({anotado.clave: anotado} if anotado else {}, [actual])


def test_coincide_solo_lo_confirmado_tal_como_esta() -> None:
    assert comparar(renglon(), renglon()) == []
    for anotado, motivo in (
        (None, "no estaba en la lista"),
        (renglon(decision=""), "falta decidir"),
        (renglon(quien=""), "falta quién"),
        (renglon(cuando=""), "falta quién"),
        (renglon(estado="publicada:disponible:0"), "cambió después"),
        (renglon(decision=BAJA), "todavía no se cargó"),
    ):
        (falta,) = comparar(anotado, renglon())
        assert motivo in falta


def test_una_baja_cargada_deja_la_oferta_menos_a_la_vista() -> None:
    disponible, reservada, vendida, oculta = (
        "publicada:disponible:1",
        "publicada:reservada:1",
        "publicada:vendida:1",
        "oculta:disponible:1",
    )
    for antes, ahora in (
        (disponible, reservada),
        (disponible, oculta),
        (reservada, vendida),
        (reservada, oculta),
    ):
        assert comparar(renglon(estado=antes, decision=BAJA), renglon(estado=ahora)) == []
    # Seguir igual, o quedar más a la vista, no es haberla cargado.
    for antes, ahora in (
        (reservada, reservada),
        (reservada, disponible),
        (oculta, oculta),
        (oculta, disponible),
    ):
        assert comparar(renglon(estado=antes, decision=BAJA), renglon(estado=ahora))


def test_el_nombre_de_una_persona_no_sale_en_los_avisos() -> None:
    persona = Renglon("norte", ACCESO, "Lucía Ferreyra", "vendedor", OTRO, "vendedor")
    (falta,) = comparar(None, persona)
    assert "Lucía" not in falta
    assert OTRO in falta


def test_la_planilla_va_y_vuelve_sin_formulas() -> None:
    raro = Renglon(
        "norte", OFERTA, "=1+1", "Título; con punto y coma", AGENCIA, "publicada:disponible:1"
    )
    texto = escribir([raro])
    assert "'=1+1" in texto
    # Excel suma una marca al principio, y varias listas pueden ir seguidas.
    (vuelta,) = leer("\ufeff" + texto + "\ufeff" + texto).values()
    assert (vuelta.id, vuelta.detalle, vuelta.estado) == (raro.id, raro.detalle, raro.estado)


def test_una_lista_mal_escrita_se_rechaza_sin_repetirla() -> None:
    bien = escribir([renglon()])
    for texto, motivo in (
        (bien.replace(";sigue;", ";tal vez;"), "«sigue» o «baja»"),
        (bien.replace(";", ","), "columnas"),
        (bien + escribir([renglon(decision=BAJA)]), "repite"),
    ):
        with pytest.raises(ListaInvalida, match=motivo) as error:
            leer(texto)
        assert "Encargada" not in str(error.value)
    assert len(COLUMNAS) == 9
