"""Qué hay que confirmar antes de reabrir una base restaurada (C-23).

La copia puede no tener las últimas bajas, y el sistema no puede saber cuáles faltan. Por eso se
lista **todo** lo que quedaría a la vista o con acceso, una persona marca cada renglón y se compara
con la base antes de abrir. Cada lectura fija la inmobiliaria y usa el rol limitado de la API, con
la seguridad por fila de siempre.
"""

import csv
import io
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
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
# También las reservadas y cerradas: su enlace sigue abriendo un aviso.
OFERTAS = text(
    "SELECT o.id, o.referencia, r.titulo, o.disponibilidad, o.revision_publica_id AS revision,"
    " r.precio_tipo, r.moneda, r.importe FROM oferta o"
    " JOIN revision r ON r.agencia_id = o.agencia_id AND r.id = o.revision_publica_id"
    " WHERE o.agencia_id = :agencia AND o.visibilidad = 'publicada' ORDER BY o.referencia"
)
_OFRECIDAS = (
    " JOIN oferta o ON o.agencia_id = {t}.agencia_id AND o.revision_publica_id = {t}.revision_id"
    " AND o.visibilidad = 'publicada' AND o.disponibilidad = 'disponible'"
)
FOTOS = text(
    "SELECT f.archivo_id AS id, o.referencia, f.posicion, a.copia FROM foto_revision f"  # noqa: S608
    f"{_OFRECIDAS.format(t='f')}"
    " JOIN archivo a ON a.agencia_id = f.agencia_id AND a.id = f.archivo_id"
    " WHERE f.agencia_id = :agencia AND a.estado = 'autorizado'"
    " ORDER BY o.referencia, f.posicion"
)
EXACTAS = text(
    "SELECT u.revision_id AS id, o.referencia FROM ubicacion u"  # noqa: S608
    f"{_OFRECIDAS.format(t='u')}"
    " WHERE u.agencia_id = :agencia AND u.precision = 'exacta'"
    f" AND NOT {sin_permiso('u.agencia_id', 'u.revision_id')} ORDER BY o.referencia"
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
                f"{f.titulo} · {f.disponibilidad} · {_precio(f.precio_tipo, f.moneda, f.importe)}",
                str(f.id),
                f"{f.disponibilidad}:{f.revision}",
            )
            for f in conexion.execute(OFERTAS, datos)
        ]
        renglones += [
            Renglon(slug, EXACTA, f.referencia.upper(), "Se ve el punto exacto", str(f.id))
            for f in conexion.execute(EXACTAS, datos)
        ]
        renglones += [
            Renglon(slug, FOTO, f.referencia.upper(), f"Foto {f.posicion}", str(f.id))
            for f in conexion.execute(FOTOS, datos)
        ]
        en_espera = conexion.scalar(EN_ESPERA, datos)
    renglones.append(
        Renglon(slug, TAREAS, "En espera", str(en_espera), "", decision="no hace falta")
    )
    return renglones


def fotos_ausentes(motor: Engine, almacen: Almacen, slug: str, agencia: UUID) -> list[str]:
    """Fotos a la vista cuya copia no está en el almacén: se subieron después del respaldo."""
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


# Comparación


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
            # Una reservada o vendida sigue teniendo enlace, pero ya no se ofrece.
            if actual.clase != OFERTA or actual.estado.startswith("disponible:"):
                faltan.append(f"{actual.nombre}: se anotó como baja y todavía no se cargó")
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
