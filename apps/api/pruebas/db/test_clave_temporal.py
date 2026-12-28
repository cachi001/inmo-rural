"""El cambio obligatorio de la contraseña temporal, con la API y la base reales."""

from collections.abc import Callable, Iterator
from typing import Annotated, Any
from uuid import UUID, uuid4

import pytest
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import Engine, text

from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import EMISOR, Firmante
from inmorural_api.auth import rutas
from inmorural_api.auth.acceso_temporal import (
    CuentaLista,
    emitir,
    preparar_cuenta,
    reemplazar,
)
from inmorural_api.auth.cuentas import (
    ClaveNoAdmitida,
    Cuenta,
    CuentasDeEnsayo,
    CuentasNoDisponibles,
)
from inmorural_api.auth.dependencias import exigir, exigir_administrador
from inmorural_api.auth.matriz import DE_PLATAFORMA, PERMISOS
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores

pytestmark = pytest.mark.integracion

PROPIA = "una frase larga y propia"


class Persona:
    """Alguien con cuenta, vínculo activo y contraseña temporal pendiente."""

    def __init__(self, id_: UUID, sujeto: str, correo: str, clave: str) -> None:
        self.id, self.sujeto, self.correo, self.clave = id_, sujeto, correo, clave


@pytest.fixture
def cuentas() -> CuentasDeEnsayo:
    return CuentasDeEnsayo()


@pytest.fixture
def cliente(grupos: Grupos, firmante: Firmante, cuentas: CuentasDeEnsayo) -> Iterator[TestClient]:
    app = FastAPI()
    instalar_errores(app)
    app.include_router(rutas.router, prefix="/api/v1")

    def proteger(ruta: str, control: Callable[..., object]) -> None:
        @app.get(ruta)
        def protegida(_: Annotated[object, Depends(control)]) -> str:
            return "pasó"

    for operacion in PERMISOS:
        proteger(f"/agencias/{{agenciaId}}/{operacion}", exigir(operacion))
    for operacion in DE_PLATAFORMA:
        proteger(f"/plataforma/{operacion}", exigir_administrador(operacion))
    app.state.grupos, app.state.clerk, app.state.cuentas = grupos, firmante.configuracion(), cuentas
    yield TestClient(app)


@pytest.fixture
def persona(agencias: DosAgencias, grupos: Grupos, cuentas: CuentasDeEnsayo) -> Persona:
    return sumar(agencias[0], grupos, cuentas)


def preparar(cuentas: CuentasDeEnsayo, grupos: Grupos, correo: str, agencia: UUID) -> CuentaLista:
    return preparar_cuenta(
        cuentas, grupos.lectura, emisor=EMISOR, correo=correo, agencia=agencia, alta=uuid4()
    )


def sumar(a: Agencia, grupos: Grupos, cuentas: CuentasDeEnsayo) -> Persona:
    correo, id_ = f"{uuid4().hex}@example.com", uuid4()
    lista = preparar(cuentas, grupos, correo, a.id)
    with grupos.escritura.transaccion(agencia=a.id, persona=a.persona) as conexion:
        conexion.execute(
            text("INSERT INTO persona (id, emisor, sujeto, nombre) VALUES (:p, :e, :s, 'Nueva')"),
            {"p": id_, "e": EMISOR, "s": lista.sujeto},
        )
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :m, :p, 'encargado', 'activa', :por)"
            ),
            {"a": a.id, "m": uuid4(), "p": id_, "por": a.persona},
        )
        acceso = emitir(conexion, lista, agencia=a.id, persona=id_, por=a.persona)
    assert acceso.clave is not None
    assert acceso.vence_en is not None
    return Persona(id_, lista.sujeto, correo, acceso.clave)


def elegir(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    clave: str = PROPIA,
    *,
    confirma: bool = True,
) -> int:
    if confirma:
        # La persona pone el código que le llegó por correo.
        cliente.app.state.cuentas.sin_confirmar.discard(persona.sujeto)  # type: ignore[attr-defined]
    respuesta = cliente.put(
        "/api/v1/me/clave", json={"clave": clave}, headers=firmante.cabeceras(persona.sujeto)
    )
    assert clave not in respuesta.text
    return respuesta.status_code


def sesion(cliente: TestClient, firmante: Firmante, persona: Persona) -> dict[str, Any]:
    datos: dict[str, Any] = cliente.get(
        "/api/v1/me", headers=firmante.cabeceras(persona.sujeto)
    ).json()
    return datos


def vencer(administrador: Engine, persona: Persona) -> None:
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE acceso_temporal SET vence_en = now() WHERE persona_id = :p"),
            {"p": persona.id},
        )


def test_hasta_cambiarla_no_se_admite_ninguna_operacion(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    agencias: DosAgencias,
    administrador: Engine,
) -> None:
    with administrador.begin() as conexion:
        conexion.execute(text("INSERT INTO administrador VALUES (:p)"), {"p": persona.id})
    protegidas = [f"/agencias/{agencias[0].id}/{o}" for o in PERMISOS if "encargado" in PERMISOS[o]]
    protegidas += [f"/plataforma/{o}" for o in DE_PLATAFORMA]
    cabeceras = firmante.cabeceras(persona.sujeto)
    assert {cliente.get(r, headers=cabeceras).status_code for r in protegidas} == {403}
    # Una agencia ajena sigue sin revelarse.
    ajena = f"/agencias/{agencias[1].id}/E02_05"
    assert cliente.get(ajena, headers=cabeceras).status_code == 404
    assert elegir(cliente, firmante, persona) == 204
    assert {cliente.get(r, headers=cabeceras).status_code for r in protegidas} == {200}


def test_la_sesion_avisa_y_deja_de_avisar(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    administrador: Engine,
    contrato: dict[str, Any],
) -> None:
    datos = sesion(cliente, firmante, persona)
    validador(contrato, "Sesion").validate(datos)
    assert datos["clave_temporal"] == "vigente"
    vencer(administrador, persona)
    assert sesion(cliente, firmante, persona)["clave_temporal"] == "vencida"
    with administrador.begin() as conexion:
        conexion.execute(
            text("DELETE FROM acceso_temporal WHERE persona_id = :p"), {"p": persona.id}
        )
    datos = sesion(cliente, firmante, persona)
    validador(contrato, "Sesion").validate(datos)
    assert "clave_temporal" not in datos


def test_al_elegir_la_temporal_deja_de_servir(
    cliente: TestClient, firmante: Firmante, persona: Persona, cuentas: CuentasDeEnsayo
) -> None:
    assert elegir(cliente, firmante, persona) == 204
    assert not cuentas.es_la_actual(persona.sujeto, persona.clave)
    assert cuentas.es_la_actual(persona.sujeto, PROPIA)
    # Ya no hay nada que cambiar por acá.
    assert elegir(cliente, firmante, persona, "otra frase larga y propia") == 409


def test_sin_confirmar_el_correo_no_se_elige(
    cliente: TestClient, firmante: Firmante, persona: Persona, cuentas: CuentasDeEnsayo
) -> None:
    """Quien dio el alta conoce la temporal, pero no recibe el código."""
    assert elegir(cliente, firmante, persona, confirma=False) == 403
    assert cuentas.es_la_actual(persona.sujeto, persona.clave)
    assert sesion(cliente, firmante, persona)["clave_temporal"] == "vigente"
    assert elegir(cliente, firmante, persona) == 204


def test_no_se_puede_repetir_la_temporal(
    cliente: TestClient, firmante: Firmante, persona: Persona
) -> None:
    assert elegir(cliente, firmante, persona, persona.clave) == 422
    assert sesion(cliente, firmante, persona)["clave_temporal"] == "vigente"


def test_la_que_eligio_al_recuperarla_vale_como_definitiva(
    cliente: TestClient, firmante: Firmante, persona: Persona, cuentas: CuentasDeEnsayo
) -> None:
    # Lo que hace «Olvidé mi contraseña» en Clerk, antes de que la API se entere.
    cuentas.cambiar_clave(persona.sujeto, PROPIA)
    assert elegir(cliente, firmante, persona, PROPIA) == 204
    assert elegir(cliente, firmante, persona, PROPIA) == 409


def test_vencida_la_temporal_vale_la_recuperada_y_no_otra(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    cuentas: CuentasDeEnsayo,
    administrador: Engine,
) -> None:
    vencer(administrador, persona)
    assert elegir(cliente, firmante, persona, persona.clave) == 403
    assert elegir(cliente, firmante, persona, PROPIA) == 403
    cuentas.cambiar_clave(persona.sujeto, PROPIA)
    assert elegir(cliente, firmante, persona, PROPIA) == 204


@pytest.mark.parametrize("clave", ["corta", "x" * 73])
def test_el_largo_se_rechaza_sin_mostrarla(
    clave: str, cliente: TestClient, firmante: Firmante, persona: Persona
) -> None:
    assert elegir(cliente, firmante, persona, clave) == 400


def test_vencida_no_se_puede_cambiar(
    cliente: TestClient, firmante: Firmante, persona: Persona, administrador: Engine
) -> None:
    vencer(administrador, persona)
    assert elegir(cliente, firmante, persona) == 403


@pytest.mark.parametrize(("falla", "estado"), [(ClaveNoAdmitida, 422), (CuentasNoDisponibles, 503)])
def test_si_clerk_no_la_acepta_sigue_pendiente(
    falla: type[Exception],
    estado: int,
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    cuentas: CuentasDeEnsayo,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fallar(*_: object) -> None:
        raise falla

    monkeypatch.setattr(cuentas, "cambiar_clave", fallar)
    assert elegir(cliente, firmante, persona) == estado
    assert sesion(cliente, firmante, persona)["clave_temporal"] == "vigente"


def reemplazo(a: Agencia, grupos: Grupos, cuentas: CuentasDeEnsayo, persona: Persona) -> str | None:
    return reemplazar(
        grupos.escritura,
        cuentas,
        sujeto=persona.sujeto,
        agencia=a.id,
        persona=persona.id,
        por=a.persona,
    ).clave


def test_un_reemplazo_anula_la_anterior_y_renueva_el_plazo(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    agencias: DosAgencias,
    grupos: Grupos,
    cuentas: CuentasDeEnsayo,
    administrador: Engine,
) -> None:
    vencer(administrador, persona)
    nueva = reemplazo(agencias[0], grupos, cuentas, persona)
    assert nueva is not None
    assert not cuentas.es_la_actual(persona.sujeto, persona.clave)
    assert cuentas.es_la_actual(persona.sujeto, nueva)
    assert sesion(cliente, firmante, persona)["clave_temporal"] == "vigente"


def test_no_se_reemplaza_la_propia_ni_la_de_otra_agencia(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    agencias: DosAgencias,
    grupos: Grupos,
    cuentas: CuentasDeEnsayo,
) -> None:
    with pytest.raises(HTTPException) as error:
        reemplazo(agencias[1], grupos, cuentas, persona)
    assert error.value.status_code == 409
    assert cuentas.es_la_actual(persona.sujeto, persona.clave)
    assert elegir(cliente, firmante, persona) == 204
    with pytest.raises(HTTPException) as error:
        reemplazo(agencias[0], grupos, cuentas, persona)
    assert error.value.status_code == 409
    assert cuentas.es_la_actual(persona.sujeto, PROPIA)


def test_con_el_correo_confirmado_no_se_da_otra(
    persona: Persona, agencias: DosAgencias, grupos: Grupos, cuentas: CuentasDeEnsayo
) -> None:
    """Confirmó y no llegó a elegir: con otra temporal, quien la pide se quedaría con la cuenta."""
    cuentas.sin_confirmar.discard(persona.sujeto)
    with pytest.raises(HTTPException) as error:
        reemplazo(agencias[0], grupos, cuentas, persona)
    assert error.value.status_code == 409
    assert cuentas.es_la_actual(persona.sujeto, persona.clave)


def test_un_reemplazo_durante_el_cambio_se_rechaza(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    agencias: DosAgencias,
    grupos: Grupos,
    cuentas: CuentasDeEnsayo,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    original = cuentas.cambiar_clave

    def cambiar(sujeto: str, clave: str) -> None:
        with pytest.raises(HTTPException) as error:
            reemplazo(agencias[0], grupos, cuentas, persona)
        assert error.value.status_code == 409
        original(sujeto, clave)

    monkeypatch.setattr(cuentas, "cambiar_clave", cambiar)
    assert elegir(cliente, firmante, persona) == 204
    assert cuentas.es_la_actual(persona.sujeto, PROPIA)


def test_si_confirma_mientras_se_reemplaza_la_nueva_no_se_entrega(
    cliente: TestClient,
    firmante: Firmante,
    persona: Persona,
    agencias: DosAgencias,
    grupos: Grupos,
    cuentas: CuentasDeEnsayo,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Mientras Clerk atiende el reemplazo, la persona hace todo su primer ingreso."""
    original = cuentas.cambiar_clave
    cruzado: list[bool] = []

    def cambiar(sujeto: str, clave: str) -> None:
        if not cruzado:
            cruzado.append(True)
            assert elegir(cliente, firmante, persona) == 204
        original(sujeto, clave)

    monkeypatch.setattr(cuentas, "cambiar_clave", cambiar)
    with pytest.raises(HTTPException) as error:
        reemplazo(agencias[0], grupos, cuentas, persona)
    assert error.value.status_code == 409


# Preparación de la cuenta


def test_una_cuenta_verificada_no_recibe_clave(
    grupos: Grupos, monkeypatch: pytest.MonkeyPatch
) -> None:
    cuentas = CuentasDeEnsayo()
    monkeypatch.setattr(cuentas, "buscar", lambda _: Cuenta("user_x", True, None))
    lista = preparar(cuentas, grupos, "a@b.c", uuid4())
    assert (lista.sujeto, lista.clave) == ("user_x", None)


def test_una_cuenta_sin_verificar_se_rechaza(
    grupos: Grupos, cuentas: CuentasDeEnsayo, persona: Persona, monkeypatch: pytest.MonkeyPatch
) -> None:
    def pedir() -> int:
        with pytest.raises(HTTPException) as error:
            preparar(cuentas, grupos, persona.correo, uuid4())
        return error.value.status_code

    # La creó otra alta y ya tiene persona: es de alguien.
    assert pedir() == 422
    assert cuentas.es_la_actual(persona.sujeto, persona.clave)
    # La registró la propia persona en Clerk, sin confirmar el correo.
    monkeypatch.setattr(cuentas, "buscar", lambda _: Cuenta("user_x", False, None))
    assert pedir() == 422


def test_un_alta_cortada_se_retoma(grupos: Grupos, cuentas: CuentasDeEnsayo) -> None:
    correo = f"{uuid4().hex}@example.com"

    def intentar() -> tuple[str, str]:
        lista = preparar(cuentas, grupos, correo, uuid4())
        assert lista.clave is not None
        return lista.sujeto, lista.clave

    # La primera nunca llegó a guardar la persona.
    sujeto, perdida = intentar()
    otra_vez, clave = intentar()
    assert otra_vez == sujeto
    assert not cuentas.es_la_actual(sujeto, perdida)
    assert cuentas.es_la_actual(sujeto, clave)
