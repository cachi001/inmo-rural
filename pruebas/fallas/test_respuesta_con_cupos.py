"""Con los cupos agotados, la otra inmobiliaria responde y la baja corta el texto viejo (C-19b).

Y sin el proveedor de identidad, un alta no deja nada a medias. Corre con la API y la base reales:
`bash pruebas/fallas/ensayo.sh cupos`, que la monta junto a las pruebas de la API.
"""

# ruff: noqa: F811  (las fijaciones se importan y se piden por su nombre)
from typing import Any
from uuid import uuid4

from fastapi.testclient import TestClient
from limites.test_agencia_saturada import (  # noqa: F401
    almacen,
    cambiar,
    cliente,
    publicar,
    pytestmark,
    saturada,
    sesiones,
    sin_lugar,
)
from sesion import Sesion
from sqlalchemy import Engine, text

from inmorural_api.auth.cuentas import CuentasDeClerk
from inmorural_api.db.grupos import Grupos
from inmorural_api.limites.tipos import CATALOGO, GUARDADOS


def preparar(sesion: Sesion, oferta: str) -> Any:  # noqa: ANN401
    version = sesion.leer(oferta)["version_comercial"]
    return sesion.pedir("POST", "/preparaciones", {"oferta_id": oferta, "version_oferta": version})


def copiar(sesion: Sesion, preparacion: dict[str, Any]) -> Any:  # noqa: ANN401
    return sesion.pedir(
        "POST",
        f"/preparaciones/{preparacion['id']}/salida",
        {"accion": "copiar"},
        version=preparacion["version"],
    )


def test_con_los_guardados_de_a_agotados_b_responde_y_la_baja_de_a_corta_la_copia(
    sesiones: tuple[Sesion, Sesion], grupos: Grupos, administrador: Engine
) -> None:
    a, b = sesiones
    de_a, _ = publicar(a, "de-a", administrador)
    de_b, _ = publicar(b, "de-b", administrador)
    preparada = preparar(a, de_a)
    assert preparada.status_code == 201, preparada.text
    version = a.leer(de_a)["version"]
    with saturada(grupos, (GUARDADOS,), str(a.agencia), ""):
        sin_lugar(copiar(a, preparada.json()))
        propia = preparar(b, de_b)
        assert propia.status_code == 201, propia.text
        salida = copiar(b, propia.json())
        assert salida.status_code == 200, salida.text
        assert salida.json()["texto"]
        retiro = cambiar(a, de_a, "retirar", version)
        assert retiro.status_code == 200, retiro.text
    tarde = copiar(a, preparada.json())
    assert tarde.status_code == 409, tarde.text
    assert "texto" not in tarde.json()


def test_cuantas_visitas_juntas_admite_el_catalogo_general(
    cliente: TestClient, grupos: Grupos
) -> None:
    """La portada y `/propiedades` comparten lugar como si fueran una inmobiliaria."""
    admite = CATALOGO.por_agencia
    print(f"\ncatálogo general: {admite} visitas juntas; la siguiente recibe 429")
    with saturada(grupos, (CATALOGO,), "", "solicitudes"):
        sin_lugar(cliente.get("/api/v1/publico/ofertas"))
    assert cliente.get("/api/v1/publico/ofertas").status_code == 200


def test_sin_proveedor_de_identidad_un_alta_no_deja_nada(
    sesiones: tuple[Sesion, Sesion], cliente: TestClient, administrador: Engine
) -> None:
    a, _ = sesiones
    proveedor = CuentasDeClerk("sk_test_inventada", api="http://127.0.0.1:9")  # nadie escucha
    cliente.app.state.cuentas = proveedor  # type: ignore[attr-defined]
    contar = text("SELECT count(*) FROM membresia WHERE agencia_id = :a")
    with administrador.connect() as conexion:
        antes = conexion.scalar(contar, {"a": a.agencia})
    alta = {"correo": f"{uuid4().hex}@ensayo.invalid", "nombre": "Persona", "perfil": "vendedor"}
    r = a.pedir("POST", "/miembros", alta)
    assert r.status_code == 503, r.text
    with administrador.connect() as conexion:
        assert conexion.scalar(contar, {"a": a.agencia}) == antes
