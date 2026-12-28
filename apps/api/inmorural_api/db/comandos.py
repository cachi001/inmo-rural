"""Operaciones que se pueden repetir con la misma clave sin repetir su efecto.

    with escritura.transaccion(agencia=agencia, persona=persona) as conexion:
        previo = comandos.previo(conexion, pedido)
        if previo is None:
            ...  # el cambio
            comandos.confirmar(conexion, pedido, recurso=..., version=..., actividad=...)

El comando se guarda ya confirmado, junto con el cambio: o quedan los dos o ninguno.
"""

import hashlib
import json
from dataclasses import dataclass
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import Header, HTTPException
from sqlalchemy import Connection, text

ClaveDeOperacion = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=9007199254740991)]

BUSCAR = text(
    "SELECT operacion, firma, recurso_id, version_resultado FROM comando"
    " WHERE agencia_id = :agencia AND persona_id = :persona AND clave = :clave"
)
AGREGAR = text(
    "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado,"
    " recurso_id, codigo, version_resultado) VALUES (:agencia, :id, :persona, :clave,"
    " :operacion, :firma, 'confirmado', :recurso, :codigo, :version)"
    " ON CONFLICT DO NOTHING"
)
ANOTAR = text(
    "INSERT INTO actividad (agencia_id, id, comando_id, secuencia, tipo, recurso, recurso_id,"
    " actor_id, ocurrido_en) VALUES (:agencia, :id, :comando, 0, :tipo, :recurso, :recurso_id,"
    " :actor, now())"
)


@dataclass(frozen=True)
class Pedido:
    agencia: UUID
    persona: UUID
    clave: UUID
    operacion: str
    # Todo lo que distingue la intención: destino, versión esperada y cuerpo. Se guarda su huella.
    intencion: object
    # El vínculo de quien lo pide. Sin vínculo cuando es la plataforma.
    actor: UUID | None = None

    @property
    def firma(self) -> str:
        texto = json.dumps([self.operacion, self.intencion], sort_keys=True, default=str)
        return hashlib.sha256(texto.encode()).hexdigest()


@dataclass(frozen=True)
class Previo:
    recurso: UUID
    version: int


def previo(conexion: Connection, pedido: Pedido) -> Previo | None:
    """El resultado, si ya se hizo. Con la misma clave para otra cosa responde 409."""
    fila = conexion.execute(
        BUSCAR, {"agencia": pedido.agencia, "persona": pedido.persona, "clave": pedido.clave}
    ).one_or_none()
    if fila is None:
        return None
    if (fila.operacion, fila.firma) != (pedido.operacion, pedido.firma):
        raise HTTPException(409)
    return Previo(fila.recurso_id, fila.version_resultado)


def confirmar(
    conexion: Connection,
    pedido: Pedido,
    *,
    tipo: str,
    recurso: str,
    recurso_id: UUID,
    version: int,
    codigo: int = 200,
) -> None:
    """Guarda el comando y su actividad en la transacción del cambio."""
    comando = uuid4()
    agregadas = conexion.execute(
        AGREGAR,
        {
            "agencia": pedido.agencia,
            "id": comando,
            "persona": pedido.persona,
            "clave": pedido.clave,
            "operacion": pedido.operacion,
            "firma": pedido.firma,
            "recurso": recurso_id,
            "codigo": codigo,
            "version": version,
        },
    ).rowcount
    # Otro pedido con la misma clave terminó antes: se deshace este cambio.
    if agregadas == 0:
        raise HTTPException(409)
    conexion.execute(
        ANOTAR,
        {
            "agencia": pedido.agencia,
            "id": uuid4(),
            "comando": comando,
            "tipo": tipo,
            "recurso": recurso,
            "recurso_id": recurso_id,
            "actor": pedido.actor,
        },
    )
