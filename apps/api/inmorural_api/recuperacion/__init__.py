"""Qué hay que confirmar antes de reabrir una base restaurada (C-23).

La copia puede no tener las últimas bajas, y el sistema no puede saber cuáles faltan. Por eso se
lista **todo** lo que está a la vista o podría volver a verse sin otra aprobación, y quién tiene
acceso. Una persona marca cada renglón y se compara con la base antes de abrir. Cada lectura fija la
inmobiliaria y usa el rol limitado de la API, con la seguridad por fila de siempre.
"""

import csv
import io
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Any
from uuid import UUID

from sqlalchemy import Connection, Engine, text

from inmorural_api.ubicacion.consultas import sin_permiso
from inmorural_comun.almacen import Almacen
from inmorural_comun.base import Grupo

COLUMNAS = (
    "Inmobiliaria",
    "Clase",
    "Qué",
    "Detalle",
    "Decisión",
    "Quién",
    "Cuándo",
    "Id",
    "Estado",
)
SIGUE, BAJA = "sigue", "baja"
INMOBILIARIA, ACCESO, OFERTA, FOTO, EXACTA, TAREAS = (
    "inmobiliaria",
    "acceso",
    "oferta",
    "foto",
    "ubicación exacta",
    "tareas",
)
MOTIVO = "Acceso quitado antes de la recuperación, según la lista confirmada"
MOTIVO_DE_AGENCIA = "Sin confirmar en la recuperación"

INMOBILIARIAS = text("SELECT id, slug, nombre FROM agencia WHERE estado = 'activa' ORDER BY slug")
ACCESOS = text(
    "SELECT m.id, p.nombre, m.perfil FROM membresia m JOIN persona p ON p.id = m.persona_id"
    " WHERE m.agencia_id = :agencia AND m.estado = 'activa' ORDER BY p.nombre, m.id"
)
# Las publicadas, con las reservadas y cerradas, porque su enlace abre un aviso. Y las ocultas, que
# se pueden volver a mostrar.
OFERTAS = text(
    "SELECT o.id, o.referencia, r.titulo, o.visibilidad, o.disponibilidad,"
    " o.revision_publica_id AS revision, r.precio_tipo, r.moneda, r.importe FROM oferta o"
    " JOIN revision r ON r.agencia_id = o.agencia_id AND r.id = o.revision_publica_id"
    " WHERE o.agencia_id = :agencia AND o.visibilidad IN ('publicada', 'oculta')"
    " ORDER BY o.referencia"
)
# Lo de una reservada vuelve al liberarla y lo de una oculta al mostrarla, sin pasar por otra
# aprobación. Lo de una vendida o alquilada, no.
_PUEDEN_VERSE = (
    " JOIN oferta o ON o.agencia_id = {t}.agencia_id AND o.revision_publica_id = {t}.revision_id"
    " AND o.visibilidad IN ('publicada', 'oculta')"
    " AND o.disponibilidad IN ('disponible', 'reservada')"
)
FOTOS = text(
    "SELECT f.archivo_id AS id, o.referencia, o.visibilidad, o.disponibilidad, f.posicion,"  # noqa: S608
    f" a.copia FROM foto_revision f{_PUEDEN_VERSE.format(t='f')}"
    " JOIN archivo a ON a.agencia_id = f.agencia_id AND a.id = f.archivo_id"
    " WHERE f.agencia_id = :agencia AND a.estado = 'autorizado'"
    " ORDER BY o.referencia, f.posicion"
)
# La barrera de una protegida ya impide volver a mostrarla (visibilidad/barrera.py).
_PROTEGIDA = (
    "(SELECT p.accion = 'proteger_ubicacion' AND p.revision_id = o.revision_publica_id"
    " FROM publicacion p WHERE p.agencia_id = o.agencia_id AND p.oferta_id = o.id"
    " AND p.accion IN ('proteger_ubicacion', 'mostrar') ORDER BY p.version_resultado DESC LIMIT 1)"
)
EXACTAS = text(
    "SELECT u.revision_id AS id, o.referencia, o.visibilidad, o.disponibilidad FROM ubicacion u"  # noqa: S608
    f"{_PUEDEN_VERSE.format(t='u')}"
    " WHERE u.agencia_id = :agencia AND u.precision = 'exacta'"
    f" AND NOT {sin_permiso('u.agencia_id', 'u.revision_id')}"
    f" AND {_PROTEGIDA} IS NOT TRUE ORDER BY o.referencia"
)
# Las dos preguntan por el elemento y no por su oferta: una baja anotada tiene que estar cargada
# aunque hoy no se vea.
FOTOS_SIN_REVOCAR = text(
    "SELECT id FROM archivo WHERE agencia_id = :agencia AND id = ANY(:ids) AND estado <> 'revocado'"
)
EXACTAS_SIN_RETIRAR = text(
    "SELECT u.revision_id FROM ubicacion u"  # noqa: S608
    " JOIN revision r ON r.agencia_id = u.agencia_id AND r.id = u.revision_id"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " WHERE u.agencia_id = :agencia AND u.revision_id = ANY(:ids) AND o.visibilidad <> 'retirada'"
    f" AND NOT {sin_permiso('u.agencia_id', 'u.revision_id')} AND {_PROTEGIDA} IS NOT TRUE"
)
EN_ESPERA = text(
    "SELECT count(*) FROM trabajo WHERE agencia_id = :agencia AND estado <> 'completo'"
)
SUSPENDER = text(
    "UPDATE membresia SET estado = 'suspendida', motivo = :motivo, cambio_en = now(),"
    " cambio_por = :por, version = version + 1"
    " WHERE agencia_id = :agencia AND id = ANY(:ids) AND estado = 'activa' RETURNING id"
)
SUSPENDER_AGENCIA = text(
    "UPDATE agencia SET estado = 'suspendida', motivo_estado = :motivo, version = version + 1"
    " WHERE id = ANY(:ids) AND estado = 'activa' RETURNING id"
)


@dataclass(frozen=True)
class Renglon:
    """Algo que quedaría a la vista o con acceso, y qué se decidió."""

    inmobiliaria: str
    clase: str
    que: str
    detalle: str
    id: str
    # Lo que se confirmó: si cambia después, la decisión ya no vale.
    estado: str = ""
    decision: str = ""
    quien: str = ""
    cuando: str = ""

    @property
    def clave(self) -> tuple[str, str, str]:
        return self.inmobiliaria, self.clase, self.id

    @property
    def nombre(self) -> str:
        # El nombre de una persona no sale en la pantalla ni en el acta.
        que = f"un acceso ({self.id})" if self.clase == ACCESO else f"{self.clase} {self.que}"
        return f"{self.inmobiliaria}: {que}"


class ListaInvalida(RuntimeError):
    """El archivo no tiene la forma esperada. El mensaje no repite su contenido."""


class UnicoEncargado(RuntimeError):
    """Suspenderlo dejaría a la inmobiliaria sin nadie a cargo."""


# Lectura


def _grupo(motor: Engine) -> Grupo:
    return Grupo(motor, conexiones=1, cola=0, solo_lectura=False)


@contextmanager
def _como_api(motor: Engine, agencia: UUID, persona: UUID | None = None) -> Iterator[Connection]:
    with _grupo(motor).transaccion(agencia=agencia, persona=persona) as conexion:
        conexion.execute(text("SET LOCAL ROLE inmorural_api"))
        yield conexion


def inmobiliarias(motor: Engine) -> list[Renglon]:
    with _grupo(motor).transaccion() as conexion:
        filas = conexion.execute(INMOBILIARIAS).all()
    return [Renglon(f.slug, INMOBILIARIA, f.nombre, "Activa", str(f.id)) for f in filas]


def _precio(tipo: str, moneda: str | None, importe: object) -> str:
    return f"{moneda} {importe}" if tipo == "informado" else "a consultar"


def _situacion(fila: Any) -> str:  # noqa: ANN401
    return "oculta" if fila.visibilidad == "oculta" else str(fila.disponibilidad)


def lista(motor: Engine, slug: str, agencia: UUID) -> list[Renglon]:
    """Todo lo de una inmobiliaria que hay que confirmar, y cuántas tareas esperan."""
    datos = {"agencia": agencia}
    with _como_api(motor, agencia) as conexion:
        renglones = [
            Renglon(slug, ACCESO, f.nombre, f.perfil, str(f.id), f.perfil)
            for f in conexion.execute(ACCESOS, datos)
        ]
        renglones += [
            Renglon(
                slug,
                OFERTA,
                f.referencia.upper(),
                f"{f.titulo} · {_situacion(f)} · {_precio(f.precio_tipo, f.moneda, f.importe)}",
                str(f.id),
                f"{f.visibilidad}:{f.disponibilidad}:{f.revision}",
            )
            for f in conexion.execute(OFERTAS, datos)
        ]
        renglones += [
            Renglon(
                slug,
                EXACTA,
                f.referencia.upper(),
                f"Muestra el punto exacto · {_situacion(f)}",
                str(f.id),
            )
            for f in conexion.execute(EXACTAS, datos)
        ]
        renglones += [
            Renglon(
                slug,
                FOTO,
                f.referencia.upper(),
                f"Foto {f.posicion} · {_situacion(f)}",
                str(f.id),
            )
            for f in conexion.execute(FOTOS, datos)
        ]
        en_espera = conexion.scalar(EN_ESPERA, datos)
    renglones.append(
        Renglon(slug, TAREAS, "En espera", str(en_espera), "", decision="no hace falta")
    )
    return renglones


def fotos_ausentes(motor: Engine, almacen: Almacen, slug: str, agencia: UUID) -> list[str]:
    """Fotos de la lista cuya copia no está en el almacén: se subieron después del respaldo."""
    with _como_api(motor, agencia) as conexion:
        filas = conexion.execute(FOTOS, {"agencia": agencia}).all()
    if not filas:
        return []
    guardadas = set(almacen.claves(f"{agencia}/"))
    return [
        f"{slug}: falta en el almacén la foto {f.posicion} de {f.referencia.upper()}"
        for f in filas
        if f.copia not in guardadas
    ]


# Archivo


def _seguro(valor: str) -> str:
    """Que una planilla no lea un título como fórmula."""
    return f"'{valor}" if valor[:1] in ("=", "+", "-", "@", "\t") else valor


def escribir(renglones: Iterable[Renglon]) -> str:
    salida = io.StringIO()
    planilla = csv.writer(salida, delimiter=";", lineterminator="\n")
    planilla.writerow(COLUMNAS)
    for r in renglones:
        fila = (r.inmobiliaria, r.clase, r.que, r.detalle, r.decision, r.quien, r.cuando)
        planilla.writerow([_seguro(v) for v in fila] + [r.id, r.estado])
    return salida.getvalue()


def leer(contenido: str) -> dict[tuple[str, str, str], Renglon]:
    """Una o varias listas seguidas. Un renglón repetido con otra decisión es un error."""
    leidos: dict[tuple[str, str, str], Renglon] = {}
    for n, fila in enumerate(csv.reader(io.StringIO(contenido), delimiter=";"), start=1):
        valores = [v.replace("\ufeff", "").strip() for v in fila]
        if not any(valores) or tuple(valores) == COLUMNAS:
            continue
        if len(valores) != len(COLUMNAS):
            raise ListaInvalida(f"La línea {n} no tiene {len(COLUMNAS)} columnas separadas por «;»")
        inmobiliaria, clase, que, detalle, decision, quien, cuando, id_, estado = valores
        if clase == TAREAS:
            continue
        if decision.lower() not in ("", SIGUE, BAJA):
            raise ListaInvalida(f"En la línea {n}, la decisión tiene que ser «sigue» o «baja»")
        r = Renglon(inmobiliaria, clase, que, detalle, id_, estado, decision.lower(), quien, cuando)
        if leidos.setdefault(r.clave, r) != r:
            raise ListaInvalida(f"La línea {n} repite un renglón con otra decisión")
    return leidos


def sin_cargar(
    motor: Engine, slug: str, agencia: UUID, anotados: dict[tuple[str, str, str], Renglon]
) -> list[str]:
    """Fotos y ubicaciones anotadas como baja que siguen habilitadas, se vean hoy o no."""
    faltan: list[str] = []
    with _como_api(motor, agencia) as conexion:
        for clase, consulta in ((FOTO, FOTOS_SIN_REVOCAR), (EXACTA, EXACTAS_SIN_RETIRAR)):
            bajas = {
                r.id: r
                for r in anotados.values()
                if (r.inmobiliaria, r.clase, r.decision) == (slug, clase, BAJA)
            }
            datos = {"agencia": agencia, "ids": [UUID(id_) for id_ in bajas]}
            siguen = conexion.scalars(consulta, datos).all() if bajas else []
            faltan += [f"{bajas[str(id_)].nombre}: {SIN_CARGAR}" for id_ in siguen]
    return faltan


# Comparación

SIN_CARGAR = "se anotó como baja y todavía no se cargó"


def _exposicion(estado: str) -> int:
    """Cuánto se ve una oferta: una baja cargada siempre la deja más abajo que como estaba."""
    visibilidad, _, resto = estado.partition(":")
    if visibilidad == "oculta":
        return 1
    return {"disponible": 4, "reservada": 3}.get(resto.partition(":")[0], 2)


def diferencias(
    anotados: dict[tuple[str, str, str], Renglon], actuales: Iterable[Renglon]
) -> list[str]:
    """Por qué no se puede abrir con lo que hay ahora en la base. Vacía si coincide todo."""
    faltan: list[str] = []
    for actual in actuales:
        if actual.clase == TAREAS:
            continue
        anotado = anotados.get(actual.clave)
        if anotado is None:
            faltan.append(f"{actual.nombre}: no estaba en la lista, hay que confirmarlo")
        elif not anotado.decision:
            faltan.append(f"{actual.nombre}: falta decidir si sigue o se dio de baja")
        elif not (anotado.quien and anotado.cuando):
            faltan.append(f"{actual.nombre}: falta quién lo confirmó y cuándo")
        elif anotado.decision == BAJA:
            # Reservarla u ocultarla también es una baja. Las fotos y las ubicaciones exactas las
            # mira `sin_cargar`, que las busca aunque no estén en la lista de hoy.
            if actual.clase in (INMOBILIARIA, ACCESO) or (
                actual.clase == OFERTA and _exposicion(actual.estado) >= _exposicion(anotado.estado)
            ):
                faltan.append(f"{actual.nombre}: {SIN_CARGAR}")
        elif anotado.estado != actual.estado:
            faltan.append(f"{actual.nombre}: cambió después de confirmarlo")
    return faltan


# Cambios previos a abrir el panel


def _administrador(motor: Engine) -> UUID:
    with _grupo(motor).transaccion() as conexion:
        persona: UUID | None = conexion.scalar(
            text("SELECT persona_id FROM administrador ORDER BY creado_en, persona_id LIMIT 1")
        )
    if persona is None:
        raise ListaInvalida("No hay una cuenta de administración para firmar los cambios")
    return persona


def suspender_inmobiliarias(motor: Engine, ids: Iterable[UUID]) -> int:
    with _grupo(motor).transaccion() as conexion:
        datos = {"ids": list(ids), "motivo": MOTIVO_DE_AGENCIA}
        return len(conexion.execute(SUSPENDER_AGENCIA, datos).all())


def suspender_accesos(
    motor: Engine, slug: str, agencia: UUID, anotados: dict[tuple[str, str, str], Renglon]
) -> int:
    """Suspende a quienes se marcó como baja. Repetirlo no cambia nada y nunca reactiva."""
    por = _administrador(motor)
    with _como_api(motor, agencia, por) as conexion:
        # En fila con los cambios de equipo de la API.
        conexion.execute(
            text("SELECT 1 FROM agencia WHERE id = :agencia FOR UPDATE"), {"agencia": agencia}
        )
        activos = conexion.execute(ACCESOS, {"agencia": agencia}).all()
        marcados = {
            r.id
            for r in anotados.values()
            if (r.inmobiliaria, r.clase, r.decision) == (slug, ACCESO, BAJA)
        }
        quedan = [a for a in activos if str(a.id) not in marcados]
        if not any(a.perfil == "encargado" for a in quedan):
            raise UnicoEncargado(slug)
        ids = [a.id for a in activos if str(a.id) in marcados]
        datos = {"agencia": agencia, "ids": ids, "motivo": MOTIVO, "por": por}
        return len(conexion.execute(SUSPENDER, datos).all())
