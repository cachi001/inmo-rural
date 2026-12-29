"""Copia depurada de cada foto: la tarea `preparar_copia` (C-11a).

La API guarda el original en `<agencia>/<archivo>/<revisión de origen>/original` y encola la
tarea. Esta tarea lo lee, lo vuelve a codificar sin metadatos y deja la copia al lado, en
`.../copia`. La clave depende solo de la agencia, el archivo y su revisión de origen: si dos
intentos llegan a escribirla, queda una sola.

Al confirmar, el archivo tiene que seguir pendiente, con el mismo original y la misma revisión.
Si alguien lo revocó mientras tanto, la revocación gana: no se confirma y la copia se borra.
"""

from dataclasses import dataclass
from time import perf_counter
from uuid import UUID

from sqlalchemy import Connection, text

from inmorural_comun.almacen import ORIGINAL, Almacen, clave_de_la_copia
from inmorural_comun.base import Grupo
from inmorural_comun.imagenes import ImagenDemasiadoGrande, ImagenNoAdmitida, depurar
from inmorural_comun.telemetria import datos_del_error, registro
from inmorural_worker.cola import Trabajo

LEER = text(
    "SELECT estado, version, clave, copia, revision_origen_id FROM archivo"
    " WHERE agencia_id = :agencia AND id = :id FOR UPDATE"
)
ANOTAR = text(
    "UPDATE archivo SET estado = :estado, copia = :copia, version = version + 1"
    " WHERE agencia_id = :agencia AND id = :id AND estado = 'pendiente' AND version = :version"
)
USADAS = text("SELECT clave, copia FROM archivo WHERE agencia_id = :agencia")


@dataclass(frozen=True)
class Copia:
    """Lo que dejó un intento, para comprobarlo al confirmar."""

    original: str
    revision: UUID
    # Sin copia cuando el original no se puede decodificar: el archivo queda fallido.
    copia: str | None


class PrepararCopia:
    def __init__(self, almacen: Almacen) -> None:
        self.almacen = almacen

    def _original(self, trabajo: Trabajo) -> tuple[str, UUID]:
        prefijo = f"{trabajo.agencia}/{trabajo.recurso}/"
        for clave in self.almacen.claves(prefijo):
            revision, _, nombre = clave.removeprefix(prefijo).partition("/")
            if nombre == ORIGINAL:
                return clave, UUID(revision)
        # Se reintenta: si el registro existe, el original llegó antes de confirmarse.
        raise KeyError("falta el original")

    def preparar(self, trabajo: Trabajo) -> Copia:
        inicio = perf_counter()
        original, revision = self._original(trabajo)
        try:
            depurada, tipo = depurar(self.almacen.leer(original))
        except ImagenNoAdmitida, ImagenDemasiadoGrande:
            return Copia(original, revision, None)
        copia = clave_de_la_copia(trabajo.agencia, trabajo.recurso, revision)
        self.almacen.guardar(copia, depurada, tipo)
        registro.info(
            "Copia preparada",
            agencia=trabajo.agencia,
            comando=trabajo.comando,
            intento=trabajo.intento,
            duracion_ms=round((perf_counter() - inicio) * 1000),
        )
        return Copia(original, revision, copia)

    def confirmar(self, conexion: Connection, trabajo: Trabajo, resultado: Copia) -> None:
        de_archivo = {"agencia": trabajo.agencia, "id": trabajo.recurso}
        fila = conexion.execute(LEER, de_archivo).one_or_none()
        if (
            fila is None
            or fila.estado != "pendiente"
            or (fila.clave, fila.revision_origen_id) != (resultado.original, resultado.revision)
        ):
            registro.warning(
                "El archivo cambió mientras se preparaba la copia y no se confirmó",
                agencia=trabajo.agencia,
                comando=trabajo.comando,
            )
            # Nunca la copia que otro intento ya dejó registrada.
            if fila is None or fila.copia != resultado.copia:
                self._descartar(trabajo, resultado)
            return
        conexion.execute(
            ANOTAR,
            de_archivo
            | {
                "estado": "listo" if resultado.copia else "fallido",
                "copia": resultado.copia,
                "version": fila.version,
            },
        )

    def _descartar(self, trabajo: Trabajo, resultado: Copia) -> None:
        """La copia de un archivo revocado no se sirve nunca: se borra o queda como huérfana."""
        if resultado.copia is None:
            return
        try:
            self.almacen.borrar(resultado.copia)
        except Exception as error:
            registro.warning(
                "No se pudo borrar una copia descartada",
                agencia=trabajo.agencia,
                comando=trabajo.comando,
                **datos_del_error(error),
            )


def huerfanos(grupo: Grupo, almacen: Almacen, agencia: UUID) -> list[str]:
    """Objetos de la agencia que ningún archivo registra: cargas cortadas o copias descartadas.

    Una carga en curso también aparece hasta que se confirma: antes de borrar, dejar pasar un
    tiempo y volver a mirar.
    """
    with grupo.transaccion(agencia=agencia) as conexion:
        usadas = {
            clave
            for fila in conexion.execute(USADAS, {"agencia": agencia})
            for clave in (fila.clave, fila.copia)
            if clave
        }
    return sorted(clave for clave in almacen.claves(f"{agencia}/") if clave not in usadas)
