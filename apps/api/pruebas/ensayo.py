"""Datos mínimos y conexiones para las pruebas con una base real."""

from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from uuid import UUID, uuid4

from sqlalchemy import Connection, Engine, text

from inmorural_comun.base import crear_motor

CrearBase = Callable[[], str]


@dataclass(frozen=True)
class Agencia:
    """Identificadores de los datos mínimos de una agencia."""

    id: UUID
    persona: UUID
    membresia: UUID
    inmueble: UUID
    oferta: UUID
    revision: UUID
    comando: UUID


DosAgencias = tuple[Agencia, Agencia]


@contextmanager
def abrir(usuario: str, clave: str, base: str, limite: int = 0) -> Iterator[Engine]:
    motor = crear_motor(
        usuario=usuario, clave=clave, base=base, limite_de_consulta=limite, limite_de_bloqueo=30_000
    )
    try:
        yield motor
    finally:
        motor.dispose()


def sembrar(
    conexion: Connection, referencia: str = "campo-1", perfil: str = "encargado"
) -> Agencia:
    """Crea una agencia con una oferta. Entra como superusuario, que no tiene límites de fila."""
    a = Agencia(*(uuid4() for _ in range(7)))
    valores = {**a.__dict__, "referencia": referencia, "perfil": perfil}
    valores["slug"] = f"ensayo-{a.id.hex[:12]}"
    for orden in (
        "INSERT INTO agencia (id, slug, nombre, contacto, estado, zona_horaria)"
        " VALUES (:id, :slug, 'Ensayo', 'canal', 'activa', 'America/Argentina/Cordoba')",
        "INSERT INTO persona (id, emisor, sujeto, nombre)"
        " VALUES (:persona, 'https://ensayo.invalid', CAST(:persona AS text), 'Persona')",
        "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
        " VALUES (:id, :membresia, :persona, :perfil, 'activa', :persona)",
        "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
        " VALUES (:id, :inmueble, 'campo', 'C-1', 'inventada')",
        "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
        " disponibilidad) VALUES (:id, :oferta, :inmueble, :referencia, 'venta', 'borrador',"
        " 'disponible')",
        "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id, precio_tipo)"
        " VALUES (:id, :revision, :oferta, 1, 'borrador', :membresia, 'pendiente')",
        "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado)"
        " VALUES (:id, :comando, :persona, :comando, 'E02_06', 'firma', 'pendiente')",
        "INSERT INTO actividad (agencia_id, id, comando_id, secuencia, tipo, recurso, recurso_id,"
        " ocurrido_en) VALUES (:id, :comando, :comando, 0, 'oferta_creada', 'oferta', :oferta,"
        " now())",
    ):
        conexion.execute(text(orden), valores)
    return a
