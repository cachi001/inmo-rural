"""Lecturas de solicitudes e inmobiliarias, con páginas que no se corren al agregar filas."""

from base64 import urlsafe_b64decode, urlsafe_b64encode
from collections.abc import Sequence
from datetime import datetime
from typing import Any
from uuid import UUID

from fastapi.exceptions import RequestValidationError
from sqlalchemy import Connection, RowMapping, text

from inmorural_api.plataforma.esquemas import (
    AgenciaAdministrada,
    Encargado,
    FiltroDeAgencias,
    FiltroDeSolicitudes,
    Pagina,
    PaginaAgenciaAdministrada,
    PaginaSolicitud,
    Solicitud,
)

# Quien resolvió puede haber dejado de administrar: la base ya no da su nombre.
SOLICITUDES = text(
    "SELECT s.id, s.estado, s.version, s.nombre, s.slug, s.provincia_id, s.localidad_id,"
    " s.whatsapp, s.correo, s.matricula, s.encargado_nombre, s.encargado_correo, s.creado_en,"
    " s.resuelta_en, s.motivo, s.agencia_id, CASE WHEN s.resuelta_por IS NOT NULL THEN"
    " coalesce(left(nombre_de_administrador(s.resuelta_por), 80), 'Administración')"
    " END AS resuelta_por"
    " FROM solicitud_alta s"
    " WHERE (CAST(:id AS uuid) IS NULL OR s.id = :id)"
    " AND (CAST(:agencia AS uuid) IS NULL OR s.agencia_id = :agencia)"
    " AND (CAST(:estado AS text) IS NULL OR s.estado = :estado)"
    " AND (CAST(:desde AS timestamptz) IS NULL OR (s.creado_en, s.id) < (:desde, :desde_id))"
    " ORDER BY s.creado_en DESC, s.id DESC LIMIT :cantidad"
)
# El encargado inicial sale de la solicitud: plataforma no lee el equipo.
AGENCIAS = text(
    "SELECT a.id, a.slug, a.nombre, a.estado, a.version, a.provincia_id, a.localidad_id,"
    " a.whatsapp, a.correo, a.creado_en, s.encargado_nombre AS encargado,"
    " CASE WHEN a.estado = 'suspendida' THEN a.motivo_estado END AS motivo,"
    " CASE WHEN t.vence_en > now() THEN 'vigente' WHEN t.vence_en IS NOT NULL THEN 'vencida'"
    " END AS acceso_inicial"
    " FROM agencia a LEFT JOIN solicitud_alta s ON s.agencia_id = a.id"
    " LEFT JOIN acceso_temporal t ON t.persona_id = s.encargado_id AND t.agencia_id = a.id"
    " WHERE (CAST(:id AS uuid) IS NULL OR a.id = :id)"
    " AND (CAST(:estado AS text) IS NULL OR a.estado = :estado)"
    " AND (CAST(:desde AS timestamptz) IS NULL OR (a.creado_en, a.id) < (:desde, :desde_id))"
    " ORDER BY a.creado_en DESC, a.id DESC LIMIT :cantidad"
)
UNA = {"id": None, "agencia": None, "estado": None, "desde": None, "desde_id": None, "cantidad": 1}


def campo_invalido(campo: str, origen: str = "body") -> RequestValidationError:
    """Un 400 que nombra el campo, igual que los de formato."""
    return RequestValidationError([{"type": "value_error", "loc": (origen, campo), "msg": ""}])


def solicitud(
    conexion: Connection, id_: UUID | None = None, *, agencia: UUID | None = None
) -> Solicitud | None:
    """Por su identificador o por la inmobiliaria que creó."""
    buscada = {"id": id_, "agencia": agencia}
    fila = conexion.execute(SOLICITUDES, UNA | buscada).mappings().one_or_none()
    return None if fila is None else _solicitud(fila)


def agencia(conexion: Connection, id_: UUID) -> AgenciaAdministrada | None:
    fila = conexion.execute(AGENCIAS, UNA | {"id": id_}).mappings().one_or_none()
    return None if fila is None else _agencia(fila)


def listar_solicitudes(conexion: Connection, filtro: FiltroDeSolicitudes) -> PaginaSolicitud:
    filas = conexion.execute(SOLICITUDES, _valores(filtro, filtro.estado)).mappings().all()
    items = [_solicitud(f) for f in filas[: filtro.limite]]
    return PaginaSolicitud(items=items, siguiente=_siguiente(filas, filtro.limite))


def listar_agencias(conexion: Connection, filtro: FiltroDeAgencias) -> PaginaAgenciaAdministrada:
    filas = conexion.execute(AGENCIAS, _valores(filtro, filtro.estado)).mappings().all()
    items = [_agencia(f) for f in filas[: filtro.limite]]
    return PaginaAgenciaAdministrada(items=items, siguiente=_siguiente(filas, filtro.limite))


def _valores(pagina: Pagina, estado: str | None) -> dict[str, Any]:
    desde, desde_id = _leer_cursor(pagina.cursor) if pagina.cursor else (None, None)
    # Una fila de más indica si hay otra página.
    return {
        "id": None,
        "agencia": None,
        "estado": estado,
        "desde": desde,
        "desde_id": desde_id,
        "cantidad": pagina.limite + 1,
    }


def _siguiente(filas: Sequence[RowMapping], limite: int) -> str | None:
    if len(filas) <= limite:
        return None
    ultima = filas[limite - 1]
    return urlsafe_b64encode(f"{ultima['creado_en'].isoformat()}|{ultima['id']}".encode()).decode()


def _leer_cursor(cursor: str) -> tuple[datetime, UUID]:
    try:
        fecha, _, id_ = urlsafe_b64decode(cursor).decode().partition("|")
        desde = datetime.fromisoformat(fecha)
        if desde.tzinfo is None:
            raise ValueError
        return desde, UUID(id_)
    except ValueError:
        raise campo_invalido("cursor", "query") from None


def _solicitud(fila: RowMapping) -> Solicitud:
    datos = dict(fila)
    encargado = Encargado(
        nombre=datos.pop("encargado_nombre"), correo=datos.pop("encargado_correo")
    )
    datos["creada_en"] = datos.pop("creado_en")
    return Solicitud(**datos, encargado=encargado)


def _agencia(fila: RowMapping) -> AgenciaAdministrada:
    datos = dict(fila)
    del datos["creado_en"]
    return AgenciaAdministrada(**datos)
