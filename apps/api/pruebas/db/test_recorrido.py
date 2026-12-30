"""Aceptación de C-19b: el recorrido 3D y sus lotes (E04_08), con dos agencias y PostGIS real.

Los dibujos son inventados. Lo que más importa acá es lo que NO llega al navegador.
"""

# Los accesorios de test_catalogo se piden por nombre.
# ruff: noqa: F811
import json
from typing import Any
from uuid import UUID, uuid4

import pytest
from sqlalchemy import Engine, text
from test_catalogo import PRIVADO, ZONA, Cartera, ajena, app, cartera, cliente  # noqa: F401

from comparacion import validador

pytestmark = pytest.mark.integracion


REVOCAR = "revocada_en = now(), revocada_por = responsable_id, motivo_revocacion = 'Baja inventada'"


def esquina(columna: int) -> float:
    return round(-59.2012347 + columna * 0.0031, 7)


def cuadro(columna: int) -> str:
    """Un lote cuadrado inventado. Cada columna tiene coordenadas que no repite ninguna otra."""
    x, y = esquina(columna), -37.3012347
    anillo = [[x, y], [x + 0.0021, y], [x + 0.0021, y - 0.001], [x, y - 0.001], [x, y]]
    return json.dumps({"type": "Polygon", "coordinates": [anillo]})


def primera_x(columna: int) -> str:
    return str(esquina(columna))


def loteo(de: Cartera, administrador: Engine, codigo: str = "loteo") -> UUID:
    conjunto = uuid4()
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
                " VALUES (:a, :i, 'loteo', :c, 'inventada')"
            ),
            {"a": de.agencia.id, "i": conjunto, "c": codigo},
        )
    return conjunto


def lote(de: Cartera, conjunto: UUID, numero: int, **cambios: Any) -> UUID:  # noqa: ANN401
    valores: dict[str, Any] = {
        "tipo": "lote",
        "conjunto": conjunto,
        "numero": str(numero),
        "precision": "exacta",
        "contorno": cuadro(numero),
        "base": "total",
        "importe": f"{10_000 + numero}.00",
        "ofrecida": 1_200 + numero,
    } | cambios
    return de.sumar(f"lote-{numero}", **valores)


def pedir(de: Cartera, referencia: str) -> Any:  # noqa: ANN401
    return de.cliente.get(f"/api/v1/publico/{de.slug}/ofertas/{referencia}/recorrido")


def recorrido(de: Cartera, referencia: str, contrato: dict[str, Any]) -> dict[str, Any]:
    r = pedir(de, referencia)
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "Recorrido").validate(r.json())
    # Nunca, en ningún caso, el punto privado ni la entrada.
    assert str(PRIVADO[0]) not in r.text
    assert str(PRIVADO[1]) not in r.text
    assert "llegada" not in r.text
    assert "entrada" not in r.text
    return dict(r.json())


def lotes_de(respuesta: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {f["numero"]: f for f in respuesta["lotes"]}


def test_una_suelta_exacta_lleva_su_contorno(cartera: Cartera, contrato: dict[str, Any]) -> None:
    cartera.sumar("sola", precision="exacta", contorno=cuadro(3))
    visto = recorrido(cartera, "sola", contrato)
    assert visto["referencia"] == "sola"
    assert visto["precision"] == "exacta"
    assert visto["punto"]["coordinates"] == list(ZONA)
    assert visto["contorno"]["type"] == "MultiPolygon"
    assert primera_x(3) in json.dumps(visto["contorno"])
    assert visto["precio"]["importe"] == "2000.00"
    assert visto["total"] == "100000.00"
    assert visto["lotes"] == []


def test_una_exacta_sin_dibujo_solo_tiene_el_punto(
    cartera: Cartera, contrato: dict[str, Any]
) -> None:
    cartera.sumar("sin-dibujo", precision="exacta")
    assert "contorno" not in recorrido(cartera, "sin-dibujo", contrato)


@pytest.mark.parametrize("precision", ["cercania", "paraje", "zona", "partido"])
def test_una_aproximada_no_manda_ninguna_coordenada_del_contorno(
    cartera: Cartera, contrato: dict[str, Any], precision: str
) -> None:
    cartera.sumar("zonal", precision=precision, contorno=cuadro(5))
    visto = recorrido(cartera, "zonal", contrato)
    assert visto["precision"] == precision
    assert "contorno" not in visto
    assert primera_x(5) not in pedir(cartera, "zonal").text


@pytest.mark.parametrize(
    ("cambios", "codigo"),
    [
        ({"visibilidad": "borrador"}, 404),
        ({"visibilidad": "oculta"}, 404),
        ({"visibilidad": "retirada"}, 410),
        ({"disponibilidad": "reservada"}, 404),
        ({"disponibilidad": "vendida"}, 404),
        ({"disponibilidad": "alquilada", "operacion": "alquiler"}, 404),
        ({"punto": None}, 404),
    ],
)
def test_cuando_no_hay_recorrido(cartera: Cartera, cambios: dict[str, Any], codigo: int) -> None:
    cartera.sumar("no", contorno=cuadro(1), **cambios)
    r = pedir(cartera, "no")
    assert r.status_code == codigo, r.text
    assert primera_x(1) not in r.text
    assert "Propiedad inventada" not in r.text


def test_inexistente_ajena_o_de_una_suspendida(
    cartera: Cartera,
    ajena: Cartera,
    administrador: Engine,
) -> None:
    ajena.sumar("de-otra", precision="exacta", contorno=cuadro(2))
    assert pedir(cartera, "de-otra").status_code == 404
    assert pedir(cartera, "nada").status_code == 404
    assert pedir(ajena, "de-otra").status_code == 200
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'suspendida' WHERE id = :a"), {"a": ajena.agencia.id}
        )
    assert pedir(ajena, "de-otra").status_code == 404


@pytest.mark.parametrize("baja", ["hasta = now()", REVOCAR], ids=["vencido", "revocado"])
def test_sin_permiso_vigente_no_hay_recorrido(
    cartera: Cartera, administrador: Engine, baja: str
) -> None:
    cartera.sumar("exacta", precision="exacta", contorno=cuadro(1))
    assert pedir(cartera, "exacta").status_code == 200
    with administrador.begin() as conexion:
        conexion.execute(
            text(f"UPDATE permiso_precision SET {baja} WHERE agencia_id = :a"),  # noqa: S608
            {"a": cartera.agencia.id},
        )
    r = pedir(cartera, "exacta")
    assert r.status_code == 404
    assert primera_x(1) not in r.text


def test_el_contorno_es_el_de_la_revision_publicada(
    cartera: Cartera, administrador: Engine, contrato: dict[str, Any]
) -> None:
    oferta = cartera.sumar("publicada", precision="exacta", contorno=cuadro(1))
    with administrador.begin() as conexion:
        valores = {
            "a": cartera.agencia.id,
            "o": oferta,
            "r": uuid4(),
            "autor": cartera.agencia.membresia,
            "dibujo": cuadro(7),
        }
        for orden in (
            "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id,"
            " precio_tipo) VALUES (:a, :r, :o, 2, 'borrador', :autor, 'pendiente')",
            "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_publico,"
            " contorno, fuente) VALUES (:a, :r, :r, 'zona',"
            " ST_SetSRID(ST_MakePoint(-59.3, -37.4), 4326),"
            " ST_Multi(ST_SetSRID(ST_GeomFromGeoJSON(:dibujo), 4326)), 'manual')",
        ):
            conexion.execute(text(orden), valores)
    visto = recorrido(cartera, "publicada", contrato)
    assert primera_x(1) in json.dumps(visto)
    assert primera_x(7) not in json.dumps(visto)


def test_los_lotes_del_mismo_loteo(
    cartera: Cartera, administrador: Engine, contrato: dict[str, Any]
) -> None:
    conjunto = loteo(cartera, administrador)
    lote(cartera, conjunto, 1)
    lote(cartera, conjunto, 2, disponibilidad="reservada")
    lote(cartera, conjunto, 3, disponibilidad="vendida")
    lote(cartera, conjunto, 10)
    # Ni los sueltos ni los de otro loteo.
    cartera.sumar("suelto", tipo="lote", precision="exacta", contorno=cuadro(4))
    otro = loteo(cartera, administrador, "otro-loteo")
    lote(cartera, otro, 5)
    visto = recorrido(cartera, "lote-1", contrato)
    assert [f["numero"] for f in visto["lotes"]] == ["1", "2", "3", "10"]
    por_numero = lotes_de(visto)
    assert {n: f["estado"] for n, f in por_numero.items()} == {
        "1": "disponible",
        "2": "reservada",
        "3": "vendida",
        "10": "disponible",
    }
    assert por_numero["1"]["referencia"] == "lote-1"
    assert por_numero["10"]["precio"]["importe"] == "10010.00"
    assert por_numero["10"]["total"] == "10010.00"
    for numero in ("1", "2", "3", "10"):
        assert primera_x(int(numero)) in json.dumps(por_numero[numero]["contorno"])
    # De lo que no está disponible, solo número, estado y dónde queda.
    for numero in ("2", "3"):
        assert set(por_numero[numero]) <= {"referencia", "numero", "estado", "punto", "contorno"}
    crudo = pedir(cartera, "lote-1").text
    assert "10002.00" not in crudo
    assert "10003.00" not in crudo


def test_los_que_no_corresponden_no_aparecen(
    cartera: Cartera, administrador: Engine, contrato: dict[str, Any]
) -> None:
    conjunto = loteo(cartera, administrador)
    lote(cartera, conjunto, 1)
    lote(cartera, conjunto, 2, visibilidad="borrador")
    lote(cartera, conjunto, 3, visibilidad="oculta")
    lote(cartera, conjunto, 4, visibilidad="retirada")
    vencido = lote(cartera, conjunto, 5)
    revocado = lote(cartera, conjunto, 6, disponibilidad="reservada")
    # Sin permiso de exacta, aunque sea pública como zona.
    lote(cartera, conjunto, 7, precision="zona")
    with administrador.begin() as conexion:
        for baja, oferta in (("hasta = now()", vencido), (REVOCAR, revocado)):
            conexion.execute(
                text(
                    f"UPDATE permiso_precision SET {baja} WHERE (agencia_id, revision_id) IN"  # noqa: S608
                    " (SELECT agencia_id, revision_publica_id FROM oferta WHERE id = :o)"
                ),
                {"o": oferta},
            )
    visto = recorrido(cartera, "lote-1", contrato)
    assert [f["numero"] for f in visto["lotes"]] == ["1"]
    crudo = pedir(cartera, "lote-1").text
    for numero in range(2, 8):
        assert primera_x(numero) not in crudo
        assert f"lote-{numero}" not in crudo


def test_cada_agencia_ve_solo_sus_lotes(
    cartera: Cartera,
    ajena: Cartera,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    """Las mismas referencias y los mismos números en las dos."""
    propio, de_otra = loteo(cartera, administrador), loteo(ajena, administrador)
    lote(cartera, propio, 1)
    lote(cartera, propio, 2)
    lote(ajena, de_otra, 1, contorno=cuadro(8), importe="99999.00")
    lote(ajena, de_otra, 3, contorno=cuadro(9))
    visto = recorrido(cartera, "lote-1", contrato)
    assert [f["numero"] for f in visto["lotes"]] == ["1", "2"]
    crudo = pedir(cartera, "lote-1").text
    assert "99999" not in crudo
    assert primera_x(8) not in crudo
    assert primera_x(9) not in crudo
    assert [f["numero"] for f in recorrido(ajena, "lote-1", contrato)["lotes"]] == ["1", "3"]


def test_desde_una_aproximada_los_lotes_no_revelan_donde_esta(
    cartera: Cartera, administrador: Engine, contrato: dict[str, Any]
) -> None:
    """El dibujo de los vecinos diría dónde queda la que solo se muestra como zona."""
    conjunto = loteo(cartera, administrador)
    lote(cartera, conjunto, 1, precision="zona")
    lote(cartera, conjunto, 2)
    visto = recorrido(cartera, "lote-1", contrato)
    assert [f["numero"] for f in visto["lotes"]] == ["1", "2"]
    for fila in visto["lotes"]:
        assert "contorno" not in fila
        assert fila["referencia"] == "lote-1" or "punto" not in fila
    crudo = pedir(cartera, "lote-1").text
    assert primera_x(1) not in crudo
    assert primera_x(2) not in crudo


def test_un_inmueble_ofertado_dos_veces_es_un_solo_lote(
    cartera: Cartera, administrador: Engine, contrato: dict[str, Any]
) -> None:
    """Vendido y vuelto a publicar: vale la oferta disponible."""
    conjunto = loteo(cartera, administrador)
    lote(cartera, conjunto, 1)
    lote(cartera, conjunto, 2, disponibilidad="vendida")
    nueva = lote(cartera, conjunto, 3)
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "UPDATE oferta o SET inmueble_id = v.inmueble_id FROM oferta v"
                " WHERE o.id = :n AND v.agencia_id = o.agencia_id AND v.referencia = 'lote-2'"
            ),
            {"n": nueva},
        )
    visto = recorrido(cartera, "lote-1", contrato)
    assert [(f["numero"], f["referencia"], f["estado"]) for f in visto["lotes"]] == [
        ("1", "lote-1", "disponible"),
        ("2", "lote-3", "disponible"),
    ]


def test_la_funcion_es_acotada(administrador: Engine) -> None:
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text(
                "SELECT proowner::regrole::text AS duenio, prosecdef, proconfig, proargnames,"
                " provolatile,"
                " has_function_privilege('inmorural_api', oid, 'EXECUTE') AS api,"
                " has_function_privilege('inmorural_trabajador', oid, 'EXECUTE') AS trabajador,"
                " EXISTS (SELECT FROM aclexplode(proacl) p WHERE p.grantee = 0) AS de_todos"
                " FROM pg_proc WHERE proname = 'recorrido_publico'"
            )
        ).one()
    assert fila.duenio == "inmorural_funciones"
    assert fila.prosecdef
    assert fila.provolatile == "s"
    assert fila.proconfig == ["search_path=pg_catalog, pg_temp"]
    assert fila.api
    assert not fila.trabajador
    assert not fila.de_todos
    assert not {n for n in fila.proargnames if "privado" in n or "llegada" in n}
