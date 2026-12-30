"""La barrera sobre la ubicación: qué revisión no se puede volver a mostrar.

No es una columna: sale del historial. Rige desde que se protege hasta que se muestra otra
revisión, así que aprobar, liberar una reserva o restaurar una copia no la levantan (C-13).
"""

from uuid import UUID, uuid4

from sqlalchemy import Connection, text

from inmorural_api.auth.dependencias import Acceso
from inmorural_api.ubicacion.consultas import sin_permiso

ULTIMA = text(
    "SELECT accion, revision_id FROM publicacion WHERE agencia_id = :agencia"
    " AND oferta_id = :oferta AND accion IN ('proteger_ubicacion', 'mostrar')"
    " ORDER BY version_resultado DESC LIMIT 1"
)
SIN_PERMISO = text(f"SELECT {sin_permiso(':agencia', ':revision')}")
EVENTO = text(
    "INSERT INTO publicacion (agencia_id, id, oferta_id, revision_id, accion, actor_id, motivo,"
    " version_resultado) VALUES (:agencia, :id, :oferta, :revision, 'proteger_ubicacion', :actor,"
    " :motivo, :version)"
)


def protegida(conexion: Connection, agencia: UUID, oferta: UUID) -> UUID | None:
    """La revisión que se protegió y sigue bajo la barrera."""
    ultima = conexion.execute(ULTIMA, {"agencia": agencia, "oferta": oferta}).one_or_none()
    if ultima is None or ultima.accion == "mostrar":
        return None
    revision: UUID = ultima.revision_id
    return revision


def perdio_el_permiso(conexion: Connection, agencia: UUID, revision: UUID | None) -> bool:
    """Es exacta y su permiso venció o se dio de baja."""
    return revision is not None and bool(
        conexion.scalar(SIN_PERMISO, {"agencia": agencia, "revision": revision})
    )


def proteger(
    conexion: Connection, acceso: Acceso, oferta: UUID, revision: UUID, version: int, motivo: str
) -> None:
    """Oculta y deja la barrera, en la transacción de quien llama. No consulta RN08."""
    conexion.execute(
        text(
            "UPDATE oferta SET visibilidad = 'oculta', version = :version,"
            " version_comercial = version_comercial + 1 WHERE agencia_id = :agencia AND id = :id"
        ),
        {"agencia": acceso.agencia, "id": oferta, "version": version},
    )
    conexion.execute(
        EVENTO,
        {
            "agencia": acceso.agencia,
            "id": uuid4(),
            "oferta": oferta,
            "revision": revision,
            "actor": acceso.membresia,
            "motivo": motivo,
            "version": version,
        },
    )
