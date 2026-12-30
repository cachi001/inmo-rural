"""C-22c: el ensayo de carga compara con la ficha D02 sin dar por cumplido lo que falta."""

import pytest
from ensayo_de_colas import LIMITES, comparar, leer_limites


def test_un_limite_superado_no_cumple_y_lo_nombra() -> None:
    limites = leer_limites(["foto_de_b_lista_max_s=0.1"])
    informe = comparar({"foto_de_b_lista_max_s": 3.0, "intentos_max": 5}, limites)
    assert informe["foto_de_b_lista_max_s"]["resultado"] == "no cumple"
    assert informe["intentos_max"]["resultado"] == "cumple"


def test_un_limite_sin_aprobar_queda_pendiente() -> None:
    informe = comparar({"cola_vacia_s": 1.0}, leer_limites(["cola_vacia_s="]))
    assert informe["cola_vacia_s"]["resultado"] == "pendiente"


def test_menos_del_uno_por_ciento_no_admite_el_uno() -> None:
    assert comparar({"errores_de_b_pct": 1.0}, LIMITES)["errores_de_b_pct"]["resultado"] == (
        "no cumple"
    )


def test_lo_que_no_termino_no_cumple() -> None:
    informe = comparar({"cola_vacia_s": float("inf")}, LIMITES)["cola_vacia_s"]
    assert (informe["medida"], informe["resultado"]) == ("sin terminar", "no cumple")


def test_un_limite_desconocido_se_rechaza() -> None:
    with pytest.raises(SystemExit):
        leer_limites(["inventado=1"])
