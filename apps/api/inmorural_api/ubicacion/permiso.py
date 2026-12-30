"""Registra o da de baja el permiso del propietario para una ubicación exacta (OP-P).

`python -m inmorural_api.ubicacion.permiso alta|baja`, con la constancia o el motivo por la
entrada estándar: así no quedan en el historial de la consola ni en la lista de procesos.
No hay ruta ni pantalla: lo corre quien opera el servidor, a nombre de un encargado que ya
verificó la constancia. La salida nunca muestra coordenadas, la constancia ni el motivo.
"""

import argparse
import sys
from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from typing import Self, TextIO
from uuid import UUID

from pydantic import AwareDatetime, ValidationError, model_validator
from sqlalchemy import Connection, text
from sqlalchemy.exc import SQLAlchemyError
from starlette.exceptions import HTTPException

from inmorural_api.auth.acceso_temporal import pendiente
from inmorural_api.auth.dependencias import VINCULO, Acceso
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import Pedido, Texto
from inmorural_api.revision.rutas import _revision, _tomar
from inmorural_api.visibilidad import barrera
from inmorural_comun.base import CupoAgotado, Grupo, crear_motor
from inmorural_comun.telemetria import datos_del_error


class Alta(Pedido):
    evidencia: Texto
    desde: AwareDatetime
    hasta: AwareDatetime

    @model_validator(mode="after")
    def con_vigencia(self) -> Self:
        if self.desde >= self.hasta or self.hasta <= datetime.now(UTC):
            raise ValueError("el fin tiene que ser posterior al inicio y a la hora actual")
        return self


class Baja(Pedido):
    motivo: Texto


REGISTRAR = text(
    "INSERT INTO permiso_precision (agencia_id, revision_id, entrada, evidencia, responsable_id,"
    " desde, hasta) SELECT agencia_id, revision_id, entrada, :evidencia, :responsable, :desde,"
    " :hasta FROM ubicacion WHERE agencia_id = :agencia AND revision_id = :revision"
    " AND entrada IS NOT NULL RETURNING revision_id"
)
REVOCAR = text(
    "UPDATE permiso_precision SET revocada_en = now(), revocada_por = :responsable,"
    " motivo_revocacion = :motivo WHERE agencia_id = :agencia AND revision_id = :revision"
)
EXISTENTE = text(
    "SELECT revocada_en FROM permiso_precision"
    " WHERE agencia_id = :agencia AND revision_id = :revision"
)


# El motivo del propietario queda en el permiso: el historial lo lee todo el equipo.
MOTIVO_VISIBLE = "Baja del permiso del propietario."
EXACTA = text(
    "SELECT precision = 'exacta' FROM ubicacion"
    " WHERE agencia_id = :agencia AND revision_id = :revision"
)


def _acceso(escritura: Grupo, agencia: UUID, persona: UUID) -> Acceso:
    """El mismo control que hace la API para una acción solo del encargado."""
    with escritura.transaccion(agencia=agencia, persona=persona) as conexion:
        vinculo = conexion.execute(VINCULO, {"agencia": agencia, "persona": persona}).one_or_none()
        if (
            vinculo is None
            or vinculo.perfil != "encargado"
            or vinculo.estado_de_agencia != "activa"
            or pendiente(conexion, persona) is not None
        ):
            raise HTTPException(403)
    return Acceso(agencia, persona, vinculo.id, vinculo.perfil, condicional=False)


def _oferta(conexion: Connection, acceso: Acceso, revision: UUID) -> UUID:
    oferta: UUID | None = conexion.scalar(
        text("SELECT oferta_id FROM revision WHERE agencia_id = :agencia AND id = :revision"),
        {"agencia": acceso.agencia, "revision": revision},
    )
    if oferta is None:
        raise HTTPException(404)
    return oferta


def _efecto(
    acceso: Acceso, revision: UUID, version: int, pedido: Alta | Baja
) -> Callable[[Connection], Hecho]:
    valores = {
        "agencia": acceso.agencia,
        "revision": revision,
        "responsable": acceso.membresia,
        **pedido.model_dump(),
    }

    def aplicar(conexion: Connection) -> Hecho:
        oferta = _oferta(conexion, acceso, revision)
        actual = _tomar(conexion, acceso, oferta, version)
        existente = conexion.execute(EXISTENTE, valores).one_or_none()
        if isinstance(pedido, Alta):
            if _revision(conexion, acceso, oferta, revision).estado != "borrador":
                raise ReglaIncumplida(["revision_no_editable"])
            if existente is not None:
                raise ReglaIncumplida(["permiso_registrado"])
            if conexion.scalar(REGISTRAR, valores) is None:
                raise ReglaIncumplida(["sin_entrada"])
        else:
            if existente is None:
                raise HTTPException(404)
            if existente.revocada_en is not None:
                raise ReglaIncumplida(["permiso_revocado"])
            conexion.execute(REVOCAR, valores)
            # Si respalda lo publicado, se oculta y se protege acá mismo. Lo retirado no se reabre.
            if (
                revision == actual.revision_publica_id
                and actual.visibilidad != "retirada"
                and conexion.scalar(EXACTA, valores)
            ):
                barrera.proteger(conexion, acceso, oferta, revision, version + 1, MOTIVO_VISIBLE)
                return Hecho(revision, version + 1)
        conexion.execute(
            text(
                "UPDATE oferta SET version = version + 1 WHERE agencia_id = :agencia AND id = :id"
            ),
            {"agencia": acceso.agencia, "id": oferta},
        )
        return Hecho(revision, version + 1)

    return aplicar


def _argumentos(argumentos: Sequence[str]) -> argparse.Namespace:
    analizador = argparse.ArgumentParser(prog="python -m inmorural_api.ubicacion.permiso")
    acciones = analizador.add_subparsers(dest="accion", required=True)
    for accion, ayuda in (
        ("alta", "registra el permiso; la constancia entra por la entrada estándar"),
        ("baja", "da de baja el permiso; el motivo entra por la entrada estándar"),
    ):
        parte = acciones.add_parser(accion, help=ayuda)
        for nombre in ("agencia", "revision", "persona"):
            parte.add_argument(f"--{nombre}", type=UUID, required=True)
        parte.add_argument("--version", type=int, required=True, help="versión de la oferta")
        parte.add_argument("--clave", type=UUID, required=True, help="la misma en cada reintento")
        if accion == "alta":
            for nombre in ("desde", "hasta"):
                parte.add_argument(f"--{nombre}", required=True, help="fecha y hora con su zona")
    return analizador.parse_args(argumentos)


def _motivo(error: HTTPException) -> str:
    if isinstance(error, Conflicto):
        if error.version_actual is not None:
            return f"la oferta cambió: su versión es {error.version_actual}"
        return "esa clave ya se usó para otro pedido"
    if isinstance(error, ReglaIncumplida):
        return ", ".join(error.campos or ["regla"])
    return {403: "la persona no es encargada activa de esa agencia"}.get(
        error.status_code, "no existe en esa agencia"
    )


def correr(argumentos: Sequence[str], entrada: TextIO, escritura: Grupo) -> int:
    pedido: Alta | Baja
    a = _argumentos(argumentos)
    contenido = entrada.read().strip()
    try:
        if a.accion == "alta":
            pedido = Alta.model_validate(
                {"evidencia": contenido, "desde": a.desde, "hasta": a.hasta}
            )
        else:
            pedido = Baja.model_validate({"motivo": contenido})
        acceso = _acceso(escritura, a.agencia, a.persona)
        alta = a.accion == "alta"
        operacion = "OP_P_ALTA" if alta else "OP_P_BAJA"
        version = ejecutar(
            escritura,
            acceso,
            a.clave,
            # No es una respuesta HTTP: el comando queda sin código.
            Intencion(
                operacion,
                None,
                "permiso_precision_registrado" if alta else "permiso_precision_revocado",
                "revision",
            ),
            firma(operacion, pedido, a.revision, a.version),
            _efecto(acceso, a.revision, a.version, pedido),
            lambda _, hecho: hecho.version,
        )
    except ValidationError as error:
        # Solo los campos: el error completo repite lo que se escribió.
        campos = sorted({str(e["loc"][0]) if e["loc"] else "vigencia" for e in error.errors()})
        print(f"No se hizo nada. Revisá: {', '.join(campos)}", file=sys.stderr)
        return 1
    except HTTPException as error:
        print(f"No se hizo nada: {_motivo(error)}", file=sys.stderr)
        return 1
    except (SQLAlchemyError, CupoAgotado) as error:
        datos = datos_del_error(error)
        print(f"No se pudo confirmar. Repetí con la misma clave. {datos}", file=sys.stderr)
        return 1
    print(f"Listo. Versión de la oferta: {version}")
    return 0


def main() -> int:
    motor = crear_motor()
    try:
        grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
        return correr(sys.argv[1:], sys.stdin, grupo)
    finally:
        motor.dispose()


if __name__ == "__main__":
    sys.exit(main())
