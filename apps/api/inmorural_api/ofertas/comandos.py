"""Cada escritura lleva una clave: repetir la misma intención no repite el efecto."""

import json
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
from uuid import UUID, uuid4

from pydantic import BaseModel
from sqlalchemy import Connection, text

from inmorural_api.auth.dependencias import Acceso
from inmorural_api.errores import Conflicto
from inmorural_comun.base import Grupo

RESERVAR = text(
    "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado)"
    " VALUES (:agencia, :id, :persona, :clave, :operacion, :firma, 'pendiente')"
    " ON CONFLICT (agencia_id, persona_id, clave) DO NOTHING RETURNING id"
)
ANTERIOR = text(
    "SELECT firma, recurso_id, version_resultado FROM comando"
    " WHERE agencia_id = :agencia AND persona_id = :persona AND clave = :clave"
)
CONFIRMAR = text(
    "UPDATE comando SET estado = 'confirmado', recurso_id = :recurso_id, codigo = :codigo,"
    " version_resultado = :version WHERE agencia_id = :agencia AND id = :id"
)
ANOTAR = text(
    "INSERT INTO actividad (agencia_id, id, comando_id, secuencia, tipo, recurso, recurso_id,"
    " actor_id, ocurrido_en)"
    " VALUES (:agencia, :id, :comando, 0, :tipo, :recurso, :recurso_id, :actor, now())"
)


@dataclass(frozen=True)
class Hecho:
    """Lo que dejó una escritura."""

    recurso_id: UUID
    version: int | None = None
    # Cuando la actividad es sobre otro recurso que el del comando.
    actividad_sobre: UUID | None = None


@dataclass(frozen=True)
class Intencion:
    operacion: str
    # Vacío en un procedimiento interno: no hay respuesta HTTP.
    codigo: int | None
    tipo: str
    recurso: str


def firma(operacion: str, cuerpo: BaseModel, *partes: object) -> str:
    """Huella de la intención. No guarda lo que se envió."""
    datos = [operacion, *map(str, partes), cuerpo.model_dump(mode="json", exclude_none=True)]
    return sha256(json.dumps(datos, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def ejecutar[R](
    escritura: Grupo,
    acceso: Acceso,
    clave: UUID,
    intencion: Intencion,
    huella: str,
    efecto: Callable[[Connection], Hecho],
    responder: Callable[[Connection, Hecho], R],
) -> R:
    """Efecto, comando y actividad en una sola transacción: un fallo no deja nada a medias."""
    de_quien = {"agencia": acceso.agencia, "persona": acceso.persona, "clave": clave}
    with escritura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        comando = uuid4()
        # Si otro pedido tiene la misma clave en curso, la base espera a que termine.
        reservado = conexion.scalar(
            RESERVAR,
            {**de_quien, "id": comando, "operacion": intencion.operacion, "firma": huella},
        )
        if reservado is None:
            anterior = conexion.execute(ANTERIOR, de_quien).one()
            if anterior.firma != huella:
                raise Conflicto()
            return responder(conexion, Hecho(anterior.recurso_id, anterior.version_resultado))
        hecho = efecto(conexion)
        conexion.execute(
            CONFIRMAR,
            {
                "agencia": acceso.agencia,
                "id": comando,
                "recurso_id": hecho.recurso_id,
                "codigo": intencion.codigo,
                "version": hecho.version,
            },
        )
        conexion.execute(
            ANOTAR,
            {
                "agencia": acceso.agencia,
                "id": uuid4(),
                "comando": comando,
                "tipo": intencion.tipo,
                "recurso": intencion.recurso,
                "recurso_id": hecho.actividad_sobre or hecho.recurso_id,
                "actor": acceso.membresia,
            },
        )
        return responder(conexion, hecho)
