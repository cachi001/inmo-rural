"""Datos de la inmobiliaria y manejo de su equipo, con dos agencias y la base real."""

import json
from collections.abc import Callable, Iterator
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from dataclasses import dataclass, replace
from datetime import UTC, datetime, timedelta
from itertools import islice
from threading import Barrier, Event
from time import monotonic, sleep, time
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from httpx2 import Response
from sqlalchemy import Engine, text

from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import EMISOR, Firmante
from inmorural_api.agencias import equipo as modulo_equipo
from inmorural_api.agencias import rutas
from inmorural_api.auth import rutas as rutas_de_sesion
from inmorural_api.auth.acceso_temporal import PEDIDOS_EN_TURNO
from inmorural_api.auth.cuentas import Cuenta, CuentasDeEnsayo, CuentasNoDisponibles
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.telemetria import TrazarPedidos

pytestmark = pytest.mark.integracion

PROPIA = "una frase larga y propia"
MOTIVO = "Motivo reservado de la prueba"
CORDOBA, LOCALIDAD, DE_OTRA = "14", "14098010", "10098010"
DATOS = {
    "nombre": "Campos Nuevos",
    "whatsapp": "351 555 0110",
    "correo": "consultas@example.com",
    "matricula": "CPI 1234",
    "direccion": "San Martín 100",
    "zona_horaria": "America/Argentina/Mendoza",
    "provincia_id": CORDOBA,
    "localidad_id": LOCALIDAD,
}


class Cuentas(CuentasDeEnsayo):
    """Anota qué se le pidió, y admite cuentas que ya existían."""

    def __init__(self) -> None:
        super().__init__()
        self.pedidos: list[str] = []

    def existente(self, correo: str, *, verificado: bool, sujeto: str | None = None) -> str:
        cuenta = Cuenta(sujeto or f"user_{uuid4().hex}", verificado, None)
        self._cuentas[correo] = (cuenta, PROPIA)
        return cuenta.sujeto

    def agregado(self, correo: str) -> None:
        """La persona lo sumó a su cuenta, además del suyo, sin confirmarlo."""
        cuenta, clave = self._cuentas[correo]
        self._cuentas[correo] = (replace(cuenta, correo_principal=False), clave)

    def verificar(self, correo: str) -> None:
        cuenta, clave = self._cuentas[correo]
        self._cuentas[correo] = (replace(cuenta, correo_verificado=True), clave)

    def crear(self, *, correo: str, clave: str, alta: UUID) -> str:
        self.pedidos.append("crear")
        return super().crear(correo=correo, clave=clave, alta=alta)

    def cambiar_clave(self, sujeto: str, clave: str) -> None:
        self.pedidos.append("cambiar_clave")
        super().cambiar_clave(sujeto, clave)


@dataclass(frozen=True)
class Alguien:
    persona: UUID
    membresia: UUID


@dataclass(frozen=True)
class Api:
    """Pedidos a la API en nombre de una persona, comparados con el contrato."""

    cliente: TestClient
    firmante: Firmante
    contrato: dict[str, Any]

    def pedir(
        self,
        metodo: str,
        ruta: str,
        quien: UUID | str,
        *,
        json: object = None,
        clave: UUID | None = None,
        version: int | None = None,
    ) -> Response:
        cabeceras = self.firmante.cabeceras(str(quien))
        if metodo != "GET":
            cabeceras["Idempotency-Key"] = str(clave or uuid4())
        if version is not None:
            cabeceras["X-Version-Esperada"] = str(version)
        respuesta: Response = self.cliente.request(
            metodo, f"/api/v1{ruta}", json=json, headers=cabeceras
        )
        if respuesta.status_code >= 400:
            validador(self.contrato, "Fallo").validate(respuesta.json())
        elif respuesta.status_code != 204:
            assert respuesta.headers["cache-control"] == "no-store"
        return respuesta

    def valido(self, respuesta: Response, esquema: str, estado: int = 200) -> Any:  # noqa: ANN401
        assert respuesta.status_code == estado, respuesta.text
        validador(self.contrato, esquema).validate(respuesta.json())
        return respuesta.json()

    def sumar(
        self,
        a: Agencia,
        correo: str,
        *,
        quien: UUID | None = None,
        clave: UUID | None = None,
        perfil: str = "vendedor",
        nombre: str = "Nadia Inventada",
    ) -> Response:
        cuerpo = {"nombre": nombre, "correo": correo, "perfil": perfil}
        return self.pedir(
            "POST", f"/agencias/{a.id}/miembros", quien or a.persona, json=cuerpo, clave=clave
        )

    def cambiar(
        self,
        a: Agencia,
        miembro: UUID | str,
        accion: str,
        *,
        quien: UUID | None = None,
        clave: UUID | None = None,
        version: int = 1,
        motivo: str = MOTIVO,
        perfil: str | None = None,
    ) -> Response:
        cuerpo = {"accion": accion, "motivo": motivo} | ({"perfil": perfil} if perfil else {})
        return self.pedir(
            "POST",
            f"/agencias/{a.id}/miembros/{miembro}/cambios",
            quien or a.persona,
            json=cuerpo,
            clave=clave,
            version=version,
        )

    def ver(self, a: Agencia, miembro: UUID | str) -> dict[str, Any]:
        datos: dict[str, Any] = self.valido(
            self.pedir("GET", f"/agencias/{a.id}/miembros/{miembro}", a.persona), "Miembro"
        )
        return datos

    def otra_clave(
        self,
        a: Agencia,
        miembro: UUID | str,
        *,
        quien: UUID | None = None,
        clave: UUID | None = None,
    ) -> Response:
        ruta = f"/agencias/{a.id}/miembros/{miembro}/clave"
        return self.pedir("POST", ruta, quien or a.persona, clave=clave)


@pytest.fixture
def cuentas() -> Cuentas:
    return Cuentas()


@pytest.fixture
def api(
    grupos: Grupos, firmante: Firmante, cuentas: Cuentas, contrato: dict[str, Any]
) -> Iterator[Api]:
    app = FastAPI()
    instalar_errores(app)
    app.add_middleware(TrazarPedidos)
    app.include_router(rutas.router, prefix="/api/v1")
    app.include_router(rutas_de_sesion.router, prefix="/api/v1")
    app.state.grupos, app.state.clerk, app.state.cuentas = grupos, firmante.configuracion(), cuentas
    yield Api(TestClient(app), firmante, contrato)


Integrar = Callable[..., Alguien]


@pytest.fixture
def integrar(administrador: Engine) -> Integrar:
    """Agrega directo en la base a alguien con vínculo."""

    def agregar(
        a: Agencia, perfil: str, estado: str = "activa", persona: UUID | None = None
    ) -> Alguien:
        nuevo = Alguien(persona or uuid4(), uuid4())
        with administrador.begin() as conexion:
            if persona is None:
                conexion.execute(
                    text(
                        "INSERT INTO persona (id, emisor, sujeto, nombre)"
                        " VALUES (:p, :e, CAST(:p AS text), 'Persona')"
                    ),
                    {"p": nuevo.persona, "e": EMISOR},
                )
            conexion.execute(
                text(
                    "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                    " VALUES (:a, :m, :p, :perfil, :estado, :p)"
                ),
                {
                    "a": a.id,
                    "m": nuevo.membresia,
                    "p": nuevo.persona,
                    "perfil": perfil,
                    "estado": estado,
                },
            )
        return nuevo

    return agregar


def ejecutar(administrador: Engine, orden: str, **valores: object) -> None:
    with administrador.begin() as conexion:
        assert conexion.execute(text(orden), valores).rowcount == 1


def leer(administrador: Engine, consulta: str, **valores: object) -> Any:  # noqa: ANN401
    with administrador.connect() as conexion:
        return conexion.execute(text(consulta), valores).one()


def contar(administrador: Engine, tabla: str, agencia: UUID) -> int:
    consulta = f"SELECT count(*) AS total FROM {tabla} WHERE agencia_id = :a"  # noqa: S608
    total: int = leer(administrador, consulta, a=agencia).total
    return total


def correo_nuevo() -> str:
    return f"{uuid4().hex}@example.com"


def suspender_agencia(administrador: Engine, a: Agencia) -> None:
    ejecutar(administrador, "UPDATE agencia SET estado = 'suspendida' WHERE id = :a", a=a.id)


def a_la_vez(*pedidos: Callable[[], Response]) -> list[Response]:
    salida = Barrier(len(pedidos))

    def largar(pedido: Callable[[], Response]) -> Response:
        salida.wait(timeout=10)
        return pedido()

    with ThreadPoolExecutor(len(pedidos)) as hilos:
        return list(hilos.map(largar, pedidos))


# Consulta de la inmobiliaria


def test_cada_perfil_ve_su_inmobiliaria_y_no_la_otra(
    api: Api, agencias: DosAgencias, integrar: Integrar
) -> None:
    a, b = agencias
    personas = [a.persona, *(integrar(a, p).persona for p in ("vendedor", "colaborador"))]
    for persona in personas:
        datos = api.valido(api.pedir("GET", f"/agencias/{a.id}", persona), "VistaAgencia")
        validador(api.contrato, "Agencia").validate(datos)
        # Anterior a C-14: lo que falta se omite.
        assert "correo" not in datos
        assert api.pedir("GET", f"/agencias/{b.id}", persona).status_code == 404
        assert api.pedir("GET", f"/agencias/{uuid4()}", persona).status_code == 404


def test_la_plataforma_ve_solo_el_estado(
    api: Api, agencias: DosAgencias, integrar: Integrar, administrador: Engine
) -> None:
    a, b = agencias
    plataforma = integrar(b, "vendedor").persona
    ejecutar(administrador, "INSERT INTO administrador VALUES (:p)", p=plataforma)
    minimo = {"id": str(a.id), "estado": "activa", "version": 1}
    ruta = f"/agencias/{a.id}"
    assert api.valido(api.pedir("GET", ruta, plataforma), "EstadoPlataforma") == minimo
    # En la que además trabaja, la ve como parte del equipo.
    api.valido(api.pedir("GET", f"/agencias/{b.id}", plataforma), "Agencia")
    for agencia in (a, b):
        suspender_agencia(administrador, agencia)
        datos = api.valido(api.pedir("GET", f"/agencias/{agencia.id}", plataforma), "VistaAgencia")
        assert datos == {"id": str(agencia.id), "estado": "suspendida", "version": 1}
    assert api.pedir("GET", f"/agencias/{uuid4()}", plataforma).status_code == 404
    # Ver el estado no abre el equipo.
    assert api.pedir("GET", f"{ruta}/miembros", plataforma).status_code == 404


def test_suspendida_no_atiende_a_su_equipo(
    api: Api, agencias: DosAgencias, administrador: Engine
) -> None:
    a, _ = agencias
    suspender_agencia(administrador, a)
    ruta = f"/agencias/{a.id}"
    assert api.pedir("GET", ruta, a.persona).status_code == 403
    assert api.pedir("PUT", ruta, a.persona, json=DATOS, version=1).status_code == 403
    assert api.pedir("GET", f"{ruta}/miembros", a.persona).status_code == 403
    assert api.sumar(a, correo_nuevo()).status_code == 403


def test_con_la_contrasena_temporal_no_se_consulta(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    a, _ = agencias
    correo = correo_nuevo()
    api.valido(api.sumar(a, correo, perfil="encargado"), "MiembroSumado", 201)
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    for ruta in ("", "/miembros"):
        respuesta = api.pedir("GET", f"/agencias/{a.id}{ruta}", cuenta.sujeto)
        assert respuesta.status_code == 403


# Datos de la inmobiliaria


def test_editar_cambia_todo_menos_la_direccion_web(
    api: Api, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    ruta = f"/agencias/{a.id}"
    antes = api.pedir("GET", ruta, a.persona).json()
    datos = api.valido(api.pedir("PUT", ruta, a.persona, json=DATOS, version=1), "Agencia")
    esperado = DATOS | {k: antes[k] for k in ("id", "slug", "estado")} | {"version": 2}
    assert datos == esperado
    assert api.pedir("GET", ruta, a.persona).json() == esperado
    consulta = "SELECT contacto, version FROM agencia WHERE id = :a"
    assert leer(administrador, consulta, a=a.id).contacto == DATOS["correo"]
    assert tuple(leer(administrador, consulta, a=b.id)) == ("canal", 1)
    actividad = leer(
        administrador,
        "SELECT actor_id, recurso_id FROM actividad WHERE agencia_id = :a"
        " AND tipo = 'agencia_editada'",
        a=a.id,
    )
    assert tuple(actividad) == (a.membresia, a.id)


def test_lo_opcional_que_no_viene_se_borra(api: Api, agencias: DosAgencias) -> None:
    a, _ = agencias
    ruta = f"/agencias/{a.id}"
    api.valido(api.pedir("PUT", ruta, a.persona, json=DATOS, version=1), "Agencia")
    sin = {k: v for k, v in DATOS.items() if k not in {"matricula", "direccion"}}
    datos = api.valido(api.pedir("PUT", ruta, a.persona, json=sin, version=2), "Agencia")
    assert not {"matricula", "direccion"} & datos.keys()


def test_un_correo_largo_entra_en_la_columna_anterior(api: Api, agencias: DosAgencias) -> None:
    a, _ = agencias
    largo = "a" * 60 + "@" + "b" * 180 + ".com"
    respuesta = api.pedir(
        "PUT", f"/agencias/{a.id}", a.persona, json=DATOS | {"correo": largo}, version=1
    )
    assert api.valido(respuesta, "Agencia")["correo"] == largo


@pytest.mark.parametrize(
    ("cambio", "campo"),
    [
        ({"localidad_id": DE_OTRA}, "localidad_id"),
        ({"localidad_id": "14999999999"}, "localidad_id"),
        ({"zona_horaria": "America/Inventada"}, "zona_horaria"),
        ({"zona_horaria": "../../etc/passwd"}, "zona_horaria"),
        ({"nombre": "   "}, "nombre"),
        ({"correo": "sin-arroba"}, "correo"),
        ({"matricula": None}, "matricula"),
        ({"slug": "otra"}, "slug"),
        ({"estado": "suspendida"}, "estado"),
    ],
)
def test_un_dato_invalido_se_nombra_y_no_guarda_nada(
    cambio: dict[str, object], campo: str, api: Api, agencias: DosAgencias
) -> None:
    a, _ = agencias
    ruta = f"/agencias/{a.id}"
    antes = api.pedir("GET", ruta, a.persona).json()
    respuesta = api.pedir("PUT", ruta, a.persona, json=DATOS | cambio, version=1)
    assert (respuesta.status_code, respuesta.json()["campos"]) == (400, [campo])
    assert api.pedir("GET", ruta, a.persona).json() == antes


def test_editar_pide_la_version_vigente_y_se_puede_repetir(
    api: Api, agencias: DosAgencias, administrador: Engine
) -> None:
    a, _ = agencias
    ruta, clave = f"/agencias/{a.id}", uuid4()
    antes = contar(administrador, "actividad", a.id)
    for _ in range(2):
        respuesta = api.pedir("PUT", ruta, a.persona, json=DATOS, version=1, clave=clave)
        assert api.valido(respuesta, "Agencia")["version"] == 2
    assert contar(administrador, "actividad", a.id) == antes + 1
    otro = DATOS | {"nombre": "Otro"}
    # La misma clave para otra cosa, y una versión que ya pasó.
    respuestas = [
        api.pedir("PUT", ruta, a.persona, json=otro, version=1, clave=clave),
        api.pedir("PUT", ruta, a.persona, json=otro, version=1),
    ]
    assert [r.status_code for r in respuestas] == [409, 409]
    assert api.pedir("PUT", ruta, a.persona, json=otro).status_code == 400


# Quién puede qué


def test_solo_el_encargado_maneja_el_equipo(
    api: Api, agencias: DosAgencias, integrar: Integrar, cuentas: Cuentas
) -> None:
    a, b = agencias
    for perfil in ("vendedor", "colaborador"):
        otro = integrar(a, perfil).persona
        # Ser encargado en la otra no le da nada en esta.
        integrar(b, "encargado", persona=otro)
        respuestas = [
            api.pedir("PUT", f"/agencias/{a.id}", otro, json=DATOS, version=1),
            api.pedir("GET", f"/agencias/{a.id}/miembros/{a.membresia}", otro),
            api.sumar(a, correo_nuevo(), quien=otro),
            api.cambiar(a, a.membresia, "revocar", quien=otro),
            api.otra_clave(a, a.membresia, quien=otro),
        ]
        assert [r.status_code for r in respuestas] == [403] * 5
        lista = api.pedir("GET", f"/agencias/{a.id}/miembros", otro)
        assert lista.status_code == (200 if perfil == "vendedor" else 403)
    assert cuentas.pedidos == []


def test_el_encargado_de_otra_no_existe_aca(api: Api, agencias: DosAgencias) -> None:
    a, b = agencias
    por_ruta_ajena = [
        api.pedir("PUT", f"/agencias/{b.id}", a.persona, json=DATOS, version=1),
        api.pedir("GET", f"/agencias/{b.id}/miembros", a.persona),
        api.pedir("GET", f"/agencias/{b.id}/miembros/{b.membresia}", a.persona),
        api.sumar(b, correo_nuevo(), quien=a.persona),
        api.cambiar(b, b.membresia, "suspender", quien=a.persona),
        api.otra_clave(b, b.membresia, quien=a.persona),
    ]
    # Por la ruta propia, un vínculo ajeno responde igual que uno inexistente.
    for miembro in (b.membresia, uuid4()):
        por_ruta_ajena += [
            api.pedir("GET", f"/agencias/{a.id}/miembros/{miembro}", a.persona),
            api.cambiar(a, miembro, "revocar"),
            api.otra_clave(a, miembro),
        ]
    assert {r.status_code for r in por_ruta_ajena} == {404}
    assert len({json.dumps(r.json() | {"trace_id": ""}) for r in por_ruta_ajena}) == 1
    assert api.ver(b, b.membresia)["estado"] == "activa"


# Lista


def test_la_lista_no_mezcla_equipos_ni_muestra_a_quien_salio(
    api: Api, agencias: DosAgencias, integrar: Integrar
) -> None:
    a, b = agencias
    dentro = {integrar(a, "colaborador", estado).membresia for estado in ("activa", "suspendida")}
    fuera = integrar(a, "vendedor", "revocada").membresia
    integrar(b, "vendedor")
    datos = api.valido(api.pedir("GET", f"/agencias/{a.id}/miembros", a.persona), "PaginaMiembro")
    assert {m["id"] for m in datos["items"]} == {str(i) for i in dentro | {a.membresia}}
    assert "siguiente" not in datos
    assert api.ver(a, fuera)["estado"] == "revocada"


def test_la_lista_se_recorre_de_a_paginas(
    api: Api, agencias: DosAgencias, integrar: Integrar
) -> None:
    a, b = agencias
    todos = {str(a.membresia), *(str(integrar(a, "vendedor").membresia) for _ in range(4))}
    ruta = f"/agencias/{a.id}/miembros"
    vistos: list[str] = []
    paginas, cursor = 0, ""
    while paginas == 0 or cursor:
        datos = api.valido(api.pedir("GET", f"{ruta}?limite=2{cursor}", a.persona), "PaginaMiembro")
        vistos += [m["id"] for m in datos["items"]]
        paginas += 1
        cursor = f"&cursor={datos['siguiente']}" if "siguiente" in datos else ""
    assert (paginas, len(vistos), set(vistos)) == (3, 5, todos)
    for mala in ("limite=0", "limite=101", "cursor=x", f"cursor={b.membresia}"):
        respuesta = api.pedir("GET", f"{ruta}?{mala}", a.persona)
        assert (respuesta.status_code, respuesta.json()["campos"]) == (400, [mala.split("=")[0]])


def test_la_clave_pendiente_solo_la_ve_el_encargado_que_la_emitio(
    api: Api, agencias: DosAgencias, integrar: Integrar, administrador: Engine
) -> None:
    a, b = agencias
    sumado = api.valido(api.sumar(a, correo_nuevo()), "MiembroSumado", 201)["miembro"]
    assert sumado["clave_temporal"] == "vigente"
    persona = UUID(sumado["persona_id"])
    en_b = integrar(b, "vendedor", persona=persona).membresia

    def en_lista(quien: UUID) -> dict[str, Any]:
        datos = api.valido(api.pedir("GET", f"/agencias/{a.id}/miembros", quien), "PaginaMiembro")
        hallado: dict[str, Any] = next(m for m in datos["items"] if m["id"] == sumado["id"])
        return hallado

    vendedor = integrar(a, "vendedor").persona
    visto = en_lista(a.persona)
    assert visto["clave_temporal"] == "vigente"
    falta = datetime.fromisoformat(visto["clave_vence_en"]) - datetime.now(UTC)
    assert timedelta(days=6, hours=23) < falta <= timedelta(days=7, minutes=1)
    assert not {"clave_temporal", "clave_vence_en"} & en_lista(vendedor).keys()
    ejecutar(
        administrador,
        "UPDATE acceso_temporal SET vence_en = now() WHERE persona_id = :p",
        p=persona,
    )
    assert en_lista(a.persona)["clave_temporal"] == "vencida"
    assert not {"clave_temporal", "clave_vence_en"} & api.ver(b, en_b).keys()


# Sumar


def test_sumar_a_alguien_sin_cuenta(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, administrador: Engine
) -> None:
    a, b = agencias
    correo = correo_nuevo()
    datos = api.valido(api.sumar(a, correo, perfil="colaborador"), "MiembroSumado", 201)
    miembro, acceso = datos["miembro"], datos["acceso"]
    assert (miembro["nombre"], miembro["perfil"], miembro["estado"]) == (
        "Nadia Inventada",
        "colaborador",
        "activa",
    )
    assert acceso["tipo"] == "clave_temporal"
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, acceso["clave"])
    # Entra, la cambia y recién ahí opera, solo en esta inmobiliaria.
    ruta = f"/agencias/{a.id}"
    assert api.pedir("GET", ruta, cuenta.sujeto).status_code == 403
    confirmar(cuentas, cuenta.sujeto)
    cambio = api.pedir("PUT", "/me/clave", cuenta.sujeto, json={"clave": PROPIA})
    assert cambio.status_code == 204
    assert api.pedir("GET", ruta, cuenta.sujeto).status_code == 200
    assert api.pedir("GET", f"/agencias/{b.id}", cuenta.sujeto).status_code == 404
    assert "clave_temporal" not in api.ver(a, miembro["id"])
    fila = leer(
        administrador,
        "SELECT x.actor_id, c.persona_id, c.codigo FROM actividad x JOIN comando c"
        " ON c.agencia_id = x.agencia_id AND c.id = x.comando_id"
        " WHERE x.agencia_id = :a AND x.tipo = 'miembro_sumado' AND x.recurso_id = :m",
        a=a.id,
        m=miembro["id"],
    )
    assert tuple(fila) == (a.membresia, a.persona, 201)


def test_sumar_a_quien_ya_tiene_cuenta(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, integrar: Integrar
) -> None:
    a, b = agencias
    correo, otro = correo_nuevo(), integrar(b, "encargado")
    sujeto = cuentas.existente(correo, verificado=True, sujeto=str(otro.persona))
    datos = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    assert datos["acceso"] == {"tipo": "cuenta_existente"}
    assert datos["miembro"]["persona_id"] == str(otro.persona)
    assert datos["miembro"]["nombre"] == "Persona"
    assert "clave_temporal" not in datos["miembro"]
    assert cuentas.es_la_actual(sujeto, PROPIA)
    assert cuentas.pedidos == []
    antes = api.ver(b, otro.membresia)
    assert (antes["perfil"], antes["estado"], antes["version"]) == ("encargado", "activa", 1)
    assert api.otra_clave(a, datos["miembro"]["id"]).status_code == 409


def test_una_cuenta_verificada_sin_persona_se_registra(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    correo = correo_nuevo()
    cuentas.existente(correo, verificado=True)
    datos = api.valido(api.sumar(agencias[0], correo), "MiembroSumado", 201)
    assert datos["acceso"] == {"tipo": "cuenta_existente"}
    assert datos["miembro"]["nombre"] == "Nadia Inventada"


def test_un_correo_sin_confirmar_no_se_vincula(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, administrador: Engine
) -> None:
    a, b = agencias
    ajeno, creado_por_b = correo_nuevo(), correo_nuevo()
    cuentas.existente(ajeno, verificado=False)
    clave = api.valido(api.sumar(b, creado_por_b), "MiembroSumado", 201)["acceso"]["clave"]
    antes = contar(administrador, "membresia", a.id)
    for correo in (ajeno, creado_por_b):
        assert api.sumar(a, correo).status_code == 422
    assert contar(administrador, "membresia", a.id) == antes
    cuenta = cuentas.buscar(creado_por_b)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, clave)


def test_quien_no_termino_su_primer_ingreso_no_se_suma_a_otra(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, administrador: Engine
) -> None:
    """El encargado de `b` conoce esa contraseña: podría entrar primero y quedarse con `a`."""
    a, b = agencias
    correo = correo_nuevo()
    sumado = api.valido(api.sumar(b, correo), "MiembroSumado", 201)
    clave, persona = sumado["acceso"]["clave"], sumado["miembro"]["persona_id"]
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    # Aunque la persona ya haya confirmado que el correo es suyo.
    cuentas.verificar(correo)
    antes = contar(administrador, "membresia", a.id)
    for estado in ("activa", "suspendida"):
        ejecutar(
            administrador,
            "UPDATE membresia SET estado = :e WHERE persona_id = :p",
            e=estado,
            p=persona,
        )
        assert api.sumar(a, correo).status_code == 422
    assert contar(administrador, "membresia", a.id) == antes
    assert cuentas.es_la_actual(cuenta.sujeto, clave)


@pytest.mark.parametrize("vencida", [False, True])
@pytest.mark.parametrize("a_la_misma", [False, True])
def test_quien_salio_sin_ingresar_recibe_otra_clave(
    vencida: bool,
    a_la_misma: bool,
    api: Api,
    agencias: DosAgencias,
    cuentas: Cuentas,
    administrador: Engine,
) -> None:
    a, b = agencias
    correo = correo_nuevo()
    sumado = api.valido(api.sumar(b, correo), "MiembroSumado", 201)
    miembro, anterior = sumado["miembro"], sumado["acceso"]["clave"]
    api.valido(api.cambiar(b, miembro["id"], "revocar"), "Miembro")
    if vencida:
        ejecutar(
            administrador,
            "UPDATE acceso_temporal SET vence_en = now() WHERE persona_id = :p",
            p=miembro["persona_id"],
        )
    destino = b if a_la_misma else a
    nuevo = api.valido(api.sumar(destino, correo), "MiembroSumado", 201)
    assert nuevo["miembro"]["persona_id"] == miembro["persona_id"]
    assert nuevo["miembro"]["clave_temporal"] == "vigente"
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    # Lo que conocía la primera deja de servir, y ya no puede emitir otra.
    assert not cuentas.es_la_actual(cuenta.sujeto, anterior)
    assert cuentas.es_la_actual(cuenta.sujeto, nuevo["acceso"]["clave"])
    assert api.otra_clave(b, miembro["id"]).status_code == 409


def test_quien_salio_vuelve_a_la_misma_sin_confirmar_el_correo(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, integrar: Integrar
) -> None:
    a, b = agencias
    salio, correo = integrar(a, "vendedor", "revocada"), correo_nuevo()
    sujeto = cuentas.existente(correo, verificado=False, sujeto=str(salio.persona))
    # Otra inmobiliaria no lo conoce: ahí sí hace falta.
    assert api.sumar(b, correo).status_code == 422
    datos = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    assert datos["acceso"] == {"tipo": "cuenta_existente"}
    assert cuentas.es_la_actual(sujeto, PROPIA)


def test_no_se_le_emite_otra_a_quien_administra(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, administrador: Engine
) -> None:
    a, b = agencias
    correo = correo_nuevo()
    sumado = api.valido(api.sumar(b, correo), "MiembroSumado", 201)
    persona = sumado["miembro"]["persona_id"]
    api.valido(api.cambiar(b, sumado["miembro"]["id"], "revocar"), "Miembro")
    ejecutar(administrador, "INSERT INTO administrador VALUES (:p)", p=persona)
    assert api.sumar(a, correo).status_code == 422
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, sumado["acceso"]["clave"])


@pytest.mark.parametrize("estado", ["pendiente", "activa", "suspendida"])
def test_quien_ya_esta_no_se_suma_de_nuevo(
    estado: str,
    api: Api,
    agencias: DosAgencias,
    cuentas: Cuentas,
    integrar: Integrar,
) -> None:
    a, _ = agencias
    esta = integrar(a, "vendedor", estado)
    # También si nunca confirmó el correo.
    for verificado in (True, False):
        correo = correo_nuevo()
        cuentas.existente(correo, verificado=verificado, sujeto=str(esta.persona))
        assert api.sumar(a, correo, perfil="encargado").status_code == 409
    assert cuentas.pedidos == []
    actual = api.ver(a, esta.membresia)
    assert (actual["perfil"], actual["estado"], actual["version"]) == ("vendedor", estado, 1)


def test_quien_fue_revocado_se_suma_de_nuevo(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, integrar: Integrar
) -> None:
    a, _ = agencias
    salio = integrar(a, "vendedor", "revocada")
    correo = correo_nuevo()
    cuentas.existente(correo, verificado=True, sujeto=str(salio.persona))
    datos = api.valido(api.sumar(a, correo), "MiembroSumado", 201)["miembro"]
    assert datos["persona_id"] == str(salio.persona)
    assert datos["id"] != str(salio.membresia)
    assert api.ver(a, salio.membresia)["estado"] == "revocada"


@pytest.mark.parametrize(
    ("cambio", "campo"),
    [
        ({"nombre": " "}, "nombre"),
        ({"correo": "x"}, "correo"),
        ({"perfil": "dueno"}, "perfil"),
        ({"clave": PROPIA}, "clave"),
    ],
)
def test_un_alta_invalida_no_llega_a_clerk(
    cambio: dict[str, str], campo: str, api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    a, _ = agencias
    cuerpo = {"nombre": "Nadia", "correo": correo_nuevo(), "perfil": "vendedor"} | cambio
    respuesta = api.pedir("POST", f"/agencias/{a.id}/miembros", a.persona, json=cuerpo)
    assert (respuesta.status_code, respuesta.json()["campos"]) == (400, [campo])
    assert cuentas.pedidos == []


def test_repetir_el_alta_no_repite_nada(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, administrador: Engine
) -> None:
    a, b = agencias
    correo, clave = correo_nuevo(), uuid4()
    primera = api.valido(api.sumar(a, correo, clave=clave), "MiembroSumado", 201)
    antes = contar(administrador, "membresia", a.id)
    segunda = api.valido(api.sumar(a, correo, clave=clave), "MiembroSumado", 201)
    assert segunda == {"miembro": primera["miembro"], "acceso": {"tipo": "ya_entregada"}}
    assert contar(administrador, "membresia", a.id) == antes
    assert cuentas.pedidos == ["crear"]
    assert api.sumar(a, correo_nuevo(), clave=clave).status_code == 409
    # La clave de operación es de cada persona en cada agencia.
    api.valido(api.sumar(b, correo_nuevo(), clave=clave), "MiembroSumado", 201)


def test_dos_altas_iguales_a_la_vez_entregan_una_sola_clave_que_sirve(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    a, _ = agencias
    correo, clave = correo_nuevo(), uuid4()
    respuestas = a_la_vez(*[lambda: api.sumar(a, correo, clave=clave)] * 2)
    accesos = [api.valido(r, "MiembroSumado", 201)["acceso"] for r in respuestas]
    assert sorted(acceso["tipo"] for acceso in accesos) == ["clave_temporal", "ya_entregada"]
    entregada = next(acceso["clave"] for acceso in accesos if "clave" in acceso)
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, entregada)


def test_si_clerk_falla_no_queda_nada_y_se_puede_repetir(
    api: Api,
    agencias: DosAgencias,
    cuentas: Cuentas,
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    a, _ = agencias
    correo, clave = correo_nuevo(), uuid4()
    antes = [contar(administrador, tabla, a.id) for tabla in ("membresia", "comando")]

    def fallar(**_: object) -> str:
        raise CuentasNoDisponibles

    with monkeypatch.context() as falla:
        falla.setattr(cuentas, "crear", fallar)
        assert api.sumar(a, correo, clave=clave).status_code == 503
    assert [contar(administrador, tabla, a.id) for tabla in ("membresia", "comando")] == antes
    datos = api.valido(api.sumar(a, correo, clave=clave), "MiembroSumado", 201)
    assert datos["acceso"]["tipo"] == "clave_temporal"


def test_un_alta_cortada_despues_de_clerk_se_retoma(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, monkeypatch: pytest.MonkeyPatch
) -> None:
    a, _ = agencias
    correo, clave = correo_nuevo(), uuid4()

    def cortar(*_: object, **__: object) -> None:
        raise RuntimeError

    with monkeypatch.context() as falla:
        falla.setattr(rutas, "emitir", cortar)
        assert api.sumar(a, correo, clave=clave).status_code == 500
    datos = api.valido(api.sumar(a, correo, clave=clave), "MiembroSumado", 201)
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, datos["acceso"]["clave"])


def test_clerk_se_llama_sin_transacciones_abiertas(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, grupos: Grupos, administrador: Engine
) -> None:
    a, _ = agencias
    abiertas: list[int] = []

    def anotar(accion: Callable[..., Any]) -> Callable[..., Any]:
        def envuelta(*args: object, **datos: object) -> object:
            motores = (grupos.lectura.motor, grupos.escritura.motor)
            abiertas.append(sum(m.pool.checkedout() for m in motores))  # type: ignore[attr-defined]
            return accion(*args, **datos)

        return envuelta

    for nombre in ("buscar", "crear", "cambiar_clave"):
        setattr(cuentas, nombre, anotar(getattr(cuentas, nombre)))
    sumado = api.valido(api.sumar(a, correo_nuevo()), "MiembroSumado", 201)
    api.valido(api.otra_clave(a, sumado["miembro"]["id"]), "Acceso")
    assert len(abiertas) >= 4
    assert set(abiertas) == {0}


def test_si_lo_quitan_mientras_responde_clerk_no_suma_a_nadie(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, integrar: Integrar, administrador: Engine
) -> None:
    a, _ = agencias
    otro = integrar(a, "encargado")
    original = cuentas.crear

    def crear(*, correo: str, clave: str, alta: UUID) -> str:
        assert api.cambiar(a, otro.membresia, "revocar").status_code == 200
        return original(correo=correo, clave=clave, alta=alta)

    cuentas.crear = crear  # type: ignore[method-assign]
    antes = contar(administrador, "membresia", a.id)
    assert api.sumar(a, correo_nuevo(), quien=otro.persona).status_code == 403
    assert contar(administrador, "membresia", a.id) == antes


# Reemplazo de la contraseña


def test_reemplazar_la_perdida(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, administrador: Engine
) -> None:
    a, _ = agencias
    correo, clave = correo_nuevo(), uuid4()
    datos = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    miembro, vieja = datos["miembro"], datos["acceso"]["clave"]
    ejecutar(
        administrador,
        "UPDATE acceso_temporal SET vence_en = now() WHERE persona_id = :p",
        p=miembro["persona_id"],
    )
    nueva = api.valido(api.otra_clave(a, miembro["id"], clave=clave), "Acceso")
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert not cuentas.es_la_actual(cuenta.sujeto, vieja)
    assert cuentas.es_la_actual(cuenta.sujeto, nueva["clave"])
    assert api.ver(a, miembro["id"])["clave_temporal"] == "vigente"
    # Un reintento no la muestra ni la cambia.
    repetida = api.valido(api.otra_clave(a, miembro["id"], clave=clave), "Acceso")
    assert repetida == {"tipo": "ya_entregada"}
    assert cuentas.es_la_actual(cuenta.sujeto, nueva["clave"])


def test_no_se_reemplaza_la_propia_la_ajena_ni_la_de_quien_salio(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, integrar: Integrar
) -> None:
    a, b = agencias
    correo = correo_nuevo()
    datos = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    miembro, clave = datos["miembro"], datos["acceso"]["clave"]
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    # La emitió A: B no puede, aunque también sea de su equipo.
    en_b = integrar(b, "vendedor", persona=UUID(miembro["persona_id"])).membresia
    assert api.otra_clave(b, en_b).status_code == 409
    assert cuentas.es_la_actual(cuenta.sujeto, clave)
    # Ya no es de A.
    assert api.cambiar(a, miembro["id"], "revocar").status_code == 200
    assert api.otra_clave(a, miembro["id"]).status_code == 409
    assert cuentas.es_la_actual(cuenta.sujeto, clave)
    # El encargado eligió la suya.
    assert api.otra_clave(a, a.membresia).status_code == 409
    assert "cambiar_clave" not in cuentas.pedidos


def test_si_clerk_falla_el_reemplazo_se_puede_repetir(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, monkeypatch: pytest.MonkeyPatch
) -> None:
    a, _ = agencias
    correo, clave = correo_nuevo(), uuid4()
    datos = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    miembro = datos["miembro"]["id"]
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None

    def fallar(*_: object) -> None:
        raise CuentasNoDisponibles

    with monkeypatch.context() as falla:
        falla.setattr(cuentas, "cambiar_clave", fallar)
        assert api.otra_clave(a, miembro, clave=clave).status_code == 503
    assert cuentas.es_la_actual(cuenta.sujeto, datos["acceso"]["clave"])
    nueva = api.valido(api.otra_clave(a, miembro, clave=clave), "Acceso")
    assert cuentas.es_la_actual(cuenta.sujeto, nueva["clave"])


def test_dos_reemplazos_iguales_a_la_vez_entregan_una_sola_clave_que_sirve(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    a, _ = agencias
    correo, clave = correo_nuevo(), uuid4()
    miembro = api.valido(api.sumar(a, correo), "MiembroSumado", 201)["miembro"]["id"]
    respuestas = a_la_vez(*[lambda: api.otra_clave(a, miembro, clave=clave)] * 2)
    accesos = [api.valido(r, "Acceso") for r in respuestas]
    assert sorted(acceso["tipo"] for acceso in accesos) == ["clave_temporal", "ya_entregada"]
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    entregada = next(acceso["clave"] for acceso in accesos if "clave" in acceso)
    assert cuentas.es_la_actual(cuenta.sujeto, entregada)


# Cambios de perfil y vigencia

ADMITIDAS = {
    ("activar", "pendiente"): "activa",
    ("activar", "suspendida"): "activa",
    ("suspender", "activa"): "suspendida",
    ("revocar", "pendiente"): "revocada",
    ("revocar", "activa"): "revocada",
    ("revocar", "suspendida"): "revocada",
    ("perfil", "activa"): "activa",
}


@pytest.mark.parametrize("accion", ["activar", "suspender", "revocar", "perfil"])
@pytest.mark.parametrize("estado", ["pendiente", "activa", "suspendida", "revocada"])
def test_que_cambios_se_admiten(
    accion: str,
    estado: str,
    api: Api,
    agencias: DosAgencias,
    integrar: Integrar,
    administrador: Engine,
) -> None:
    a, _ = agencias
    miembro = integrar(a, "vendedor", estado).membresia
    perfil = "colaborador" if accion == "perfil" else None
    respuesta = api.cambiar(a, miembro, accion, perfil=perfil)
    actual = api.ver(a, miembro)
    if (accion, estado) not in ADMITIDAS:
        assert respuesta.status_code == 409
        assert (actual["perfil"], actual["estado"], actual["version"]) == ("vendedor", estado, 1)
        return
    assert api.valido(respuesta, "Miembro") == actual
    assert (actual["estado"], actual["version"]) == (ADMITIDAS[accion, estado], 2)
    assert actual["perfil"] == (perfil or "vendedor")
    consulta = "SELECT cambio_por, motivo, cambio_en > creado_en AS despues FROM membresia"
    fila = leer(administrador, f"{consulta} WHERE id = :m", m=miembro)
    assert tuple(fila) == (a.persona, MOTIVO, True)


@pytest.mark.parametrize(
    ("cuerpo", "campo"),
    [
        ({"accion": "suspender"}, "motivo"),
        ({"accion": "suspender", "motivo": "   "}, "motivo"),
        ({"accion": "borrar", "motivo": MOTIVO}, "accion"),
        ({"accion": "perfil", "motivo": MOTIVO}, "perfil"),
        ({"accion": "suspender", "motivo": MOTIVO, "perfil": "vendedor"}, "perfil"),
        ({"accion": "suspender", "motivo": MOTIVO, "perfil": None}, "perfil"),
        ({"accion": "suspender", "motivo": MOTIVO, "estado": "activa"}, "estado"),
    ],
)
def test_un_cambio_mal_armado_se_rechaza(
    cuerpo: dict[str, object],
    campo: str,
    api: Api,
    agencias: DosAgencias,
    integrar: Integrar,
) -> None:
    a, _ = agencias
    miembro = integrar(a, "vendedor").membresia
    ruta = f"/agencias/{a.id}/miembros/{miembro}/cambios"
    respuesta = api.pedir("POST", ruta, a.persona, json=cuerpo, version=1)
    assert (respuesta.status_code, respuesta.json()["campos"]) == (400, [campo])
    assert not validador(api.contrato, "CambiarMiembro").is_valid(cuerpo)
    assert api.ver(a, miembro)["version"] == 1


def test_un_cambio_pide_la_version_vigente_y_se_puede_repetir(
    api: Api, agencias: DosAgencias, integrar: Integrar, administrador: Engine
) -> None:
    a, _ = agencias
    miembro, clave = integrar(a, "vendedor").membresia, uuid4()
    antes = contar(administrador, "actividad", a.id)
    for _ in range(2):
        datos = api.valido(api.cambiar(a, miembro, "suspender", clave=clave), "Miembro")
        assert (datos["estado"], datos["version"]) == ("suspendida", 2)
    assert contar(administrador, "actividad", a.id) == antes + 1
    assert api.cambiar(a, miembro, "activar", version=1).status_code == 409
    assert api.cambiar(a, miembro, "activar", version=2, clave=clave).status_code == 409
    assert api.cambiar(a, miembro, "activar", version=2).status_code == 200
    # El reintento tardío devuelve cómo está ahora, sin volver a suspender.
    tarde = api.valido(api.cambiar(a, miembro, "suspender", clave=clave), "Miembro")
    assert (tarde["estado"], tarde["version"]) == ("activa", 3)


@pytest.mark.parametrize(
    ("accion", "perfil", "despues"),
    [
        ("suspender", None, 404),
        ("revocar", None, 404),
        ("perfil", "colaborador", 403),
    ],
)
def test_el_cambio_rige_en_el_pedido_siguiente(
    accion: str,
    perfil: str | None,
    despues: int,
    api: Api,
    agencias: DosAgencias,
    integrar: Integrar,
) -> None:
    a, b = agencias
    alguien = integrar(a, "vendedor")
    integrar(b, "vendedor", persona=alguien.persona)
    ruta = f"/agencias/{a.id}/miembros"
    assert api.pedir("GET", ruta, alguien.persona).status_code == 200
    assert api.cambiar(a, alguien.membresia, accion, perfil=perfil).status_code == 200
    assert api.pedir("GET", ruta, alguien.persona).status_code == despues
    # En la otra inmobiliaria sigue igual.
    assert api.pedir("GET", f"/agencias/{b.id}/miembros", alguien.persona).status_code == 200


# Último encargado

QUITAR = [("suspender", None), ("revocar", None), ("perfil", "vendedor")]


@pytest.mark.parametrize(("accion", "perfil"), QUITAR)
def test_no_se_quita_al_ultimo_encargado(
    accion: str,
    perfil: str | None,
    api: Api,
    agencias: DosAgencias,
    integrar: Integrar,
    administrador: Engine,
) -> None:
    a, _ = agencias
    # No cuentan los que no pueden operar, ni los de la otra.
    for estado in ("pendiente", "suspendida", "revocada"):
        integrar(a, "encargado", estado)
    integrar(a, "vendedor")
    antes = contar(administrador, "comando", a.id)
    assert api.cambiar(a, a.membresia, accion, perfil=perfil).status_code == 422
    assert api.ver(a, a.membresia)["version"] == 1
    assert contar(administrador, "comando", a.id) == antes
    # Con otro activo, sí.
    integrar(a, "encargado")
    assert api.cambiar(a, a.membresia, accion, perfil=perfil).status_code == 200


@pytest.mark.parametrize(("accion", "perfil"), QUITAR)
def test_dos_encargados_se_quitan_a_la_vez(
    accion: str,
    perfil: str | None,
    api: Api,
    agencias: DosAgencias,
    integrar: Integrar,
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Los dos ya pasaron el control de permisos cuando se disputan la agencia."""
    a, _ = agencias
    otro = integrar(a, "encargado")
    juntos, original = Barrier(2), modulo_equipo.tomar_agencia

    def tomar(*datos: Any) -> int:  # noqa: ANN401
        juntos.wait(timeout=10)
        return original(*datos)

    monkeypatch.setattr(modulo_equipo, "tomar_agencia", tomar)
    respuestas = a_la_vez(
        lambda: api.cambiar(a, otro.membresia, accion, perfil=perfil),
        lambda: api.cambiar(a, a.membresia, accion, quien=otro.persona, perfil=perfil),
    )
    assert sorted(r.status_code for r in respuestas) == [200, 422]
    activos = leer(
        administrador,
        "SELECT count(*) AS total FROM membresia WHERE agencia_id = :a"
        " AND perfil = 'encargado' AND estado = 'activa'",
        a=a.id,
    )
    assert activos.total == 1


def test_quien_dejo_de_ser_encargado_no_termina_su_cambio(
    api: Api,
    agencias: DosAgencias,
    integrar: Integrar,
    administrador: Engine,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Lo quitan después del control de permisos y antes de tomar la agencia."""
    a, _ = agencias
    otro, vendedor = integrar(a, "encargado"), integrar(a, "vendedor")
    original = modulo_equipo.tomar_agencia

    def tomar(*datos: Any) -> int:  # noqa: ANN401
        ejecutar(
            administrador,
            "UPDATE membresia SET estado = 'revocada' WHERE id = :m",
            m=otro.membresia,
        )
        return original(*datos)

    monkeypatch.setattr(modulo_equipo, "tomar_agencia", tomar)
    respuesta = api.cambiar(a, vendedor.membresia, "revocar", quien=otro.persona)
    assert respuesta.status_code == 403
    assert api.ver(a, vendedor.membresia)["estado"] == "activa"


# Datos reservados


def test_la_clave_y_los_datos_personales_no_quedan_en_ningun_lado(
    api: Api,
    agencias: DosAgencias,
    administrador: Engine,
    capfd: pytest.CaptureFixture[str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    caplog.set_level("DEBUG")
    a, _ = agencias
    correo, nombre = correo_nuevo(), "Nombre Muy Reservado"
    alta = api.valido(api.sumar(a, correo, nombre=nombre), "MiembroSumado", 201)
    miembro = alta["miembro"]["id"]
    otra = api.valido(api.otra_clave(a, miembro), "Acceso")
    claves = {alta["acceso"]["clave"], otra["clave"]}
    respuestas = [
        api.pedir("GET", f"/agencias/{a.id}/miembros", a.persona),
        api.pedir("GET", f"/agencias/{a.id}/miembros/{miembro}", a.persona),
        api.sumar(a, correo),
        api.pedir("PUT", f"/agencias/{a.id}", a.persona, json=DATOS, version=1),
        api.pedir("PUT", f"/agencias/{a.id}", a.persona, json=DATOS | {"correo": "x"}, version=2),
        api.cambiar(a, miembro, "suspender"),
        api.cambiar(a, miembro, "suspender", motivo="  "),
    ]
    assert [r.status_code for r in respuestas] == [200, 200, 409, 200, 400, 200, 400]
    assert not [clave for clave in claves for r in respuestas if clave in r.text]
    salida = "".join(capfd.readouterr()) + caplog.text
    assert "Pedido atendido" in salida
    reservados = {*claves, correo, nombre, DATOS["correo"], DATOS["whatsapp"], MOTIVO}
    assert not [dato for dato in reservados if dato in salida]
    # Tampoco en la base.
    with administrador.connect() as conexion:
        for tabla in ("persona", "membresia", "acceso_temporal", "comando", "actividad"):
            filas = conexion.execute(text(f"SELECT t::text FROM {tabla} t")).scalars()  # noqa: S608
            assert not [f for f in filas if any(clave in f for clave in claves)]


# Ataques de la revisión de seguridad de C-14


def confirmar(cuentas: Cuentas, sujeto: str) -> None:
    """La persona pone el código que le llegó por correo."""
    cuentas.sin_confirmar.discard(sujeto)


def elegir(api: Api, cabeceras: dict[str, str], clave: str) -> int:
    pedido = {"clave": clave}
    respuesta = api.cliente.put("/api/v1/me/clave", json=pedido, headers=cabeceras)
    return respuesta.status_code


def sumar_y_quitar(api: Api, a: Agencia, cuentas: Cuentas) -> tuple[str, str]:
    """La inmobiliaria `a` conoce la contraseña de alguien que ya no está en ella."""
    correo = correo_nuevo()
    sumado = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    api.valido(api.cambiar(a, sumado["miembro"]["id"], "revocar"), "Miembro")
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    return correo, cuenta.sujeto


def test_una_sesion_anterior_al_alta_no_elige_la_clave(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    a, b = agencias
    correo, sujeto = sumar_y_quitar(api, a, cuentas)
    # Quien la conocía ingresó antes. Clerk cierra la sesión, pero el token dura hasta vencer.
    viejo = api.firmante.cabeceras(sujeto, iat=int(time()) - 20)
    clave = api.valido(api.sumar(b, correo), "MiembroSumado", 201)["acceso"]["clave"]
    assert elegir(api, viejo, "la elige quien no debe") == 401
    assert cuentas.es_la_actual(sujeto, clave)
    ruta = f"/api/v1/agencias/{b.id}/miembros"
    assert api.cliente.get(ruta, headers=viejo).status_code == 403
    # La persona, con la que recibió y el código del correo, sí puede.
    confirmar(cuentas, sujeto)
    assert elegir(api, api.firmante.cabeceras(sujeto), PROPIA) == 204


def test_un_cambio_en_curso_no_se_mete_en_otra_alta(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Mientras Clerk atiende el alta de `b`, quien conocía la anterior manda su cambio."""
    a, b = agencias
    correo, sujeto = sumar_y_quitar(api, a, cuentas)
    viejo = api.firmante.cabeceras(sujeto, iat=int(time()) - 20)
    original = cuentas.cambiar_clave
    intentos: list[Future[int]] = []

    with ThreadPoolExecutor(1) as hilos:

        def cruzar(quien: str, clave: str) -> None:
            if not intentos:
                intentos.append(hilos.submit(elegir, api, viejo, "la elige quien no debe"))
                sleep(0.5)
            original(quien, clave)

        monkeypatch.setattr(cuentas, "cambiar_clave", cruzar)
        clave = api.valido(api.sumar(b, correo), "MiembroSumado", 201)["acceso"]["clave"]
        assert intentos[0].result(timeout=20) == 401
    assert cuentas.es_la_actual(sujeto, clave)


def test_no_se_termina_el_ingreso_si_dejaron_otra_entrada(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, monkeypatch: pytest.MonkeyPatch
) -> None:
    a, _ = agencias
    correo = correo_nuevo()
    api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    cabeceras = api.firmante.cabeceras(cuenta.sujeto)
    confirmar(cuentas, cuenta.sujeto)
    with monkeypatch.context() as agregado:
        agregado.setattr(cuentas, "tiene_otros_medios", lambda _: True)
        assert elegir(api, cabeceras, PROPIA) == 422
    assert api.cliente.get("/api/v1/me", headers=cabeceras).json()["clave_temporal"] == "vigente"


def test_quien_salio_no_vuelve_con_el_correo_de_otro(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, integrar: Integrar
) -> None:
    a, _ = agencias
    salio, correo = integrar(a, "vendedor", "revocada"), correo_nuevo()
    cuentas.existente(correo, verificado=False, sujeto=str(salio.persona))
    cuentas.agregado(correo)
    assert api.sumar(a, correo, perfil="encargado").status_code == 422
    ruta = f"/agencias/{a.id}/miembros"
    assert api.pedir("GET", ruta, salio.persona).status_code == 404


def test_quien_dejo_de_ser_encargado_no_recibe_la_clave(
    api: Api,
    agencias: DosAgencias,
    cuentas: Cuentas,
    integrar: Integrar,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    a, _ = agencias
    otro = integrar(a, "encargado")
    miembro = api.valido(api.sumar(a, correo_nuevo()), "MiembroSumado", 201)["miembro"]["id"]
    original = cuentas.cambiar_clave

    def quitar(sujeto: str, clave: str) -> None:
        api.valido(api.cambiar(a, otro.membresia, "revocar"), "Miembro")
        original(sujeto, clave)

    monkeypatch.setattr(cuentas, "cambiar_clave", quitar)
    respuesta = api.otra_clave(a, miembro, quien=otro.persona)
    assert respuesta.status_code == 403
    assert "clave_temporal" not in respuesta.text


def test_el_caracter_nulo_se_rechaza_antes_de_llegar_a_clerk(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    a, _ = agencias
    assert api.sumar(a, correo_nuevo(), nombre="Nadia\0").status_code == 400
    assert cuentas.pedidos == []
    datos = DATOS | {"nombre": "Campos\0"}
    ruta = f"/agencias/{a.id}"
    assert api.pedir("PUT", ruta, a.persona, json=datos, version=1).status_code == 400


def test_muchas_altas_a_la_vez_no_ocupan_toda_la_api(
    api: Api, agencias: DosAgencias, cuentas: Cuentas, monkeypatch: pytest.MonkeyPatch
) -> None:
    a, b = agencias
    original, seguir = cuentas.buscar, Event()

    def lenta(correo: str) -> Cuenta | None:
        seguir.wait(timeout=10)
        return original(correo)

    monkeypatch.setattr(cuentas, "buscar", lenta)
    with ThreadPoolExecutor(12) as hilos:
        altas = [hilos.submit(api.sumar, a, correo_nuevo()) for _ in range(12)]
        # Las que no entran se rechazan en el momento, sin esperar a Clerk.
        rechazadas = _primeras(altas, 12 - PEDIDOS_EN_TURNO)
        assert set(rechazadas) == {429}
        inicio = monotonic()
        assert api.pedir("GET", f"/agencias/{b.id}", b.persona).status_code == 200
        assert monotonic() - inicio < 2
        seguir.set()
        assert sorted(f.result().status_code for f in altas) == [201] * 4 + [429] * 8


def _primeras(altas: list[Future[Response]], cuantas: int) -> list[int]:
    return [f.result().status_code for f in islice(as_completed(altas, timeout=8), cuantas)]


def test_quien_confirmo_su_correo_no_recibe_otra_temporal(
    api: Api, agencias: DosAgencias, cuentas: Cuentas
) -> None:
    """Salió de `a` con el correo confirmado y el ingreso sin terminar; la suma `b`."""
    a, b = agencias
    correo = correo_nuevo()
    sumado = api.valido(api.sumar(a, correo), "MiembroSumado", 201)
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    confirmar(cuentas, cuenta.sujeto)
    api.valido(api.cambiar(a, sumado["miembro"]["id"], "revocar"), "Miembro")
    nuevo = api.valido(api.sumar(b, correo), "MiembroSumado", 201)["acceso"]
    assert nuevo == {"tipo": "cuenta_existente"}
    # La que conocía `a` deja de servir: la persona recupera la suya por correo.
    assert not cuentas.es_la_actual(cuenta.sujeto, sumado["acceso"]["clave"])
