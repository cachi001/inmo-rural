"""Aceptación de C-17: catálogo público con filtros y páginas, con dos agencias y PostGIS real.

Las propiedades son inventadas y se cargan directo en la base, ya aprobadas: el recorrido de
aprobación se prueba en C-08.
"""

from collections.abc import Iterator
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sesion import COMPLETO, Sesion, lista_para_enviar
from sqlalchemy import Engine, text

import inmorural_api
from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import Firmante
from inmorural_api.db import grupos as g
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.registro import registrar_modulos

pytestmark = pytest.mark.integracion

ZONA = (-59.2, -37.3)
# Los puntos privados quedan lejos de la zona pública, para notar si alguno se usa.
PRIVADO = (-61.123456, -35.654321)
HA = 10_000
# Una ventana que cubre todo: `sin_punto` se cuenta solo cuando se pide una.
TODO = "-180,-90,180,90"


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def cliente(app: FastAPI, firmante: Firmante) -> Iterator[TestClient]:
    app.state.clerk = firmante.configuracion()
    yield TestClient(app)


class Cartera:
    """Carga propiedades en una agencia y consulta su catálogo como un visitante."""

    def __init__(self, administrador: Engine, cliente: TestClient, agencia: Agencia) -> None:
        self.motor = administrador
        self.cliente = cliente
        self.agencia = agencia
        self.slug = f"ensayo-{agencia.id.hex[:12]}"

    def sumar(self, referencia: str, **cambios: Any) -> UUID:  # noqa: ANN401
        valores: dict[str, Any] = {
            "a": self.agencia.id,
            "autor": self.agencia.membresia,
            "inmueble": uuid4(),
            "oferta": uuid4(),
            "revision": uuid4(),
            "referencia": referencia,
            "tipo": "campo",
            "operacion": "venta",
            "visibilidad": "publicada",
            "disponibilidad": "disponible",
            "zona": "Pergamino",
            "precio_tipo": "informado",
            "importe": "2000.00",
            "moneda": "USD",
            "base": "ha",
            "ofrecida": 50 * HA,
            "terreno": None,
            "cubierta": None,
            "precision": "zona",
            "punto": ZONA,
            # De un loteo: el inmueble del conjunto, el número de lote y su dibujo.
            "conjunto": None,
            "numero": None,
            "contorno": None,
        } | cambios
        punto = valores.pop("punto")
        valores |= {"x": None, "y": None} if punto is None else {"x": punto[0], "y": punto[1]}
        valores |= {"px": PRIVADO[0], "py": PRIVADO[1]}
        exacta = valores["precision"] == "exacta"
        valores["por"] = self.agencia.membresia if exacta else None
        with self.motor.begin() as conexion:
            for orden in (
                "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente, conjunto_id,"
                " numero_lote) VALUES (:a, :inmueble, :tipo, :referencia, 'inventada',"
                " CAST(:conjunto AS uuid), CAST(:numero AS text))",
                "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion,"
                " visibilidad, disponibilidad) VALUES (:a, :oferta, :inmueble, :referencia,"
                " :operacion, 'borrador', :disponibilidad)",
                "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id, titulo,"
                " zona, precio_tipo, importe, moneda, base, ofrecida_m2, terreno_m2, cubierta_m2)"
                " VALUES (:a, :revision, :oferta, 1, 'borrador', :autor, 'Propiedad inventada',"
                " :zona, :precio_tipo, :importe, :moneda, :base, :ofrecida, :terreno, :cubierta)",
                "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_privado,"
                " entrada, punto_publico, entrada_confirmada_por, entrada_confirmada_en,"
                " contorno, fuente)"
                " VALUES (:a, :revision, :revision, :precision,"
                " ST_SetSRID(ST_MakePoint(:px, :py), 4326),"
                " ST_SetSRID(ST_MakePoint(:px, :py), 4326),"
                " ST_SetSRID(ST_MakePoint(CAST(:x AS float), CAST(:y AS float)), 4326),"
                " CAST(:por AS uuid), CASE WHEN CAST(:por AS uuid) IS NOT NULL THEN now() END,"
                " ST_Multi(ST_SetSRID(ST_GeomFromGeoJSON(CAST(:contorno AS text)), 4326)),"
                " CASE WHEN CAST(:contorno AS text) IS NOT NULL THEN 'manual' END)",
                # Una exacta se lista solo con el permiso del propietario vigente (C-13).
                "INSERT INTO permiso_precision (agencia_id, revision_id, entrada, evidencia,"
                " responsable_id, desde, hasta) SELECT u.agencia_id, u.revision_id, u.entrada,"
                " 'Permiso inventado', :autor, now() - interval '1 day', now() + interval '1 day'"
                " FROM ubicacion u WHERE u.agencia_id = :a AND u.revision_id = :revision"
                " AND u.precision = 'exacta'",
                "UPDATE revision SET estado = 'aprobada' WHERE agencia_id = :a AND id = :revision",
                "UPDATE oferta SET visibilidad = :visibilidad, revision_publica_id = :revision"
                " WHERE agencia_id = :a AND id = :oferta",
            ):
                conexion.execute(text(orden), valores)
        oferta: UUID = valores["oferta"]
        return oferta

    def pedir(self, **filtros: Any) -> Any:  # noqa: ANN401
        return self.cliente.get(f"/api/v1/publico/{self.slug}/ofertas", params=filtros)

    def pagina(self, **filtros: Any) -> dict[str, Any]:  # noqa: ANN401
        r = self.pedir(**filtros)
        assert r.status_code == 200, r.text
        return dict(r.json())

    def ver(self, **filtros: Any) -> set[str]:  # noqa: ANN401
        return {item["referencia"] for item in self.pagina(**filtros)["items"]}


@pytest.fixture
def cartera(administrador: Engine, cliente: TestClient, agencias: DosAgencias) -> Cartera:
    return Cartera(administrador, cliente, agencias[0])


@pytest.fixture
def ajena(administrador: Engine, cliente: TestClient, agencias: DosAgencias) -> Cartera:
    return Cartera(administrador, cliente, agencias[1])


# Qué se muestra --------------------------------------------------------------------------


def test_solo_lo_publicado_y_disponible(cartera: Cartera, contrato: dict[str, Any]) -> None:
    cartera.sumar("visible")
    for visibilidad in ("borrador", "oculta", "retirada"):
        cartera.sumar(visibilidad, visibilidad=visibilidad, punto=None)
    for disponibilidad, operacion in (
        ("reservada", "venta"),
        ("vendida", "venta"),
        ("alquilada", "alquiler"),
    ):
        cartera.sumar(
            disponibilidad, disponibilidad=disponibilidad, operacion=operacion, punto=None
        )
    r = cartera.pedir()
    assert r.status_code == 200, r.text
    assert r.headers["cache-control"] == "no-store"
    validador(contrato, "PaginaFicha").validate(r.json())
    assert [i["referencia"] for i in r.json()["items"]] == ["visible"]
    assert "sin_punto" not in r.json()
    # Tampoco se cuentan las que no se muestran.
    con_ventana = cartera.pedir(bbox=TODO)
    validador(contrato, "PaginaFicha").validate(con_ventana.json())
    assert con_ventana.json()["sin_punto"] == 0
    assert "siguiente" not in r.json()


def test_cada_agencia_ve_lo_suyo(cartera: Cartera, ajena: Cartera) -> None:
    cartera.sumar("propia")
    ajena.sumar("de-otra", punto=None)
    assert cartera.ver() == {"propia"}
    assert ajena.ver() == {"de-otra"}
    assert cartera.pagina(bbox=TODO)["sin_punto"] == 0


def test_dice_lo_mismo_que_la_ficha(cartera: Cartera, administrador: Engine) -> None:
    cartera.sumar("igual-1")
    with administrador.begin() as conexion:
        agencia = {"a": cartera.agencia.id}
        conexion.execute(
            text("UPDATE agencia SET whatsapp = '+5490000000000' WHERE id = :a"), agencia
        )
    ficha = cartera.cliente.get(f"/api/v1/publico/{cartera.slug}/ofertas/igual-1").json()
    assert ficha["whatsapp"] == "+5490000000000"
    assert cartera.pagina()["items"] == [ficha]


def test_sin_propiedades_no_es_lo_mismo_que_no_existir(
    cartera: Cartera, cliente: TestClient, administrador: Engine
) -> None:
    assert cartera.pagina() == {"items": []}
    assert cartera.pagina(bbox=TODO) == {"items": [], "sin_punto": 0}
    inexistente = cliente.get("/api/v1/publico/no-existe/ofertas")
    assert inexistente.status_code == 404
    cartera.sumar("visible")
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE agencia SET estado = 'suspendida' WHERE id = :a"),
            {"a": cartera.agencia.id},
        )
    suspendida = cartera.pedir()
    assert suspendida.status_code == 404
    # Nada distingue una suspendida de una que no existe.
    assert {**suspendida.json(), "trace_id": ""} == {**inexistente.json(), "trace_id": ""}


def test_un_cambio_sin_aprobar_no_se_ve_ni_se_filtra(
    cartera: Cartera, cliente: TestClient, firmante: Firmante
) -> None:
    """Con el recorrido real: aprobar y después editar sin aprobar."""
    encargada = Sesion(cliente, firmante, cartera.agencia.id, cartera.agencia.persona)
    oferta, revision, version = lista_para_enviar(encargada, encargada, "real")
    assert encargada.decidir(oferta, revision, "enviar", version).status_code == 200
    assert cartera.ver() == set()
    r = encargada.decidir(oferta, revision, "aprobar", version + 1)
    assert r.status_code == 200, r.text
    encargada.guardar(oferta, r.json()["version"], COMPLETO | {"zona": "Tandil"})
    assert cartera.ver(zona="tandil") == set()
    assert cartera.ver(zona="pergamino") == {"real"}
    # La misma ficha que en su página.
    propia = cliente.get(f"/api/v1/publico/{cartera.slug}/ofertas/real").json()
    assert cartera.pagina()["items"] == [propia]


def test_un_total_fuera_de_rango_no_aparece(cartera: Cartera) -> None:
    tope = "9999999999999999.99"
    cartera.sumar("justo", importe=tope, base="total", punto=None)
    cartera.sumar("pasado", importe=tope, base="ha", ofrecida=2 * HA, punto=None)
    assert cartera.ver() == {"justo"}
    assert cartera.pagina(bbox=TODO) == {"items": [], "sin_punto": 1}


# Filtros ---------------------------------------------------------------------------------


def test_tipo_operacion_y_zona(cartera: Cartera) -> None:
    cartera.sumar("campo-v", zona="Sierras de Córdoba")
    cartera.sumar("campo-a", operacion="alquiler", zona="Ñandubay 100%")
    cartera.sumar("lote-v", tipo="lote", zona="Barrio_Norte")
    assert cartera.ver(tipo="campo") == {"campo-v", "campo-a"}
    assert cartera.ver(tipo="local") == set()
    assert cartera.ver(tipo="campo", operacion="venta") == {"campo-v"}
    assert cartera.ver(zona="cordoba") == cartera.ver(zona="CÓRDOBA") == {"campo-v"}
    # Escrita con la tilde como carácter aparte.
    assert cartera.ver(zona="co\u0301rdoba") == {"campo-v"}
    assert cartera.ver(zona="ñandu") == {"campo-a"}
    # `%` y `_` se buscan tal cual.
    assert cartera.ver(zona="%") == {"campo-a"}
    assert cartera.ver(zona="_") == {"lote-v"}
    assert cartera.ver(zona="' OR 1=1 --") == set()


def test_mas_de_50_hectareas(cartera: Cartera) -> None:
    cartera.sumar("justo", ofrecida=50 * HA)
    cartera.sumar("apenas", ofrecida="500000.0001")
    cartera.sumar("menos", ofrecida="499999.9999")
    limite = {"medida": "ofrecida", "min_m2": "500000.0000"}
    assert cartera.ver(**limite, minimo_exclusivo="true") == {"apenas"}
    assert cartera.ver(**limite, minimo_exclusivo="false") == {"justo", "apenas"}
    assert cartera.ver(**limite) == {"justo", "apenas"}
    assert cartera.ver(medida="ofrecida", max_m2="500000.0000") == {"justo", "menos"}


def test_no_reemplaza_una_medida_por_otra(cartera: Cartera) -> None:
    casa = {"tipo": "casa", "base": "total", "ofrecida": None}
    cartera.sumar("casa", **casa, cubierta=120, terreno=450)
    cartera.sumar("sin-terreno", **casa, cubierta=200)
    assert cartera.ver(medida="cubierta", min_m2="150.0000") == {"sin-terreno"}
    assert cartera.ver(medida="terreno", min_m2="150.0000") == {"casa"}
    assert cartera.ver(medida="ofrecida", max_m2="99999.0000") == set()


def test_tope_total_exacto_y_sin_convertir(cartera: Cartera) -> None:
    cartera.sumar("calculado")
    cartera.sumar("en-pesos", moneda="ARS", importe="1.00", base="total")
    cartera.sumar("consultar", precio_tipo="consultar", importe=None, moneda=None, base=None)
    # El total exacto es 150,015: 100 por 1,50015 ha.
    cartera.sumar("fino", importe="100.00", ofrecida="15001.5000")
    assert cartera.ver() == {"calculado", "en-pesos", "consultar", "fino"}
    assert cartera.ver(moneda="USD", max_total="100000.00") == {"calculado", "fino"}
    assert cartera.ver(moneda="USD", max_total="99999.99") == {"fino"}
    assert cartera.ver(moneda="USD", max_total="150.02") == {"fino"}
    assert cartera.ver(moneda="USD", max_total="150.01") == set()
    assert cartera.ver(moneda="ARS", max_total="100000.00") == {"en-pesos"}
    assert cartera.ver(moneda="ARS") == {"en-pesos"}


def test_tope_por_hectarea_y_los_dos_juntos(cartera: Cartera) -> None:
    cartera.sumar("barato", importe="2000.00", ofrecida=100 * HA)
    cartera.sumar("chico", importe="5000.00", ofrecida=10 * HA)
    cartera.sumar("total", importe="1000.00", base="total")
    cartera.sumar("casa", tipo="casa", importe="900.00", base="total", ofrecida=None, cubierta=90)
    # Una casa no lleva precio por hectárea: si quedara cargada así, no se publica.
    cartera.sumar("casa-ha", tipo="casa", importe="900.00", base="ha", cubierta=90)
    assert cartera.ver(moneda="USD", max_ha="2000.00") == {"barato"}
    assert cartera.ver(moneda="USD", max_ha="5000.00") == {"barato", "chico"}
    assert cartera.ver(moneda="USD", max_ha="5000.00", max_total="50000.00") == {"chico"}
    assert "casa-ha" not in cartera.ver()


@pytest.mark.parametrize(
    ("filtros", "campo"),
    [
        ({"max_total": "100.00"}, "moneda"),
        ({"max_ha": "100.00"}, "moneda"),
        ({"min_m2": "1.0000"}, "medida"),
        ({"max_m2": "1.0000"}, "medida"),
        ({"minimo_exclusivo": "true", "medida": "ofrecida"}, "min_m2"),
        ({"medida": "ofrecida", "min_m2": "2.0000", "max_m2": "1.0000"}, "min_m2"),
        (
            {
                "medida": "ofrecida",
                "min_m2": "2.0000",
                "max_m2": "2.0000",
                "minimo_exclusivo": "true",
            },
            "min_m2",
        ),
        ({"moneda": "EUR"}, "moneda"),
        ({"moneda": "USD", "max_total": "100"}, "max_total"),
        ({"moneda": "USD", "max_total": "-1.00"}, "max_total"),
        ({"tipo": "chacra"}, "tipo"),
        ({"zona": ""}, "zona"),
        ({"zona": "x" * 81}, "zona"),
        ({"zona": "a\x00b"}, "zona"),
        ({"limite": "0"}, "limite"),
        ({"limite": "101"}, "limite"),
        ({"cursor": "cualquiera"}, "cursor"),
        ({"cursor": "x" * 151}, "cursor"),
        ({"bbox": "1,2,3"}, "bbox"),
        ({"bbox": "-58,-38,-60,-37"}, "bbox"),
        ({"bbox": "-60,-37,-58,-38"}, "bbox"),
        ({"bbox": "-181,-38,-58,-37"}, "bbox"),
        ({"bbox": "nan,-38,-58,-37"}, "bbox"),
        ({"orden": "precio"}, "orden"),
    ],
)
def test_un_filtro_invalido_nombra_el_campo(
    cartera: Cartera, contrato: dict[str, Any], filtros: dict[str, str], campo: str
) -> None:
    r = cartera.pedir(**filtros)
    assert r.status_code == 400, r.text
    validador(contrato, "Fallo").validate(r.json())
    assert r.json()["campos"] == [campo]


# Páginas ---------------------------------------------------------------------------------


def test_101_ofertas_sin_huecos_ni_repetidas(cartera: Cartera) -> None:
    for numero in range(101):
        cartera.sumar(f"p-{numero}", punto=ZONA if numero % 2 else None)
    # Todas con la misma fecha: el orden no puede depender solo de ella.
    with cartera.motor.begin() as conexion:
        conexion.execute(
            text("UPDATE oferta SET creado_en = '2026-12-01' WHERE agencia_id = :a"),
            {"a": cartera.agencia.id},
        )
    for limite, paginas in ((None, 5), (100, 2)):
        filtros: dict[str, Any] = {"tipo": "campo"} | ({"limite": limite} if limite else {})
        vistas: list[str] = []
        cursor: dict[str, str] = {}
        for numero in range(paginas):
            pagina = cartera.pagina(**filtros, **cursor)
            vistas += [i["referencia"] for i in pagina["items"]]
            assert "sin_punto" not in pagina
            assert ("siguiente" in pagina) == (numero < paginas - 1)
            cursor = {"cursor": pagina.get("siguiente", "")}
        assert len(vistas) == 101
        assert len(set(vistas)) == 101
    # El total sin zona es de la búsqueda, no de la página.
    pagina = cartera.pagina(tipo="campo", limite=10, bbox=TODO)
    assert (len(pagina["items"]), pagina["sin_punto"]) == (10, 51)
    pagina = cartera.pagina(tipo="campo", limite=10, bbox=TODO, cursor=pagina["siguiente"])
    assert (len(pagina["items"]), pagina["sin_punto"]) == (10, 51)


def test_las_ultimas_cargadas_van_primero(cartera: Cartera) -> None:
    for referencia in ("primera", "segunda", "tercera"):
        cartera.sumar(referencia)
    items = cartera.pagina()["items"]
    assert [i["referencia"] for i in items] == ["tercera", "segunda", "primera"]


def test_un_cursor_no_sirve_en_otra_busqueda(cartera: Cartera, ajena: Cartera) -> None:
    for de in (cartera, ajena):
        for numero in range(3):
            de.sumar(f"p-{numero}")
    cursor = cartera.pagina(limite=2, tipo="campo")["siguiente"]
    assert len(cartera.pagina(limite=1, tipo="campo", cursor=cursor)["items"]) == 1
    for de, filtros in (
        (cartera, {}),
        (cartera, {"tipo": "campo", "operacion": "venta"}),
        (ajena, {"tipo": "campo"}),
    ):
        r = de.pedir(cursor=cursor, **filtros)
        assert r.status_code == 400
        assert r.json()["campos"] == ["cursor"]


# Bajas -----------------------------------------------------------------------------------


@pytest.fixture
def encargada(cliente: TestClient, firmante: Firmante, agencias: DosAgencias) -> Sesion:
    return Sesion(cliente, firmante, agencias[0].id, agencias[0].persona)


def dar_de_baja(encargada: Sesion, oferta: UUID, accion: str) -> None:
    cuerpo = {"accion": accion, "motivo": "Motivo inventado"}
    version = encargada.leer(str(oferta))["version"]
    r = encargada.pedir("POST", f"/ofertas/{oferta}/visibilidad", cuerpo, version=version)
    assert r.status_code == 200, r.text


@pytest.mark.parametrize("accion", ["ocultar", "proteger_ubicacion", "retirar"])
def test_una_baja_sale_de_la_lista_y_de_la_ventana(
    cartera: Cartera, ajena: Cartera, encargada: Sesion, accion: str
) -> None:
    con_zona = cartera.sumar("con-zona")
    sin_zona = cartera.sumar("sin-zona", punto=None)
    cartera.sumar("queda")
    ajena.sumar("con-zona")
    assert cartera.ver() == {"con-zona", "sin-zona", "queda"}
    assert cartera.ver(bbox=TODO) == {"con-zona", "queda"}
    assert cartera.pagina(bbox=TODO)["sin_punto"] == 1
    dar_de_baja(encargada, con_zona, accion)
    assert cartera.ver() == {"sin-zona", "queda"}
    assert cartera.ver(bbox=TODO) == {"queda"}
    dar_de_baja(encargada, sin_zona, accion)
    assert cartera.ver() == {"queda"}
    assert cartera.pagina(bbox=TODO)["sin_punto"] == 0
    # La de la otra agencia, con la misma referencia, sigue.
    assert ajena.ver() == ajena.ver(bbox=TODO) == {"con-zona"}


@pytest.mark.parametrize(
    "cambio",
    [
        "hasta = now()",
        "revocada_en = now(), revocada_por = responsable_id, motivo_revocacion = 'Inventado'",
    ],
)
def test_sin_permiso_vigente_no_se_lista_ni_se_cuenta(
    cartera: Cartera, ajena: Cartera, administrador: Engine, cambio: str
) -> None:
    for de in (cartera, ajena):
        de.sumar("exacta", precision="exacta")
        assert de.ver() == {"exacta"}
        assert de.pagina(bbox=TODO)["sin_punto"] == 1
    with administrador.begin() as conexion:
        conexion.execute(
            text(f"UPDATE permiso_precision SET {cambio} WHERE agencia_id = :a"),  # noqa: S608
            {"a": cartera.agencia.id},
        )
    assert cartera.pagina() == {"items": []}
    assert cartera.pagina(bbox=TODO) == {"items": [], "sin_punto": 0}
    assert ajena.ver() == {"exacta"}


def test_una_baja_entre_dos_paginas_no_saltea_ni_repite(
    cartera: Cartera, encargada: Sesion
) -> None:
    ofertas = {f"p-{n}": cartera.sumar(f"p-{n}") for n in range(5)}
    primera = cartera.pagina(limite=2)
    assert [i["referencia"] for i in primera["items"]] == ["p-4", "p-3"]
    dar_de_baja(encargada, ofertas["p-3"], "ocultar")
    segunda = cartera.pagina(limite=2, cursor=primera["siguiente"])
    assert [i["referencia"] for i in segunda["items"]] == ["p-2", "p-1"]
    tercera = cartera.pagina(limite=2, cursor=segunda["siguiente"])
    assert [i["referencia"] for i in tercera["items"]] == ["p-0"]


# Mapa y ubicación ------------------------------------------------------------------------


def test_la_ventana_solo_mira_la_zona_publica(cartera: Cartera) -> None:
    cartera.sumar("con-zona")
    cartera.sumar("sin-zona", punto=None)
    cartera.sumar("exacta", precision="exacta")
    alrededor_de_la_zona = "-59.3,-37.4,-59.1,-37.2"
    alrededor_del_privado = "-61.2,-35.7,-61.1,-35.6"
    pagina = cartera.pagina(bbox=alrededor_de_la_zona)
    assert [i["referencia"] for i in pagina["items"]] == ["con-zona"]
    assert pagina["sin_punto"] == 2
    assert cartera.pagina(bbox=alrededor_del_privado) == {"items": [], "sin_punto": 2}


def test_no_sale_ningun_punto_privado(cartera: Cartera) -> None:
    cartera.sumar("con-zona")
    cartera.sumar("exacta", precision="exacta", punto=PRIVADO)
    r = cartera.pedir()
    for cifra in (str(abs(n)) for n in PRIVADO):
        assert cifra not in r.text
    ubicaciones = {i["referencia"]: i.get("ubicacion") for i in r.json()["items"]}
    assert ubicaciones == {
        "con-zona": {
            "precision": "zona",
            "punto": {"type": "Point", "coordinates": list(ZONA)},
        },
        "exacta": None,
    }


def test_la_funcion_es_acotada(administrador: Engine) -> None:
    with administrador.connect() as conexion:
        fila = conexion.execute(
            text(
                "SELECT proowner::regrole::text AS duenio, prosecdef, proconfig, proargnames,"
                " has_function_privilege('inmorural_api', oid, 'EXECUTE') AS api,"
                " has_function_privilege('inmorural_trabajador', oid, 'EXECUTE') AS trabajador"
                " FROM pg_proc WHERE proname = 'catalogo_publico'"
            )
        ).one()
    assert fila.duenio == "inmorural_funciones"
    assert fila.prosecdef
    assert fila.proconfig == [
        "search_path=pg_catalog, pg_temp",
        "plan_cache_mode=force_custom_plan",
    ]
    assert fila.api
    assert not fila.trabajador
    assert not {n for n in fila.proargnames if "privado" in n or "entrada" in n}


def test_el_exceso_de_visitas_no_frena_al_panel(
    base: str, claves: dict[str, str], agencias: DosAgencias
) -> None:
    propios = Grupos.abrir(usuario="inmorural_api", clave=claves["inmorural_api"], base=base)
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    registrar_modulos(aplicacion, inmorural_api)
    aplicacion.state.grupos = propios
    ruta = "/api/v1/publico/no-existe/ofertas"
    lugares = g.CONEXIONES_PUBLICAS + g.PEDIDOS_EN_ESPERA
    tomados = [propios.publica._lugares.acquire(blocking=False) for _ in range(lugares)]
    try:
        assert all(tomados)
        assert TestClient(aplicacion).get(ruta).status_code == 429
        with propios.lectura.transaccion(agencia=agencias[0].id) as conexion:
            assert conexion.scalar(text("SELECT count(*) FROM oferta")) == 1
    finally:
        for _ in range(sum(tomados)):
            propios.publica._lugares.release()
        propios.cerrar()
