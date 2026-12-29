"""Una persona que usa la API dentro de una agencia, para las pruebas con la base real."""

from typing import Any
from uuid import UUID, uuid4

from fastapi.testclient import TestClient
from sqlalchemy import Engine, text

from ensayo import Agencia
from firma import Firmante

COMPLETO: dict[str, Any] = {
    "titulo": "Campo La Aurora",
    "zona": "Pergamino",
    "precio": {"modo": "informado", "importe": "7800.00", "moneda": "USD", "base": "ha"},
    "ofrecida_m2": "361000.0000",
    "pendientes": [],
}
PERMISO: dict[str, Any] = {
    "decision": "autorizada",
    "evidencia": "Folio 17 firmado por el propietario",
    "confirmada_en": "2026-12-27T15:00:00Z",
}


class Sesion:
    """Pedidos de una persona dentro de una agencia."""

    def __init__(
        self, cliente: TestClient, firmante: Firmante, agencia: UUID, persona: UUID
    ) -> None:
        self.cliente = cliente
        self.firmante = firmante
        self.agencia = agencia
        self.persona = persona

    def pedir(
        self,
        metodo: str,
        ruta: str,
        cuerpo: object = None,
        clave: UUID | None = None,
        version: int | None = None,
    ) -> Any:  # noqa: ANN401
        cabeceras = self.firmante.cabeceras(str(self.persona))
        if metodo != "GET":
            cabeceras["Idempotency-Key"] = str(clave or uuid4())
        if version is not None:
            cabeceras["X-Version-Esperada"] = str(version)
        return self.cliente.request(
            metodo, f"/api/v1/agencias/{self.agencia}{ruta}", headers=cabeceras, json=cuerpo
        )

    def oferta(self, referencia: str, tipo: str = "campo") -> dict[str, Any]:
        bien = self.pedir(
            "POST", "/inmuebles", {"codigo": referencia, "tipo": tipo, "fuente": "Panel"}
        )
        assert bien.status_code == 201, bien.text
        r = self.pedir(
            "POST",
            "/ofertas",
            {"inmueble_id": bien.json()["id"], "referencia": referencia, "operacion": "venta"},
        )
        assert r.status_code == 201, r.text
        return dict(r.json())

    def guardar(self, oferta: str, version: int, edicion: dict[str, Any]) -> dict[str, Any]:
        r = self.pedir("PUT", f"/ofertas/{oferta}/borrador", edicion, version=version)
        assert r.status_code == 200, r.text
        return dict(r.json())

    def leer(self, oferta: str) -> dict[str, Any]:
        return dict(self.pedir("GET", f"/ofertas/{oferta}").json())

    def permiso(
        self, oferta: str, revision: str, version: int, cuerpo: dict[str, Any] = PERMISO
    ) -> Any:  # noqa: ANN401
        ruta = f"/ofertas/{oferta}/revisiones/{revision}/difusion"
        return self.pedir("PUT", ruta, cuerpo, version=version)

    def decidir(
        self,
        oferta: str,
        revision: str,
        accion: str,
        version: int,
        motivo: str | None = None,
        clave: UUID | None = None,
    ) -> Any:  # noqa: ANN401
        cuerpo = {"revision_id": revision, "accion": accion}
        if motivo is not None:
            cuerpo["motivo"] = motivo
        return self.pedir("POST", f"/ofertas/{oferta}/revision", cuerpo, clave, version)

    def previa(self, oferta: str, revision: str) -> Any:  # noqa: ANN401
        return self.pedir("GET", f"/ofertas/{oferta}/revisiones/{revision}/previa")


def sumar(administrador: Engine, agencia: Agencia, perfil: str) -> UUID:
    """Otra persona de la misma agencia, con el perfil pedido."""
    persona, membresia = uuid4(), uuid4()
    with administrador.begin() as conexion:
        conexion.execute(
            text(
                "INSERT INTO persona (id, emisor, sujeto, nombre)"
                " VALUES (:p, 'https://ensayo.invalid', CAST(:p AS text), 'Persona')"
            ),
            {"p": persona},
        )
        conexion.execute(
            text(
                "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
                " VALUES (:a, :m, :p, :perfil, 'activa', :p)"
            ),
            {"a": agencia.id, "m": membresia, "p": persona, "perfil": perfil},
        )
    return persona


def lista_para_enviar(sesion: Sesion, encargada: Sesion, referencia: str) -> tuple[str, str, int]:
    """Oferta con un borrador completo y el permiso dado. Devuelve oferta, revisión y versión."""
    oferta = sesion.oferta(referencia)["id"]
    borrador = sesion.guardar(oferta, 1, COMPLETO)
    r = encargada.permiso(oferta, borrador["id"], borrador["version_oferta"])
    assert r.status_code == 200, r.text
    return oferta, borrador["id"], r.json()["version_oferta"]
