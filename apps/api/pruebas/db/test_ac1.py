"""AC1. No añadir al piloto contactos, avisos, vídeo ni integraciones por accidente."""

from typing import Any

import pytest
from fastapi import FastAPI
from sqlalchemy import Engine, text
from test_respuesta import (  # noqa: F401
    Sesion,
    app,
    cliente,
    encargada,
    otra,
    publicar,
    vendedor,
)

pytestmark = pytest.mark.integracion

# Definitiva/03-Modulos.md, cinco tablas de operaciones excluidas, antes de M27.
ORIGINALES = (
    {"E02_07"}
    | {f"E06_{i:02d}" for i in range(1, 13)}
    | {f"E07_{i:02d}" for i in range(6, 9)}
    | {f"E08_{i:02d}" for i in range(1, 5)}
    | {f"E09_{i:02d}" for i in range(1, 12)}
)
MANUALES = {
    "E09_02": ("get", "/canales"),
    "E09_04": ("put", "/canales/{numero}"),
    "E09_05": ("post", "/ofertas/{ofertaId}/bajas"),
    "E09_06": ("get", "/ofertas/{ofertaId}/bajas"),
}


def contrastar(esquema: dict[str, Any], prefijo: str) -> None:
    visibles = [
        (op["operationId"], metodo, ruta)
        for ruta, metodos in esquema["paths"].items()
        for metodo, op in metodos.items()
        if isinstance(op, dict) and op.get("operationId") in ORIGINALES
    ]
    assert len(ORIGINALES) == 31
    assert sorted(visibles) == sorted(
        (codigo, metodo, prefijo + "/agencias/{agenciaId}" + sufijo)
        for codigo, (metodo, sufijo) in MANUALES.items()
    )


def test_ac1_solo_las_cuatro_excepciones_manuales(
    app: FastAPI,  # noqa: F811
    contrato: dict[str, Any],
) -> None:
    contrastar(contrato, "")
    contrastar(app.openapi(), "/api/v1")


def efectos(base: Engine) -> tuple[int, ...]:
    with base.connect() as con:
        return tuple(
            con.execute(
                text("""
                    SELECT (SELECT count(*) FROM trabajo),
                           (SELECT count(*) FROM preparacion),
                           (SELECT count(*) FROM canal),
                           (SELECT count(*) FROM baja_canal),
                           (SELECT count(*) FROM archivo),
                           (SELECT count(*) FROM oferta)
                """)
            ).one()
        )


def test_ac1_sin_contactos_tareas_ni_exportaciones(
    encargada: Sesion,  # noqa: F811
    otra: Sesion,  # noqa: F811
    vendedor: Sesion,  # noqa: F811
    administrador: Engine,
) -> None:
    oferta, version = publicar(vendedor, encargada, "ac-031")
    antes = efectos(administrador)
    for sesion in (encargada, otra):
        assert sesion.pedir("GET", "/canales").status_code == 200
        for ruta in (
            "/contactos",
            "/interesados",
            "/busquedas",
            "/avisos",
            "/indicadores",
            "/videos",
            "/importaciones",
            "/exportaciones",
            f"/ofertas/{oferta}/sugerencias",
        ):
            assert sesion.pedir("GET", ruta).status_code in (404, 405)
            assert sesion.pedir("POST", ruta, {"prueba": True}).status_code in (404, 405)

    for extra in ("destinatario", "contacto", "video", "aviso", "exportar"):
        cuerpo = {"oferta_id": oferta, "version_oferta": version, extra: "prueba"}
        assert vendedor.pedir("POST", "/preparaciones", cuerpo).status_code == 400
    assert efectos(administrador) == antes
    with administrador.connect() as con:
        assert not con.execute(
            text("""
                SELECT table_name FROM information_schema.tables
                 WHERE table_schema = 'public'
                   AND table_name IN ('contacto', 'interesado', 'solicitud', 'aviso', 'video')
            """)
        ).all()
        assert not con.execute(
            text("SELECT tipo FROM trabajo WHERE tipo <> 'preparar_copia'")
        ).all()
