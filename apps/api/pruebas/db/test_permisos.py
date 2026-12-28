"""Sesión propia y control por agencia, con dos agencias y la base real."""

from collections.abc import Iterator
from dataclasses import dataclass
from typing import Annotated, Any
from uuid import UUID, uuid4

import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text
from sqlalchemy.exc import ProgrammingError

from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import EMISOR, Firmante
from inmorural_api.auth import rutas
from inmorural_api.auth.administrador import crear as crear_administrador
from inmorural_api.auth.dependencias import Acceso, exigir, exigir_administrador
from inmorural_api.auth.matriz import PERMISOS
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores

pytestmark = pytest.mark.integracion

PERFILES = ("encargado", "vendedor", "colaborador")


def ruta_protegida(app: FastAPI, operacion: str) -> None:
    @app.get(f"/agencias/{{agenciaId}}/{operacion}")
    def protegida(acceso: Annotated[Acceso, Depends(exigir(operacion))]) -> dict[str, str | bool]:
        return {
            "agencia": str(acceso.agencia),
            "perfil": acceso.perfil,
            "condicional": acceso.condicional,
        }


@pytest.fixture(scope="module")
def app(grupos: Grupos) -> FastAPI:
    """Una ruta por operación de la matriz, con el mismo control que usarán las reales."""
    aplicacion = FastAPI()
    instalar_errores(aplicacion)
    aplicacion.include_router(rutas.router, prefix="/api/v1")
    for operacion in PERMISOS:
        ruta_protegida(aplicacion, operacion)

    @aplicacion.get("/plataforma")
    def plataforma(persona: Annotated[UUID, Depends(exigir_administrador("E01_02"))]) -> str:
        return str(persona)

    aplicacion.state.grupos = grupos
    return aplicacion


@pytest.fixture
def cliente(app: FastAPI, firmante: Firmante) -> Iterator[TestClient]:
    app.state.clerk = firmante.configuracion()
    yield TestClient(app)


def persona_nueva(administrador: Engine) -> UUID:
    persona = uuid4()
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO persona (id, emisor, sujeto, nombre)"
                " VALUES (:p, :emisor, CAST(:p AS text), 'Persona')"
            ),
            {"p": persona, "emisor": EMISOR},
        )
    return persona


def vincular(
    administrador: Engine,
    agencia: Agencia,
    persona: UUID,
    perfil: str,
    estado: str = "activa",
) -> None:
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :id, :p, :perfil, :estado, :p)"
            ),
            {"a": agencia.id, "id": uuid4(), "p": persona, "perfil": perfil, "estado": estado},
        )


def cambiar(administrador: Engine, orden: str, **valores: object) -> None:
    with administrador.begin() as conexion:
        assert conexion.execute(text(orden), valores).rowcount == 1


@dataclass(frozen=True)
class Equipo:
    a: Agencia
    b: Agencia
    personas: dict[str, UUID]


@pytest.fixture
def equipo(administrador: Engine, agencias: DosAgencias) -> Equipo:
    """En A, una persona por perfil. El colaborador de A es además encargado en B."""
    a, b = agencias
    personas = {"encargado": a.persona}
    for perfil in ("vendedor", "colaborador"):
        personas[perfil] = persona_nueva(administrador)
        vincular(administrador, a, personas[perfil], perfil)
    vincular(administrador, b, personas["colaborador"], "encargado")
    return Equipo(a, b, personas)


def pedir(
    cliente: TestClient, firmante: Firmante, persona: UUID, ruta: str, **datos: object
) -> Any:  # noqa: ANN401
    return cliente.get(ruta, headers=firmante.cabeceras(str(persona), **datos))


@pytest.mark.parametrize("operacion", sorted(PERMISOS))
def test_matriz_con_dos_agencias(
    operacion: str, cliente: TestClient, firmante: Firmante, equipo: Equipo
) -> None:
    for perfil in PERFILES:
        persona = equipo.personas[perfil]
        permiso = PERMISOS[operacion].get(perfil)
        propia = pedir(cliente, firmante, persona, f"/agencias/{equipo.a.id}/{operacion}")
        if permiso is None:
            assert propia.status_code == 403
        else:
            assert propia.json() == {
                "agencia": str(equipo.a.id),
                "perfil": perfil,
                "condicional": permiso == "condicional",
            }
        ajena = pedir(cliente, firmante, persona, f"/agencias/{equipo.b.id}/{operacion}")
        # Sin vínculo en B no existe; con vínculo, vale el perfil de B y no el de A.
        if perfil != "colaborador":
            assert ajena.status_code == 404
        elif "encargado" in PERMISOS[operacion]:
            assert ajena.json()["perfil"] == "encargado"
        else:
            assert ajena.status_code == 403


def test_agencia_ajena_e_inexistente_responden_igual(
    cliente: TestClient, firmante: Firmante, equipo: Equipo
) -> None:
    persona = equipo.personas["vendedor"]
    ajena, inexistente = (
        pedir(cliente, firmante, persona, f"/agencias/{agencia}/E02_05")
        for agencia in (equipo.b.id, uuid4())
    )
    assert (ajena.status_code, inexistente.status_code) == (404, 404)
    assert ajena.json() | {"trace_id": ""} == inexistente.json() | {"trace_id": ""}


@pytest.mark.parametrize("estado", ["pendiente", "suspendida", "revocada"])
def test_un_vinculo_que_no_esta_activo_no_sirve(
    estado: str,
    cliente: TestClient,
    firmante: Firmante,
    equipo: Equipo,
    administrador: Engine,
) -> None:
    persona = persona_nueva(administrador)
    vincular(administrador, equipo.a, persona, "encargado", estado)
    ruta = f"/agencias/{equipo.a.id}/E02_05"
    assert pedir(cliente, firmante, persona, ruta).status_code == 404
    assert pedir(cliente, firmante, persona, "/api/v1/me").json()["accesos"] == []


def test_la_revocacion_rige_en_el_pedido_siguiente(
    cliente: TestClient, firmante: Firmante, equipo: Equipo, administrador: Engine
) -> None:
    persona = equipo.personas["colaborador"]
    cabeceras = firmante.cabeceras(str(persona))
    ruta_a, ruta_b = (f"/agencias/{agencia.id}/E02_05" for agencia in (equipo.a, equipo.b))
    assert cliente.get(ruta_a, headers=cabeceras).status_code == 200
    cambiar(
        administrador,
        "UPDATE membresia SET estado = 'revocada' WHERE agencia_id = :a AND persona_id = :p",
        a=equipo.a.id,
        p=persona,
    )
    # La misma sesión, todavía abierta. Revocar en A no afecta a B.
    assert cliente.get(ruta_a, headers=cabeceras).status_code == 404
    assert cliente.get(ruta_b, headers=cabeceras).status_code == 200
    accesos = cliente.get("/api/v1/me", headers=cabeceras).json()["accesos"]
    assert [acceso["agencia_id"] for acceso in accesos] == [str(equipo.b.id)]


def test_la_agencia_suspendida_rechaza_sus_acciones(
    cliente: TestClient, firmante: Firmante, equipo: Equipo, administrador: Engine
) -> None:
    cambiar(administrador, "UPDATE agencia SET estado = 'suspendida' WHERE id = :a", a=equipo.a.id)
    for perfil in PERFILES:
        persona = equipo.personas[perfil]
        respuesta = pedir(cliente, firmante, persona, f"/agencias/{equipo.a.id}/E02_05")
        assert respuesta.status_code == 403
    sesion = pedir(cliente, firmante, equipo.personas["colaborador"], "/api/v1/me")
    assert [a["agencia_id"] for a in sesion.json()["accesos"]] == [str(equipo.b.id)]


def test_segundo_factor_apagado_y_encendido(
    app: FastAPI, cliente: TestClient, firmante: Firmante, equipo: Equipo
) -> None:
    ruta = f"/agencias/{equipo.a.id}/E02_05"
    encargado, vendedor = equipo.personas["encargado"], equipo.personas["vendedor"]
    assert pedir(cliente, firmante, encargado, ruta).status_code == 200
    app.state.clerk = firmante.configuracion(exigir_segundo_factor=True)
    assert pedir(cliente, firmante, encargado, ruta).status_code == 403
    assert pedir(cliente, firmante, encargado, ruta, fva=[5, -1]).status_code == 403
    assert pedir(cliente, firmante, encargado, ruta, fva=[5, 5]).status_code == 200
    # Solo se exige para actuar como encargado.
    assert pedir(cliente, firmante, vendedor, ruta).status_code == 200
    assert pedir(cliente, firmante, encargado, "/api/v1/me").status_code == 200


def test_mi_sesion_cumple_el_contrato(
    cliente: TestClient, firmante: Firmante, equipo: Equipo, contrato: dict[str, Any]
) -> None:
    respuesta = pedir(cliente, firmante, equipo.personas["colaborador"], "/api/v1/me")
    assert respuesta.status_code == 200
    assert respuesta.headers["cache-control"] == "no-store"
    validador(contrato, "Sesion").validate(respuesta.json())
    assert respuesta.json()["persona_id"] == str(equipo.personas["colaborador"])
    assert {(a["agencia_id"], a["perfil"]) for a in respuesta.json()["accesos"]} == {
        (str(equipo.a.id), "colaborador"),
        (str(equipo.b.id), "encargado"),
    }


def test_identidad_desconocida_no_crea_nada(
    cliente: TestClient,
    firmante: Firmante,
    equipo: Equipo,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    contar = text("SELECT count(*) FROM persona")
    with administrador.connect() as conexion:
        antes = conexion.scalar(contar)
    for ruta in ("/api/v1/me", f"/agencias/{equipo.a.id}/E02_05"):
        respuesta = pedir(cliente, firmante, uuid4(), ruta)
        assert respuesta.status_code == 403
        validador(contrato, "Fallo").validate(respuesta.json())
    with administrador.connect() as conexion:
        assert conexion.scalar(contar) == antes


@pytest.mark.parametrize(
    "cambios", [{"exp": 1}, {"iss": "https://otro.invalid"}, {"azp": "https://ajeno.invalid"}]
)
def test_un_token_invalido_da_401_en_cualquier_ruta(
    cambios: dict[str, object], cliente: TestClient, firmante: Firmante, equipo: Equipo
) -> None:
    persona = equipo.personas["encargado"]
    for ruta in ("/api/v1/me", f"/agencias/{equipo.a.id}/E02_05"):
        respuesta = pedir(cliente, firmante, persona, ruta, **cambios)
        assert respuesta.status_code == 401
        assert respuesta.headers["www-authenticate"] == "Bearer"


def test_la_cuenta_de_administracion(
    cliente: TestClient, firmante: Firmante, equipo: Equipo, administrador: Engine
) -> None:
    sujeto = f"user_{uuid4().hex}"
    for _ in range(2):  # Cada arranque la vuelve a crear sin duplicar.
        crear_administrador(administrador, emisor=EMISOR, usuario=sujeto)
    cabeceras = firmante.cabeceras(sujeto)
    sesion = cliente.get("/api/v1/me", headers=cabeceras).json()
    assert (sesion["es_administrador"], sesion["accesos"]) == (True, [])
    assert cliente.get("/plataforma", headers=cabeceras).json() == sesion["persona_id"]
    # No entra a la cartera de ninguna agencia.
    ruta = f"/agencias/{equipo.a.id}/E02_05"
    assert cliente.get(ruta, headers=cabeceras).status_code == 404


def test_un_encargado_no_administra_la_plataforma(
    cliente: TestClient, firmante: Firmante, equipo: Equipo
) -> None:
    encargado = equipo.personas["encargado"]
    assert pedir(cliente, firmante, encargado, "/plataforma").status_code == 403
    assert pedir(cliente, firmante, encargado, "/api/v1/me").json()["es_administrador"] is False


def test_la_api_no_puede_darse_la_administracion(grupos: Grupos, equipo: Equipo) -> None:
    for orden in (
        "SELECT persona_id FROM administrador",
        "INSERT INTO administrador (persona_id) VALUES (:p)",
    ):
        with (
            pytest.raises(ProgrammingError),
            grupos.escritura.transaccion(persona=equipo.a.persona) as conexion,
        ):
            conexion.execute(text(orden), {"p": equipo.a.persona})
