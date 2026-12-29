"""Pruebas de apoyo de C-11b: la base también cuida las fotos de cada revisión.

Usan el ensayo de la aceptación (`test_publicar_fotos.py`) sin cambiarlo.
"""

import importlib.util
from pathlib import Path
from typing import Any

import pytest
from sqlalchemy import Engine, text
from sqlalchemy.exc import IntegrityError

from inmorural_api.db.grupos import Grupos


def _aceptacion() -> Any:  # noqa: ANN401
    """El módulo de la aceptación, cargado aparte: así no depende de cómo lo nombre pytest."""
    especificacion = importlib.util.spec_from_file_location(
        "aceptacion_c11b", Path(__file__).with_name("test_publicar_fotos.py")
    )
    assert especificacion and especificacion.loader
    modulo = importlib.util.module_from_spec(especificacion)
    especificacion.loader.exec_module(modulo)
    return modulo


aceptacion = _aceptacion()
Ensayo = Any
asociadas = aceptacion.asociadas
# Las fixtures del ensayo, por nombre.
app = aceptacion.app
almacen = aceptacion.almacen
cliente = aceptacion.cliente
trabajador = aceptacion.trabajador
encargada = aceptacion.encargada
vendedor = aceptacion.vendedor
ensayo = aceptacion.ensayo

pytestmark = pytest.mark.integracion


def test_revocar_la_portada_deja_primera_a_la_siguiente(
    ensayo: Ensayo, administrador: Engine
) -> None:
    a, b, c = ensayo.foto(), ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([a, b, c])
    ensayo.aprobar()
    nueva = ensayo.nuevo_borrador([c, a, b])
    assert ensayo.encargada.permiso(a, "revocar").status_code == 200
    assert asociadas(administrador, ensayo.revision) == [(b, 1), (c, 2)]
    assert asociadas(administrador, nueva) == [(c, 1), (b, 2)]


def test_la_base_no_asocia_una_foto_sin_autorizar(ensayo: Ensayo, grupos: Grupos) -> None:
    lista = ensayo.foto("listo")
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=ensayo.vendedor.agencia) as conexion,
    ):
        conexion.execute(
            text(
                "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
                " VALUES (:a, gen_random_uuid(), :r, :f, 1)"
            ),
            {"a": ensayo.vendedor.agencia, "r": ensayo.revision, "f": lista},
        )
    assert getattr(error.value.orig, "sqlstate", None) == "23514"


def test_la_base_no_saca_fotos_de_una_aprobada(
    ensayo: Ensayo, grupos: Grupos, administrador: Engine
) -> None:
    a = ensayo.foto()
    ensayo.con_fotos([a])
    ensayo.aprobar()
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=ensayo.vendedor.agencia) as conexion,
    ):
        conexion.execute(
            text("DELETE FROM foto_revision WHERE revision_id = :r"), {"r": ensayo.revision}
        )
    assert getattr(error.value.orig, "sqlstate", None) == "23514"
    assert asociadas(administrador, ensayo.revision) == [(a, 1)]


def test_el_relevo_conserva_las_fotos(ensayo: Ensayo, administrador: Engine) -> None:
    a, b = ensayo.foto(), ensayo.foto()
    ensayo.con_fotos([b, a])
    v = ensayo.vendedor.oferta(ensayo.oferta)["version"]
    r = ensayo.encargada.pedir(
        "POST",
        f"/ofertas/{ensayo.oferta}/revision",
        {"revision_id": ensayo.revision, "accion": "reemplazar_borrador", "motivo": "Corregir"},
        version=v,
    )
    assert r.status_code == 200, r.text
    assert asociadas(administrador, r.json()["revision_trabajo_id"]) == [(b, 1), (a, 2)]
