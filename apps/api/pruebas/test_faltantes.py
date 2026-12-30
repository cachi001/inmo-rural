"""Qué le falta a una revisión para publicarse (C-08), sin base de datos."""

from decimal import Decimal

import pytest

from inmorural_api.reglas import rn08
from inmorural_api.revision.faltantes import Datos, faltantes, total

USD_HA = {"precio_tipo": "informado", "importe": Decimal("7800.00"), "base": "ha"}
COMPLETO = {"titulo": "Campo La Aurora", "zona": "Pergamino"}


def campo(**cambios: object) -> Datos:
    datos: dict[str, object] = {
        "tipo": "campo",
        **USD_HA,
        **COMPLETO,
        "ofrecida_m2": Decimal("361000.0000"),
    }
    return Datos(**(datos | cambios))  # type: ignore[arg-type]


def test_un_campo_completo_no_tiene_faltantes() -> None:
    assert faltantes(campo()) == []


def test_sin_superficie_ofrecida_lo_dice_rn08() -> None:
    assert faltantes(campo(ofrecida_m2=None)) == ["ofrecida_m2"]


def test_una_casa_pide_cubierta_y_no_admite_precio_por_hectarea() -> None:
    casa = campo(tipo="casa", ofrecida_m2=None, cubierta_m2=None)
    assert faltantes(casa) == ["cubierta_m2", "base_no_admitida"]
    lista = campo(tipo="casa", base="total", ofrecida_m2=None, cubierta_m2=Decimal(120))
    assert faltantes(lista) == []


def test_un_lote_pide_la_fraccion_y_la_superficie() -> None:
    assert faltantes(campo(tipo="lote")) == ["fraccion_confirmada"]
    assert faltantes(campo(tipo="lote", ofrecida_m2=None)) == ["fraccion_confirmada", "ofrecida_m2"]
    sin_medida = campo(tipo="lote", ofrecida_m2=None, fraccion_confirmada=True)
    assert faltantes(sin_medida) == ["ofrecida_m2"]
    assert faltantes(campo(tipo="lote", fraccion_confirmada=True)) == []


@pytest.mark.parametrize("tipo", ["departamento", "local", "loteo"])
def test_fuera_del_piloto_no_llama_a_la_regla(tipo: str) -> None:
    def explota(*_: object, **__: object) -> rn08.Resultado:
        raise AssertionError("no se tenía que llamar")

    assert faltantes(campo(tipo=tipo), explota) == ["tipo_fuera_piloto"]


def test_precio_pendiente_nombre_zona_y_pendientes_frenan() -> None:
    datos = campo(
        precio_tipo="pendiente", importe=None, base=None, titulo=None, zona=None, pendientes=["x"]
    )
    assert faltantes(datos) == ["precio_pendiente", "titulo", "zona", "pendientes_sin_resolver"]


def test_a_consultar_no_frena_y_no_tiene_total() -> None:
    datos = campo(precio_tipo="consultar", importe=None, base=None)
    assert faltantes(datos) == []
    assert total(datos) is None


def test_el_total_redondea_mitad_hacia_arriba() -> None:
    assert total(campo()) == Decimal("281580.00")
    # 0,125 por hectárea en una hectárea: 0,125 → 0,13.
    assert total(campo(importe=Decimal("0.125"), ofrecida_m2=Decimal(10_000))) == Decimal("0.13")
    assert total(campo(importe=Decimal("0.001"), ofrecida_m2=Decimal(10_000))) is None


def test_un_total_fuera_de_rango_frena() -> None:
    enorme = campo(importe=Decimal("9999999999999999.99"), ofrecida_m2=Decimal(20_000))
    assert faltantes(enorme) == ["total_fuera_rango"]


def test_si_rn08_falla_la_accion_no_sigue() -> None:
    def rota(*_: object, **__: object) -> rn08.Resultado:
        raise rn08.ReglaNoDisponible

    with pytest.raises(rn08.ReglaNoDisponible):
        faltantes(campo(), rota)


def test_una_exacta_pide_el_permiso_vigente() -> None:
    assert faltantes(campo(sin_permiso_exacto=True)) == ["permiso_precision"]
