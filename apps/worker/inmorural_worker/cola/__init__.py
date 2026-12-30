"""Cola de tareas: tomar una, prepararla y confirmarla una sola vez.

Quien toma una tarea tiene un plazo. Al vencer, otro puede retomarla con un número
de intento mayor, y el anterior ya no confirma. Los plazos usan la hora de la base.

Las agencias con tareas listas se turnan: lo que una acumula no demora a las demás (C-22c).
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Protocol
from uuid import UUID

from sqlalchemy import Connection, text
from sqlalchemy.exc import SQLAlchemyError

from inmorural_comun.base import CupoAgotado, Grupo
from inmorural_comun.telemetria import datos_del_error, registro, tramo_de_tarea
from inmorural_worker.cola.acceso import Revalidacion, SinAcceso, revalidar

# Valores iniciales, a confirmar con D02 y D08.
SEGUNDOS_POR_INTENTO = 120
SEGUNDOS_ANTES_DE_REINTENTAR = (30, 120, 600, 1800)
# El tope inicial de cada tarea, igual que en la base. Reintentar a mano suma otros tantos.
MAXIMO_DE_INTENTOS = len(SEGUNDOS_ANTES_DE_REINTENTAR) + 1
# Cuánto puede llevar lista sin que nadie la tome antes de avisar. A confirmar con D08.
SEGUNDOS_DE_ESPERA_PARA_AVISAR = 300


@dataclass(frozen=True)
class Trabajo:
    agencia: UUID
    id: UUID
    comando: UUID
    tipo: str
    recurso: UUID
    intento: int
    tope: int


class Tarea[Resultado](Protocol):
    """Lo que define cada tipo de tarea."""

    def preparar(self, trabajo: Trabajo) -> Resultado:
        """Hace lo lento, sin transacción abierta. Puede repetirse: no pisa a otro intento."""

    def confirmar(self, conexion: Connection, trabajo: Trabajo, resultado: Resultado) -> None:
        """Guarda el resultado. Se deshace si la tarea no queda completa."""


Tareas = Mapping[str, Tarea[Any]]


class ResultadoIncierto(Exception):
    """La tarea no puede saber si tuvo efecto: no se reintenta, la revisa una persona."""


@dataclass
class Vuelta:
    """Por dónde va la vuelta entre agencias. Vive en memoria: al reiniciar, empieza de nuevo."""

    ultima: UUID | None = None
    # Si la última búsqueda encontró una tarea, aunque no la haya podido tomar.
    encontro: bool = False


BUSCAR = text("SELECT agencia, trabajo FROM proximo_trabajo(CAST(:ultima AS uuid))")
# Cuánto lleva lista. Se mide antes de tomarla, porque al tomarla cambia la hora.
ESPERA = text("""
SELECT CAST(extract(epoch FROM clock_timestamp() - disponible_en) AS float8)
FROM trabajo WHERE id = :id
""")
# Las condiciones se vuelven a comprobar si otro cambió la fila mientras se esperaba.
TOMAR = text("""
UPDATE trabajo SET estado = 'procesando', intentos = intentos + 1,
  disponible_en = clock_timestamp() + make_interval(secs => :plazo)
WHERE id = :id AND estado IN ('pendiente', 'procesando')
  AND disponible_en <= clock_timestamp() AND intentos < tope
  AND EXISTS (SELECT FROM agencia WHERE agencia.id = agencia_id AND agencia.estado = 'activa')
RETURNING agencia_id, id, comando_id, tipo, recurso_id, intentos, tope
""")
# Cada intento terminó con el trabajador caído: nadie llegó a anotar la falla.
AGOTAR = text("""
UPDATE trabajo SET estado = 'revision'
WHERE id = :id AND estado IN ('pendiente', 'procesando')
  AND disponible_en <= clock_timestamp() AND intentos >= tope
RETURNING comando_id, intentos
""")
COMPLETAR = text("""
UPDATE trabajo SET estado = 'completo'
WHERE id = :id AND estado = 'procesando' AND intentos = :intento
  AND disponible_en > clock_timestamp()
  AND EXISTS (SELECT FROM agencia WHERE agencia.id = agencia_id AND agencia.estado = 'activa')
""")
DEVOLVER = text("""
UPDATE trabajo SET estado = :estado,
  disponible_en = clock_timestamp() + make_interval(secs => :espera)
WHERE id = :id AND estado = 'procesando' AND intentos = :intento
""")


def tomar(grupo: Grupo, agencia: UUID, id: UUID) -> Trabajo | None:
    """Toma la tarea si está disponible. Devuelve `None` si otro llegó antes."""
    valores = {"id": id, "plazo": SEGUNDOS_POR_INTENTO}
    with grupo.transaccion(agencia=agencia) as conexion:
        espera = conexion.scalar(ESPERA, {"id": id})
        fila = conexion.execute(TOMAR, valores).one_or_none()
        agotada = None if fila else conexion.execute(AGOTAR, valores).one_or_none()
    if agotada:
        registro.error(
            "Una tarea quedó en revisión",
            agencia=agencia,
            comando=agotada.comando_id,
            intento=agotada.intentos,
        )
    if fila and espera is not None and espera > SEGUNDOS_DE_ESPERA_PARA_AVISAR:
        registro.warning(
            "Una tarea esperó demasiado",
            agencia=agencia,
            comando=fila.comando_id,
            intento=fila.intentos,
        )
    return Trabajo(*fila) if fila else None


def atender_la_siguiente(
    grupo: Grupo,
    tareas: Tareas,
    modo: Revalidacion = Revalidacion.SOMBRA,
    vuelta: Vuelta | None = None,
) -> bool:
    """Atiende la tarea lista más antigua de la agencia que sigue en la vuelta.

    Devuelve `False` si no tomó ninguna.
    """
    vuelta = vuelta or Vuelta()
    vuelta.encontro = False
    with grupo.transaccion() as conexion:
        hallada = conexion.execute(BUSCAR, {"ultima": vuelta.ultima}).one_or_none()
    if hallada is None:
        return False
    # Antes de tomarla: una agencia cuyas tareas fallan o están agotadas también gasta su turno.
    vuelta.ultima, vuelta.encontro = hallada.agencia, True
    trabajo = tomar(grupo, hallada.agencia, hallada.trabajo)
    if trabajo is None:
        return False
    atender(grupo, trabajo, tareas, modo)
    return True


def atender(
    grupo: Grupo, trabajo: Trabajo, tareas: Tareas, modo: Revalidacion = Revalidacion.SOMBRA
) -> None:
    """Prepara y confirma una tarea tomada. No propaga sus errores."""
    datos = {"agencia": trabajo.agencia, "comando": trabajo.comando, "intento": trabajo.intento}
    with tramo_de_tarea(**datos):
        registro.info("Tarea tomada", **datos)
        try:
            tarea = tareas[trabajo.tipo]
            resultado = tarea.preparar(trabajo)
            with grupo.transaccion(agencia=trabajo.agencia) as conexion:
                # Primero la tarea: su fila queda tomada hasta guardar el efecto.
                vigente = conexion.execute(
                    COMPLETAR, {"id": trabajo.id, "intento": trabajo.intento}
                ).rowcount
                if vigente:
                    revalidar(
                        conexion,
                        modo,
                        agencia=trabajo.agencia,
                        comando=trabajo.comando,
                        intento=trabajo.intento,
                    )
                    tarea.confirmar(conexion, trabajo, resultado)
        except Exception as error:
            _devolver(grupo, trabajo, error, datos | datos_del_error(error))
        else:
            if vigente:
                registro.info("Tarea completa", **datos)
            else:
                registro.warning("El intento ya no estaba vigente y no se confirmó", **datos)


def _devolver(grupo: Grupo, trabajo: Trabajo, error: Exception, datos: dict[str, object]) -> None:
    quedan = trabajo.tope - trabajo.intento
    a_revision = quedan <= 0 or isinstance(error, (ResultadoIncierto, SinAcceso))
    # Por los que quedan y no por el número: después de un reintento, el número sigue subiendo.
    espera = 0 if a_revision else SEGUNDOS_ANTES_DE_REINTENTAR[-quedan]
    valores = {
        "id": trabajo.id,
        "intento": trabajo.intento,
        "estado": "revision" if a_revision else "pendiente",
        "espera": espera,
    }
    try:
        with grupo.transaccion(agencia=trabajo.agencia) as conexion:
            anotada = conexion.execute(DEVOLVER, valores).rowcount
    except SQLAlchemyError, CupoAgotado:
        # Sin base no se puede anotar. Vuelve a estar disponible cuando vence su plazo.
        registro.warning("La falla de una tarea no se pudo anotar", **datos)
        return
    if not anotada:
        registro.warning("Falló un intento que ya no estaba vigente", **datos)
    elif a_revision:
        registro.error("Una tarea quedó en revisión", **datos)
    else:
        registro.warning("Una tarea falló y se va a reintentar", **datos)
