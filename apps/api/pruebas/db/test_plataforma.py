"""Solicitudes, altas y estado de inmobiliarias, con la API y la base reales."""

import json
import logging
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from threading import Barrier
from typing import Annotated, Any
from uuid import UUID, uuid4

import pytest
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from sqlalchemy import Engine, text
from sqlalchemy.exc import DBAPIError, OperationalError

from comparacion import validador
from ensayo import Agencia, DosAgencias
from firma import EMISOR, Firmante
from inmorural_api.auth import rutas as rutas_de_sesion
from inmorural_api.auth.cuentas import Cuenta, CuentasDeEnsayo, CuentasNoDisponibles
from inmorural_api.auth.dependencias import exigir
from inmorural_api.db import comandos
from inmorural_api.db.grupos import Grupos
from inmorural_api.errores import instalar_errores
from inmorural_api.plataforma import altas, rutas
from inmorural_api.telemetria import TrazarPedidos
from inmorural_comun import telemetria

pytestmark = pytest.mark.integracion

PROVINCIA, LOCALIDAD = "14", "14014010000"
PROPIA = "una frase larga y propia"
Datos = dict[str, Any]


@pytest.fixture(autouse=True)
def localidades(monkeypatch: pytest.MonkeyPatch) -> None:
    """La copia de Georef tiene sus propias pruebas."""
    monkeypatch.setattr(rutas, "existe", lambda p, loc: (p, loc) == (PROVINCIA, LOCALIDAD))


@pytest.fixture
def cuentas() -> CuentasDeEnsayo:
    return CuentasDeEnsayo()


@pytest.fixture
def app(grupos: Grupos, firmante: Firmante, cuentas: CuentasDeEnsayo) -> FastAPI:
    app = FastAPI()
    instalar_errores(app)
    app.add_middleware(TrazarPedidos)
    app.include_router(rutas_de_sesion.router, prefix="/api/v1")
    app.include_router(rutas.router, prefix="/api/v1")

    @app.get("/privada/{agenciaId}")
    def privada(_: Annotated[object, Depends(exigir("E02_05"))]) -> str:
        return "pasó"

    app.state.grupos, app.state.clerk, app.state.cuentas = grupos, firmante.configuracion(), cuentas
    return app


@pytest.fixture
def cliente(app: FastAPI) -> Iterator[TestClient]:
    yield TestClient(app)


def nuevo_administrador(motor: Engine) -> UUID:
    persona = uuid4()
    with motor.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO persona (id, emisor, sujeto, nombre)"
                " VALUES (:p, :e, CAST(:p AS text), 'Ana Plataforma')"
            ),
            {"p": persona, "e": EMISOR},
        )
        conexion.execute(text("INSERT INTO administrador VALUES (:p)"), {"p": persona})
    return persona


@dataclass(frozen=True)
class Plataforma:
    """Quien administra, con sus pedidos y lo que quedó en la base."""

    cliente: TestClient
    firmante: Firmante
    motor: Engine
    contrato: Datos
    id: UUID

    def pedir(
        self,
        metodo: str,
        ruta: str,
        cuerpo: Datos | None = None,
        *,
        clave: UUID | None = None,
        version: int | None = None,
        estado: int = 200,
        esquema: str = "Fallo",
        por: UUID | None = None,
    ) -> Datos:
        cabeceras = self.firmante.cabeceras(str(por or self.id))
        if metodo != "GET":
            cabeceras["Idempotency-Key"] = str(clave or uuid4())
        if version is not None:
            cabeceras["X-Version-Esperada"] = str(version)
        respuesta = self.cliente.request(metodo, f"/api/v1{ruta}", json=cuerpo, headers=cabeceras)
        assert respuesta.status_code == estado, respuesta.text
        datos: Datos = respuesta.json()
        validador(self.contrato, esquema).validate(datos)
        if estado < 300:
            assert respuesta.headers["cache-control"] == "no-store"
        return datos

    def registrar(
        self,
        cuerpo: Datos,
        *,
        clave: UUID | None = None,
        estado: int = 201,
        por: UUID | None = None,
    ) -> Datos:
        esquema = "AltaRealizada" if estado == 201 else "Fallo"
        return self.pedir(
            "POST", "/agencias", cuerpo, clave=clave, estado=estado, esquema=esquema, por=por
        )

    def resolver(
        self,
        id_: object,
        cuerpo: Datos,
        *,
        version: int = 1,
        clave: UUID | None = None,
        estado: int = 200,
        por: UUID | None = None,
    ) -> Datos:
        return self.pedir(
            "POST",
            f"/solicitudes/{id_}/resolucion",
            cuerpo,
            version=version,
            clave=clave,
            estado=estado,
            esquema="SolicitudResuelta" if estado == 200 else "Fallo",
            por=por,
        )

    def cambiar(
        self,
        agencia: object,
        nuevo: str,
        *,
        version: int = 1,
        clave: UUID | None = None,
        estado: int = 200,
    ) -> Datos:
        return self.pedir(
            "PUT",
            f"/agencias/{agencia}/estado",
            {"estado": nuevo, "motivo": f"Motivo de {nuevo}"},
            version=version,
            clave=clave,
            estado=estado,
            esquema="EstadoPlataforma" if estado == 200 else "Fallo",
        )

    def reemplazar(self, agencia: object, *, clave: UUID | None = None, estado: int = 200) -> Datos:
        return self.pedir(
            "POST",
            f"/agencias/{agencia}/clave-inicial",
            clave=clave,
            estado=estado,
            esquema="Acceso" if estado == 200 else "Fallo",
        )

    def agencia(self, id_: object) -> Datos:
        return next(
            a for a in self.todas("/agencias", "PaginaAgenciaAdministrada") if a["id"] == id_
        )

    def solicitud(self, correo: str) -> Datos:
        (hallada,) = (
            s
            for s in self.todas("/solicitudes", "PaginaSolicitud")
            if s["encargado"]["correo"] == correo
        )
        return hallada

    def todas(self, ruta: str, esquema: str, limite: int = 100, filtro: str = "") -> list[Datos]:
        items: list[Datos] = []
        cursor = ""
        while True:
            pagina = self.pedir("GET", f"{ruta}?limite={limite}{filtro}{cursor}", esquema=esquema)
            assert len(pagina["items"]) <= limite
            items += pagina["items"]
            if "siguiente" not in pagina:
                return items
            cursor = f"&cursor={pagina['siguiente']}"

    def contar(self) -> dict[str, int]:
        tablas = ("agencia", "persona", "membresia", "acceso_temporal", "solicitud_alta", "comando")
        with self.motor.connect() as conexion:
            return {
                t: conexion.scalar(text(f"SELECT count(*) FROM {t}")) or 0  # noqa: S608
                for t in (*tablas, "actividad")
            }

    def consultar(self, orden: str, **valores: object) -> Any:  # noqa: ANN401
        with self.motor.connect() as conexion:
            return conexion.scalar(text(orden), valores)


@pytest.fixture
def plataforma(
    cliente: TestClient, firmante: Firmante, administrador: Engine, contrato: Datos
) -> Plataforma:
    return Plataforma(
        cliente, firmante, administrador, contrato, nuevo_administrador(administrador)
    )


def pedido(**cambios: object) -> Datos:
    unico = uuid4().hex
    datos: Datos = {
        "nombre": "Campos del Valle",
        "slug": f"valle-{unico[:12]}",
        "provincia_id": PROVINCIA,
        "localidad_id": LOCALIDAD,
        "whatsapp": "351 555 0110",
        "correo": "consultas@example.com",
        "encargado": {"nombre": "Diego Sosa", "correo": f"{unico}@example.com"},
    } | cambios
    return {k: v for k, v in datos.items() if v is not ...}


def alta(**cambios: object) -> Datos:
    return pedido(**{"id": str(uuid4()), "direccion": "Calle 1", **cambios})


def enviar(plataforma: Plataforma, datos: Datos, estado: int = 202) -> Datos:
    """Sin sesión: es pública."""
    respuesta = plataforma.cliente.post("/api/v1/solicitudes", json=datos)
    assert respuesta.status_code == estado, respuesta.text
    esquema = "SolicitudRecibida" if estado == 202 else "Fallo"
    validador(plataforma.contrato, esquema).validate(respuesta.json())
    if estado == 202:
        assert respuesta.headers["cache-control"] == "no-store"
    recibida: Datos = respuesta.json()
    return recibida


def solicitar(plataforma: Plataforma, **cambios: object) -> Datos:
    datos = pedido(**cambios)
    enviar(plataforma, datos)
    return plataforma.solicitud(datos["encargado"]["correo"])


def aprobacion(solicitud: Datos, **cambios: object) -> Datos:
    return {"decision": "aprobar", "agencia_id": str(uuid4()), "slug": solicitud["slug"]} | cambios


RECHAZO = {"decision": "rechazar", "motivo": "Faltan datos"}


# Solicitud pública


def test_segundo_factor_del_administrador(app: FastAPI, plataforma: Plataforma) -> None:
    """P13. La misma cuenta de ensayo debe acreditar ambos factores en cada solicitud."""
    app.state.clerk = plataforma.firmante.configuracion(exigir_segundo_factor=True)
    for edades, esperado in (([1, -1], 403), ([1, 1], 200), ([1, -1], 403)):
        cabeceras = plataforma.firmante.cabeceras(str(plataforma.id), fva=edades)
        respuesta = plataforma.cliente.get("/api/v1/solicitudes", headers=cabeceras)
        assert respuesta.status_code == esperado


def test_una_solicitud_queda_pendiente_y_no_crea_nada_mas(plataforma: Plataforma) -> None:
    antes = plataforma.contar()
    datos = pedido(matricula="MP 1")
    assert enviar(plataforma, datos) == {"estado": "recibida"}
    assert plataforma.contar() == antes | {"solicitud_alta": antes["solicitud_alta"] + 1}
    guardada = plataforma.solicitud(datos["encargado"]["correo"])
    assert {k: guardada[k] for k in datos} == datos
    assert (guardada["estado"], guardada["version"]) == ("pendiente", 1)


def test_repetir_el_correo_responde_igual_y_no_crea_otra(plataforma: Plataforma) -> None:
    datos = pedido()
    correo = datos["encargado"]["correo"]
    repetida = datos | {"encargado": {"nombre": "Otra", "correo": correo.upper()}}
    respuestas = [plataforma.cliente.post("/api/v1/solicitudes", json=d) for d in (datos, repetida)]
    antes = plataforma.contar()["solicitud_alta"]
    primera, segunda = ((r.status_code, r.content, r.headers) for r in respuestas)
    assert primera == segunda
    assert plataforma.solicitud(correo)["encargado"]["nombre"] == "Diego Sosa"
    assert plataforma.contar()["solicitud_alta"] == antes


def test_no_revela_que_la_direccion_esta_ocupada(plataforma: Plataforma) -> None:
    ocupada = plataforma.registrar(alta())["agencia"]["slug"]
    assert enviar(plataforma, pedido(slug=ocupada)) == {"estado": "recibida"}


@pytest.mark.parametrize(
    ("cambios", "campo"),
    [
        ({"nombre": ...}, "nombre"),
        ({"whatsapp": ...}, "whatsapp"),
        ({"slug": "Con Espacios"}, "slug"),
        ({"localidad_id": "06014010000"}, "localidad_id"),
        ({"localidad_id": ...}, "localidad_id"),
        ({"matricula": None}, "matricula"),
        ({"nombre": "Campos\0"}, "nombre"),
        ({"estado": "aprobada"}, "estado"),
        ({"encargado": {"nombre": "Diego"}}, "encargado.correo"),
    ],
)
def test_datos_invalidos_no_guardan_nada(
    cambios: Datos, campo: str, plataforma: Plataforma
) -> None:
    antes = plataforma.contar()
    assert enviar(plataforma, pedido(**cambios), 400)["campos"] == [campo]
    assert plataforma.contar() == antes


# Quién puede


OPERACIONES = [
    ("GET", "/solicitudes"),
    ("GET", "/agencias"),
    ("POST", "/agencias"),
    ("POST", f"/solicitudes/{uuid4()}/resolucion"),
    ("PUT", "/agencias/{agencia}/estado"),
    ("POST", "/agencias/{agencia}/clave-inicial"),
]


@pytest.mark.parametrize(("metodo", "ruta"), OPERACIONES)
def test_solo_la_plataforma(
    metodo: str, ruta: str, plataforma: Plataforma, agencias: DosAgencias
) -> None:
    for agencia in agencias:
        propia = ruta.format(agencia=agencia.id)
        plataforma.pedir(metodo, propia, estado=403, por=agencias[0].persona, version=1)
        anonimo = plataforma.cliente.request(metodo, f"/api/v1{propia}")
        assert anonimo.status_code == 401


# Alta manual


def test_el_alta_crea_todo_y_el_encargado_entra_al_cambiar_la_clave(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo, firmante: Firmante
) -> None:
    antes = plataforma.contar()
    datos = alta(matricula="MP 1")
    hecha = plataforma.registrar(datos)
    assert plataforma.contar() == {tabla: n + 1 for tabla, n in antes.items()}
    agencia, acceso = hecha["agencia"], hecha["acceso"]
    assert acceso["tipo"] == "clave_temporal"
    assert agencia == {
        "id": datos["id"],
        "slug": datos["slug"],
        "nombre": datos["nombre"],
        "estado": "activa",
        "version": 1,
        "acceso_inicial": "vigente",
        "provincia_id": PROVINCIA,
        "localidad_id": LOCALIDAD,
        "whatsapp": datos["whatsapp"],
        "correo": datos["correo"],
        "encargado": "Diego Sosa",
    }
    assert plataforma.agencia(datos["id"]) == agencia
    correo = datos["encargado"]["correo"]
    solicitud = plataforma.solicitud(correo)
    assert (solicitud["estado"], solicitud["agencia_id"]) == ("aprobada", datos["id"])
    assert solicitud["resuelta_por"] == "Ana Plataforma"
    zona = plataforma.consultar("SELECT zona_horaria FROM agencia WHERE id = :a", a=datos["id"])
    assert zona == "America/Argentina/Buenos_Aires"

    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, acceso["clave"])
    cabeceras = firmante.cabeceras(cuenta.sujeto)
    privada = f"/privada/{datos['id']}"
    assert plataforma.cliente.get(privada, headers=cabeceras).status_code == 403
    cuentas.sin_confirmar.discard(cuenta.sujeto)  # puso el código del correo
    cambio = plataforma.cliente.put("/api/v1/me/clave", json={"clave": PROPIA}, headers=cabeceras)
    assert cambio.status_code == 204
    assert plataforma.cliente.get(privada, headers=cabeceras).status_code == 200
    (propio,) = plataforma.cliente.get("/api/v1/me", headers=cabeceras).json()["accesos"]
    assert (propio["agencia_id"], propio["perfil"]) == (datos["id"], "encargado")
    assert "acceso_inicial" not in plataforma.agencia(datos["id"])


def test_reintentar_no_repite_nada_ni_muestra_la_clave(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo
) -> None:
    datos, clave = alta(), uuid4()
    primera = plataforma.registrar(datos, clave=clave)
    antes = plataforma.contar()
    segunda = plataforma.registrar(datos, clave=clave)
    assert segunda == primera | {"acceso": {"tipo": "ya_entregada"}}
    assert plataforma.contar() == antes
    cuenta = cuentas.buscar(datos["encargado"]["correo"])
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, primera["acceso"]["clave"])
    # La misma clave para otra cosa, y otra clave para la misma inmobiliaria.
    plataforma.registrar(datos | {"nombre": "Otra"}, clave=clave, estado=409)
    plataforma.registrar(datos, estado=409)


@pytest.mark.parametrize(
    ("cambios", "campo"),
    [
        ({"zona_horaria": "America/Atlantida"}, "zona_horaria"),
        ({"zona_horaria": "../etc/passwd"}, "zona_horaria"),
        ({"localidad_id": "06014010000"}, "localidad_id"),
        ({"id": ...}, "id"),
        ({"direccion": "   "}, "direccion"),
    ],
)
def test_un_alta_invalida_no_llega_a_clerk(
    cambios: Datos, campo: str, plataforma: Plataforma, cuentas: CuentasDeEnsayo
) -> None:
    datos = alta(**cambios)
    assert plataforma.registrar(datos, estado=400)["campos"] == [campo]
    assert cuentas.buscar(datos["encargado"]["correo"]) is None


def test_una_direccion_ocupada_no_crea_la_cuenta(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo
) -> None:
    ocupada = plataforma.registrar(alta())["agencia"]["slug"]
    datos = alta(slug=ocupada)
    assert plataforma.registrar(datos, estado=409)["campos"] == ["slug"]
    assert cuentas.buscar(datos["encargado"]["correo"]) is None


def test_admite_otra_zona_y_un_correo_mas_largo_que_el_contacto_anterior(
    plataforma: Plataforma,
) -> None:
    correo = f"{'a' * 60}@{'b' * 60}.{'c' * 60}.example.com"
    datos = alta(zona_horaria="America/Argentina/Cordoba", correo=correo)
    assert plataforma.registrar(datos)["agencia"]["correo"] == correo
    zona = plataforma.consultar("SELECT zona_horaria FROM agencia WHERE id = :a", a=datos["id"])
    assert zona == "America/Argentina/Cordoba"


def test_quien_ya_tiene_cuenta_se_reutiliza_sin_clave(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo, monkeypatch: pytest.MonkeyPatch
) -> None:
    sujeto = f"user_{uuid4().hex}"
    monkeypatch.setattr(cuentas, "buscar", lambda _: Cuenta(sujeto, True, None))
    primera, segunda = (plataforma.registrar(alta()) for _ in range(2))
    for hecha in (primera, segunda):
        assert hecha["acceso"] == {"tipo": "cuenta_existente"}
        assert "acceso_inicial" not in hecha["agencia"]
    vinculos = "SELECT count(*) FROM membresia m JOIN persona p ON p.id = m.persona_id"
    assert plataforma.consultar(f"{vinculos} WHERE p.sujeto = :s", s=sujeto) == 2
    assert plataforma.consultar("SELECT count(*) FROM persona WHERE sujeto = :s", s=sujeto) == 1


def test_un_correo_sin_verificar_se_rechaza(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(cuentas, "buscar", lambda _: Cuenta("user_x", False, None))
    antes = plataforma.contar()
    plataforma.registrar(alta(), estado=422)
    assert plataforma.contar() == antes
    solicitud = solicitar(plataforma)
    plataforma.resolver(solicitud["id"], aprobacion(solicitud), estado=422)
    assert plataforma.solicitud(solicitud["encargado"]["correo"]) == solicitud


# Cortes: después de cada paso no queda nada a medias y el reintento termina el alta


def sin_base(*_: object, **__: object) -> Any:  # noqa: ANN401
    raise OperationalError("", {}, Exception())


def sin_clerk(*_: object, **__: object) -> Any:  # noqa: ANN401
    raise CuentasNoDisponibles


CORTES: list[tuple[object, str, Callable[..., Any]]] = [
    (CuentasDeEnsayo, "buscar", sin_clerk),
    (CuentasDeEnsayo, "crear", sin_clerk),
    (altas, "registrar_persona", sin_base),
    (altas, "emitir", sin_base),
    (comandos, "confirmar", sin_base),
    # Lo último antes de guardar.
    (altas, "_alta", sin_base),
]


@pytest.mark.parametrize("camino", ["manual", "solicitud"])
@pytest.mark.parametrize(("donde", "que", "falla"), CORTES, ids=[c[1] for c in CORTES])
def test_un_corte_no_deja_nada_y_se_puede_reintentar(
    donde: object,
    que: str,
    falla: Callable[..., Any],
    camino: str,
    plataforma: Plataforma,
    cuentas: CuentasDeEnsayo,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    clave = uuid4()
    if camino == "manual":
        datos = alta()
        correo = datos["encargado"]["correo"]

        def intentar(estado: int) -> Datos:
            return plataforma.registrar(datos, clave=clave, estado=estado)
    else:
        solicitud = solicitar(plataforma)
        correo, cuerpo = solicitud["encargado"]["correo"], aprobacion(solicitud)

        def intentar(estado: int) -> Datos:
            return plataforma.resolver(
                solicitud["id"], cuerpo, clave=clave, estado=200 if estado == 201 else estado
            )

    antes = plataforma.contar()
    with monkeypatch.context() as corte:
        corte.setattr(donde, que, falla)
        intentar(503)
    assert plataforma.contar() == antes
    acceso = intentar(201)["acceso"]
    assert acceso["tipo"] == "clave_temporal"
    cuenta = cuentas.buscar(correo)
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, acceso["clave"])


def test_no_hay_transaccion_abierta_mientras_responde_clerk(
    plataforma: Plataforma,
    cuentas: CuentasDeEnsayo,
    grupos: Grupos,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    libres: list[int] = []
    original = cuentas.crear

    def crear(*, correo: str, clave: str, alta: UUID) -> str:
        # Plataforma tiene una sola conexión: si el alta la retuviera, esto no terminaría.
        with grupos.plataforma.transaccion() as conexion:
            libres.append(conexion.scalar(text("SELECT 1")) or 0)
        return original(correo=correo, clave=clave, alta=alta)

    monkeypatch.setattr(cuentas, "crear", crear)
    plataforma.registrar(alta())
    assert libres == [1]


# Simultáneos


def a_la_vez(*tareas: Callable[[], int]) -> list[int]:
    salida = Barrier(len(tareas))

    def correr(tarea: Callable[[], int]) -> int:
        salida.wait()
        return tarea()

    with ThreadPoolExecutor(len(tareas)) as hilos:
        return sorted(hilos.map(correr, tareas))


def test_dos_resoluciones_a_la_vez_dejan_una(plataforma: Plataforma) -> None:
    solicitud = solicitar(plataforma)
    otra = nuevo_administrador(plataforma.motor)
    antes = plataforma.contar()

    def resolver(por: UUID, cuerpo: Datos) -> int:
        return plataforma.cliente.post(
            f"/api/v1/solicitudes/{solicitud['id']}/resolucion",
            json=cuerpo,
            headers=plataforma.firmante.cabeceras(str(por))
            | {"Idempotency-Key": str(uuid4()), "X-Version-Esperada": "1"},
        ).status_code

    estados = a_la_vez(
        lambda: resolver(plataforma.id, aprobacion(solicitud)),
        lambda: resolver(otra, aprobacion(solicitud, slug=f"otra-{uuid4().hex[:12]}")),
    )
    assert estados == [200, 409]
    assert plataforma.contar()["agencia"] == antes["agencia"] + 1


def test_si_la_rechazan_mientras_responde_clerk_no_se_aprueba(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo, monkeypatch: pytest.MonkeyPatch
) -> None:
    solicitud = solicitar(plataforma)
    original = cuentas.crear

    def crear(*, correo: str, clave: str, alta: UUID) -> str:
        plataforma.resolver(solicitud["id"], RECHAZO)
        return original(correo=correo, clave=clave, alta=alta)

    antes = plataforma.contar()
    with monkeypatch.context() as cruce:
        cruce.setattr(cuentas, "crear", crear)
        plataforma.resolver(solicitud["id"], aprobacion(solicitud), estado=409)
    assert plataforma.contar() == antes
    assert plataforma.solicitud(solicitud["encargado"]["correo"])["estado"] == "rechazada"


def test_el_mismo_pedido_dos_veces_a_la_vez_entrega_una_sola_clave(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo
) -> None:
    datos, clave = alta(), uuid4()
    respuestas: list[Datos] = []

    def registrar() -> int:
        respuestas.append(plataforma.registrar(datos, clave=clave))
        return 201

    a_la_vez(registrar, registrar)
    accesos = {r["acceso"]["tipo"]: r["acceso"] for r in respuestas}
    assert accesos.keys() == {"clave_temporal", "ya_entregada"}
    cuenta = cuentas.buscar(datos["encargado"]["correo"])
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, accesos["clave_temporal"]["clave"])


# Resolución


# La lista de la especificación, escrita aparte para notar si la del código pierde alguno.
PAGINAS_PROPIAS = (
    "administracion",
    "api",
    "ingresar",
    "lugares",
    "nosotros",
    "panel",
    "propiedades",
    "registrar",
    "salud",
    "sumar",
)


@pytest.mark.parametrize("nombre", PAGINAS_PROPIAS)
def test_el_nombre_de_una_pagina_no_se_registra_ni_se_aprueba(
    nombre: str, plataforma: Plataforma, cuentas: CuentasDeEnsayo
) -> None:
    datos = alta(slug=nombre)
    assert plataforma.registrar(datos, estado=409)["campos"] == ["slug"]
    solicitud = solicitar(plataforma, slug=nombre)
    cuerpo = aprobacion(solicitud)
    assert plataforma.resolver(solicitud["id"], cuerpo, estado=409)["campos"] == ["slug"]
    for correo in (datos["encargado"]["correo"], solicitud["encargado"]["correo"]):
        assert cuentas.buscar(correo) is None
    # Con otro identificador se aprueba la misma solicitud.
    plataforma.resolver(solicitud["id"], aprobacion(solicitud, slug=f"{nombre}-{uuid4().hex[:8]}"))


def test_aprobar_crea_la_inmobiliaria_con_la_direccion_confirmada(plataforma: Plataforma) -> None:
    solicitud, clave = solicitar(plataforma), uuid4()
    cuerpo = aprobacion(solicitud, slug=f"final-{uuid4().hex[:12]}")
    antes = plataforma.contar()
    hecha = plataforma.resolver(solicitud["id"], cuerpo, clave=clave)
    assert plataforma.contar() == {t: n + (t != "solicitud_alta") for t, n in antes.items()}
    assert hecha["acceso"]["tipo"] == "clave_temporal"
    assert (hecha["agencia"]["id"], hecha["agencia"]["slug"]) == (
        cuerpo["agencia_id"],
        cuerpo["slug"],
    )
    resuelta = hecha["solicitud"]
    assert (resuelta["estado"], resuelta["version"]) == ("aprobada", 2)
    assert (resuelta["slug"], resuelta["agencia_id"]) == (cuerpo["slug"], cuerpo["agencia_id"])
    assert resuelta["resuelta_por"] == "Ana Plataforma"
    repetida = plataforma.resolver(solicitud["id"], cuerpo, clave=clave)
    assert repetida == hecha | {"acceso": {"tipo": "ya_entregada"}}
    # Es definitiva.
    for otro in (RECHAZO, aprobacion(solicitud)):
        plataforma.resolver(solicitud["id"], otro, version=2, estado=409)


def test_rechazar_y_despues_aprobar_conserva_el_motivo(plataforma: Plataforma) -> None:
    solicitud = solicitar(plataforma)
    antes = plataforma.contar()
    rechazada = plataforma.resolver(solicitud["id"], RECHAZO)
    assert rechazada.keys() == {"solicitud"}
    assert rechazada["solicitud"]["motivo"] == "Faltan datos"
    assert plataforma.contar() == antes
    plataforma.resolver(solicitud["id"], RECHAZO, version=2, estado=409)
    aprobada = plataforma.resolver(solicitud["id"], aprobacion(solicitud), version=2)["solicitud"]
    assert (aprobada["estado"], aprobada["motivo"]) == ("aprobada", "Faltan datos")


@pytest.mark.parametrize(
    ("cuerpo", "campo"),
    [
        ({"decision": "rechazar"}, "motivo"),
        ({"decision": "rechazar", "motivo": "   "}, "motivo"),
        ({"decision": "rechazar", "motivo": "Sin datos", "slug": "a"}, "slug"),
        ({"decision": "aprobar", "slug": "a"}, "agencia_id"),
        ({"decision": "aprobar", "agencia_id": str(uuid4())}, "slug"),
        (
            {"decision": "aprobar", "agencia_id": str(uuid4()), "slug": "a", "motivo": "Bien"},
            "motivo",
        ),
        ({"decision": "archivar"}, "decision"),
    ],
)
def test_una_resolucion_incompleta_no_cambia_nada(
    cuerpo: Datos, campo: str, plataforma: Plataforma
) -> None:
    solicitud = solicitar(plataforma)
    assert plataforma.resolver(solicitud["id"], cuerpo, estado=400)["campos"] == [campo]
    assert plataforma.solicitud(solicitud["encargado"]["correo"]) == solicitud


def test_no_se_resuelve_con_direccion_ocupada_version_vieja_o_sin_solicitud(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo
) -> None:
    ocupada = plataforma.registrar(alta())["agencia"]
    solicitud = solicitar(plataforma)
    correo = solicitud["encargado"]["correo"]
    for cambio in ({"slug": ocupada["slug"]}, {"agencia_id": ocupada["id"]}):
        plataforma.resolver(solicitud["id"], aprobacion(solicitud, **cambio), estado=409)
    for cuerpo in (RECHAZO, aprobacion(solicitud)):
        plataforma.resolver(solicitud["id"], cuerpo, version=7, estado=409)
        plataforma.resolver(uuid4(), cuerpo, estado=404)
    assert plataforma.solicitud(correo) == solicitud
    assert cuentas.buscar(correo) is None


def test_si_quien_resolvio_ya_no_administra_la_lista_sigue(plataforma: Plataforma) -> None:
    solicitud = solicitar(plataforma)
    otra = nuevo_administrador(plataforma.motor)
    plataforma.resolver(solicitud["id"], RECHAZO, por=otra)
    with plataforma.motor.begin() as conexion:
        conexion.execute(text("DELETE FROM administrador WHERE persona_id = :p"), {"p": otra})
    resuelta = plataforma.solicitud(solicitud["encargado"]["correo"])
    assert resuelta["resuelta_por"] == "Administración"


# Listas


def test_las_paginas_no_repiten_ni_saltean(plataforma: Plataforma) -> None:
    correos = [solicitar(plataforma)["encargado"]["correo"] for _ in range(5)]
    vistas = plataforma.todas("/solicitudes", "PaginaSolicitud", limite=2)
    assert [s["encargado"]["correo"] for s in vistas[:5]] == correos[::-1]
    assert len({s["id"] for s in vistas}) == len(vistas) == plataforma.contar()["solicitud_alta"]
    primera = plataforma.pedir("GET", "/solicitudes?limite=2", esquema="PaginaSolicitud")
    # Una que llega entre dos páginas no corre las siguientes.
    solicitar(plataforma)
    segunda = plataforma.pedir(
        "GET", f"/solicitudes?limite=2&cursor={primera['siguiente']}", esquema="PaginaSolicitud"
    )
    assert [s["encargado"]["correo"] for s in segunda["items"]] == correos[1:3][::-1]


def test_filtra_por_estado(plataforma: Plataforma, agencias: DosAgencias) -> None:
    solicitud = solicitar(plataforma)
    plataforma.resolver(solicitud["id"], RECHAZO)
    solicitar(plataforma)
    for estado in ("pendiente", "rechazada"):
        vistas = plataforma.todas("/solicitudes", "PaginaSolicitud", filtro=f"&estado={estado}")
        assert {s["estado"] for s in vistas} == {estado}
    a, b = (str(x.id) for x in agencias)
    plataforma.cambiar(a, "suspendida")
    suspendidas = plataforma.todas(
        "/agencias", "PaginaAgenciaAdministrada", limite=1, filtro="&estado=suspendida"
    )
    ids = {x["id"] for x in suspendidas}
    assert a in ids
    assert b not in ids


@pytest.mark.parametrize("ruta", ["/solicitudes", "/agencias"])
@pytest.mark.parametrize(
    "consulta", ["limite=0", "limite=101", "cursor=x", "cursor=MjAyNnx4", "estado=otra", "todo=si"]
)
def test_una_consulta_invalida_nombra_el_campo(
    consulta: str, ruta: str, plataforma: Plataforma
) -> None:
    fallo = plataforma.pedir("GET", f"{ruta}?{consulta}", estado=400)
    assert fallo["campos"] == [consulta.split("=")[0]]


# Estado


def test_suspender_corta_solo_esa_inmobiliaria_y_reactivar_la_devuelve(
    plataforma: Plataforma, agencias: DosAgencias
) -> None:
    a, b = agencias
    with plataforma.motor.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :id, :p, 'vendedor', 'activa', :p)"
            ),
            {"a": b.id, "id": uuid4(), "p": a.persona},
        )

    def entrar(agencia: Agencia) -> int:
        cabeceras = plataforma.firmante.cabeceras(str(a.persona))
        return plataforma.cliente.get(f"/privada/{agencia.id}", headers=cabeceras).status_code

    assert (entrar(a), entrar(b)) == (200, 200)
    clave = uuid4()
    esperado = {"id": str(a.id), "estado": "suspendida", "version": 2}
    assert plataforma.cambiar(a.id, "suspendida", clave=clave) == esperado
    assert (entrar(a), entrar(b)) == (403, 200)
    assert plataforma.agencia(str(a.id))["motivo"] == "Motivo de suspendida"
    assert plataforma.cambiar(a.id, "activa", version=2)["version"] == 3
    assert (entrar(a), entrar(b)) == (200, 200)
    assert "motivo" not in plataforma.agencia(str(a.id))
    # El reintento devuelve su resultado y no la vuelve a suspender.
    assert plataforma.cambiar(a.id, "suspendida", clave=clave) == esperado
    assert entrar(a) == 200


def test_el_estado_no_cambia_con_version_vieja_ni_sin_encargado(
    plataforma: Plataforma, agencias: DosAgencias
) -> None:
    a = agencias[0]
    plataforma.cambiar(a.id, "suspendida", version=2, estado=409)
    plataforma.cambiar(a.id, "activa", estado=409)
    plataforma.cambiar(uuid4(), "suspendida", estado=404)
    fallo = plataforma.pedir(
        "PUT",
        f"/agencias/{a.id}/estado",
        {"estado": "suspendida", "motivo": "  "},
        version=1,
        estado=400,
    )
    assert fallo["campos"] == ["motivo"]
    assert plataforma.agencia(str(a.id))["version"] == 1
    plataforma.cambiar(a.id, "suspendida")
    with plataforma.motor.begin() as conexion:
        conexion.execute(
            text("UPDATE membresia SET estado = 'revocada' WHERE agencia_id = :a"), {"a": a.id}
        )
    plataforma.cambiar(a.id, "activa", version=2, estado=422)
    assert plataforma.agencia(str(a.id))["estado"] == "suspendida"


def test_dos_suspensiones_a_la_vez_dejan_una(plataforma: Plataforma, agencias: DosAgencias) -> None:
    def suspender() -> int:
        return plataforma.cliente.put(
            f"/api/v1/agencias/{agencias[0].id}/estado",
            json={"estado": "suspendida", "motivo": "Sin pago"},
            headers=plataforma.firmante.cabeceras(str(plataforma.id))
            | {"Idempotency-Key": str(uuid4()), "X-Version-Esperada": "1"},
        ).status_code

    assert a_la_vez(suspender, suspender) == [200, 409]


# Contraseña del encargado inicial


def test_reemplaza_la_clave_inicial_hasta_que_la_cambia(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo, firmante: Firmante
) -> None:
    datos, clave = alta(), uuid4()
    anterior = plataforma.registrar(datos)["acceso"]["clave"]
    with plataforma.motor.begin() as conexion:
        conexion.execute(
            text("UPDATE acceso_temporal SET vence_en = now() WHERE agencia_id = :a"),
            {"a": datos["id"]},
        )
    assert plataforma.agencia(datos["id"])["acceso_inicial"] == "vencida"
    nueva = plataforma.reemplazar(datos["id"], clave=clave)
    assert nueva["tipo"] == "clave_temporal"
    cuenta = cuentas.buscar(datos["encargado"]["correo"])
    assert cuenta is not None
    assert not cuentas.es_la_actual(cuenta.sujeto, anterior)
    assert plataforma.reemplazar(datos["id"], clave=clave) == {"tipo": "ya_entregada"}
    assert cuentas.es_la_actual(cuenta.sujeto, nueva["clave"])
    assert plataforma.agencia(datos["id"])["acceso_inicial"] == "vigente"
    cuentas.sin_confirmar.discard(cuenta.sujeto)  # puso el código del correo
    cambio = plataforma.cliente.put(
        "/api/v1/me/clave", json={"clave": PROPIA}, headers=firmante.cabeceras(cuenta.sujeto)
    )
    assert cambio.status_code == 204
    plataforma.reemplazar(datos["id"], estado=409)
    assert cuentas.es_la_actual(cuenta.sujeto, PROPIA)


@pytest.mark.parametrize("corte", ["clerk", "base"])
def test_un_reemplazo_cortado_se_puede_reintentar(
    corte: str, plataforma: Plataforma, cuentas: CuentasDeEnsayo, monkeypatch: pytest.MonkeyPatch
) -> None:
    datos, clave = alta(), uuid4()
    plataforma.registrar(datos)
    with monkeypatch.context() as falla:
        if corte == "clerk":
            falla.setattr(cuentas, "cambiar_clave", sin_clerk)
        else:
            falla.setattr(comandos, "confirmar", sin_base)
        plataforma.reemplazar(datos["id"], clave=clave, estado=503)
    acceso = plataforma.reemplazar(datos["id"], clave=clave)
    cuenta = cuentas.buscar(datos["encargado"]["correo"])
    assert cuenta is not None
    assert cuentas.es_la_actual(cuenta.sujeto, acceso["clave"])


def test_quien_no_termino_su_primer_ingreso_no_encabeza_otra(
    plataforma: Plataforma, cuentas: CuentasDeEnsayo, monkeypatch: pytest.MonkeyPatch
) -> None:
    datos = alta()
    clave = plataforma.registrar(datos)["acceso"]["clave"]
    cuenta = cuentas.buscar(datos["encargado"]["correo"])
    assert cuenta is not None
    # Aunque haya confirmado su correo: quien le dio el alta conoce la contraseña.
    otra = alta()
    with monkeypatch.context() as verificada:
        verificada.setattr(cuentas, "buscar", lambda _: Cuenta(cuenta.sujeto, True, None))
        plataforma.registrar(otra, estado=422)
    plataforma.reemplazar(otra["id"], estado=404)
    assert cuentas.es_la_actual(cuenta.sujeto, clave)


def test_sin_encargado_inicial_no_hay_que_reemplazar(
    plataforma: Plataforma, agencias: DosAgencias
) -> None:
    # Las de `sembrar` son anteriores a las solicitudes.
    plataforma.reemplazar(agencias[0].id, estado=409)
    plataforma.reemplazar(uuid4(), estado=404)


def test_la_funcion_solo_muestra_al_encargado_inicial_pendiente(
    plataforma: Plataforma, grupos: Grupos, agencias: DosAgencias
) -> None:
    datos, otra = alta(), alta()
    for cuerpo in (datos, otra):
        plataforma.registrar(cuerpo)
    preguntar = text("SELECT sujeto_del_encargado_inicial(:a)")

    def sujeto(agencia: object) -> object:
        with grupos.plataforma.transaccion() as conexion:
            return conexion.scalar(preguntar, {"a": agencia})

    propio = "SELECT p.sujeto FROM persona p JOIN membresia m ON m.persona_id = p.id"
    for cuerpo in (datos, otra):
        esperado = plataforma.consultar(f"{propio} WHERE m.agencia_id = :a", a=cuerpo["id"])
        assert sujeto(cuerpo["id"]) == esperado
    with plataforma.motor.begin() as conexion:
        conexion.execute(
            text("DELETE FROM acceso_temporal WHERE agencia_id = :a"), {"a": datos["id"]}
        )
    assert sujeto(datos["id"]) is None
    assert sujeto(otra["id"]) is not None
    assert sujeto(agencias[0].id) is None
    with pytest.raises(DBAPIError) as error, grupos.lectura.transaccion() as conexion:
        conexion.execute(preguntar, {"a": otra["id"]})
    assert getattr(error.value.orig, "sqlstate", None) == "42501"


# Datos personales


def test_la_clave_y_los_datos_no_quedan_en_ningun_lado(
    plataforma: Plataforma, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    trazas = InMemorySpanExporter()
    activa = telemetria.iniciar("ensayo", trazas=trazas)
    datos, clave = alta(correo=f"{uuid4().hex}@example.com"), uuid4()
    try:
        with monkeypatch.context() as corte:
            corte.setattr(comandos, "confirmar", sin_base)
            plataforma.registrar(datos, clave=clave, estado=503)
        temporal = plataforma.registrar(datos, clave=clave)["acceso"]["clave"]
        respuestas = [
            plataforma.registrar(datos, clave=clave),
            plataforma.registrar(datos, estado=409),
            plataforma.todas("/agencias", "PaginaAgenciaAdministrada"),
            plataforma.todas("/solicitudes", "PaginaSolicitud"),
        ]
        reemplazo = plataforma.reemplazar(datos["id"])["clave"]
        respuestas.append(plataforma.todas("/agencias", "PaginaAgenciaAdministrada"))
        enviar(plataforma, pedido(encargado=datos["encargado"]))
        assert activa.trazas
        activa.trazas.force_flush()
        tramos = json.dumps([t.to_json() for t in trazas.get_finished_spans()])
    finally:
        activa.cerrar()
        logging.root.handlers = []
    registros = "".join(capsys.readouterr())
    assert "Pedido atendido" in registros
    assert "/api/v1/agencias/{agenciaId}/clave-inicial" in tramos
    with plataforma.motor.connect() as conexion:
        guardado = "".join(
            str(conexion.scalar(text(f"SELECT json_agg(t) FROM {tabla} t")))  # noqa: S608
            for tabla in ("comando", "actividad", "acceso_temporal", "solicitud_alta", "agencia")
        )
    for secreta in (temporal, reemplazo):
        for texto in (json.dumps(respuestas), registros, tramos, guardado):
            assert secreta not in texto
    encargado = datos["encargado"]
    for personal in (encargado["correo"], datos["correo"], encargado["nombre"], datos["slug"]):
        for texto in (registros, tramos):
            assert personal not in texto
