"""Volver de la planilla al sistema no reactiva ofertas (C-24b, AC3), con la base real."""

from typing import Any

import pytest
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion

# Los accesorios se usan por nombre, y `sin_canales` corre solo por estar importado.
from test_canales import (  # noqa: F401
    Crear,
    alguien,
    app,
    bajas,
    canales,
    cliente,
    confirmar,
    encargada,
    guardar,
    publicada,
    reservar,
    sin_canales,
    vender,
    visibilidad,
)

pytestmark = pytest.mark.integracion


def en_catalogo(visitante: TestClient, sesion: Sesion) -> set[str]:
    r = visitante.get(f"/api/v1/publico/ensayo-{sesion.agencia.hex[:12]}/ofertas")
    assert r.status_code == 200, r.text
    return {item["referencia"] for item in r.json()["items"]}


def cambiar_precio(sesion: Sesion, oferta: str, importe: str) -> None:
    """Un cambio anotado en la planilla: borrador nuevo, permiso y aprobación."""
    edicion: dict[str, Any] = COMPLETO | {
        "precio": {"modo": "informado", "importe": importe, "moneda": "USD", "base": "ha"}
    }
    borrador = sesion.guardar(oferta, sesion.leer(oferta)["version"], edicion)
    r = sesion.permiso(oferta, borrador["id"], borrador["version_oferta"])
    assert r.status_code == 200, r.text
    version = r.json()["version_oferta"]
    assert sesion.decidir(oferta, borrador["id"], "enviar", version).status_code == 200
    assert sesion.decidir(oferta, borrador["id"], "aprobar", version + 1).status_code == 200


def test_volver_de_la_planilla_no_reactiva_nada(
    encargada: Sesion,  # noqa: F811
    alguien: Crear,  # noqa: F811
    cliente: TestClient,  # noqa: F811
) -> None:
    titular, suplente = alguien(), alguien()
    for numero in (1, 2):
        assert guardar(encargada, titular.membresia, suplente.membresia, numero).status_code == 200
    referencias = [f"ac3-{n:02}" for n in range(1, 12)]
    # La última tiene una duda: queda cargada y sin publicar.
    ofertas = {ref: publicada(encargada, ref) for ref in referencias[:10]}
    encargada.oferta(referencias[10])
    assert en_catalogo(cliente, encargada) == set(referencias[:10])

    # Lo anotado mientras el sistema no andaba se carga primero, y son las bajas.
    reservar(encargada, ofertas["ac3-02"])
    vender(encargada, ofertas["ac3-03"])
    visibilidad(encargada, ofertas["ac3-04"], "ocultar")
    visibilidad(encargada, ofertas["ac3-05"], "retirar")
    siguen = set(referencias[:10]) - {"ac3-02", "ac3-03", "ac3-04", "ac3-05"}
    assert en_catalogo(cliente, encargada) == siguen
    assert canales(titular)["total_de_bajas"] == 8

    # Se confirman con la constancia anotada, menos la que no la tiene.
    pendientes = canales(titular)["bajas"]
    sin_comprobante = next(
        b for b in pendientes if b["referencia"] == "ac3-05" and b["canal"] == "Portal 2"
    )
    for baja in pendientes:
        if baja != sin_comprobante:
            assert confirmar(titular, baja).status_code == 200
    antes = bajas(titular, ofertas["ac3-02"])

    # Después, los cambios: aprobar un precio nuevo no vuelve a ofrecer lo reservado.
    cambiar_precio(encargada, ofertas["ac3-02"], "8100.00")
    assert en_catalogo(cliente, encargada) == siguen
    assert bajas(titular, ofertas["ac3-02"]) == antes

    quedan = canales(titular)["bajas"]
    assert [(b["referencia"], b["canal"]) for b in quedan] == [("ac3-05", "Portal 2")]
