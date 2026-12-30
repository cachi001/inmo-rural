"""Qué perfil puede pedir cada operación en su agencia.

Parte de `Definitiva/anexos/permisos.csv`, con el cambio M13: encargado es la columna R,
vendedor la columna O y colaborador, que es un asistente de la inmobiliaria, carga y
consulta: no envía a revisión, no publica, no responde consultas, no reserva ni vende.
Lo que no está
acá no lo puede pedir ningún perfil de agencia.
"""

from typing import Literal

Perfil = Literal["encargado", "vendedor", "colaborador"]
# «condicional»: se admite, y la operación además tiene que limitar qué hace ese perfil.
Permiso = Literal["si", "condicional"]


def _grupo(operaciones: str, **perfiles: Permiso) -> dict[str, dict[str, Permiso]]:
    return {operacion: perfiles for operacion in operaciones.split()}


PERMISOS: dict[str, dict[str, Permiso]] = {
    # La agencia en sí y la conciliación de lo que pidió uno mismo.
    **_grupo("E01_04 ET_01", encargado="si", vendedor="si", colaborador="si"),
    # Ver las propiedades con sus precios, y cargar borradores y fotos.
    **_grupo(
        "E02_01 E02_02 E02_03 E02_04 E02_05 E02_06 E02_08 E02_09 E02_11 E02_14"
        " E03_01 E07_01 E07_02 E07_03 E07_04",
        encargado="si",
        vendedor="si",
        colaborador="si",
    ),
    **_grupo(
        "E01_05 E01_12 E01_13 E01_18 E01_19 E02_10 E02_13 E05_03 E05_04"
        " E05_06 E05_07 E05_08 E07_05 E09_04",
        encargado="si",
    ),
    **_grupo(
        "E01_11 E04_04 E04_05 E04_06 E05_01 E05_02 E05_05 E09_02 E09_05 E09_06",
        encargado="si",
        vendedor="si",
    ),
    # El vendedor envía a revisión; aprobar y rechazar es del encargado.
    **_grupo("E02_12", encargado="si", vendedor="condicional"),
    # Ubicación y contorno: confirmar es del encargado.
    **_grupo("E03_02 E03_03", encargado="si", vendedor="condicional", colaborador="condicional"),
}

# Operaciones de la plataforma (columna P): administra agencias, no su cartera.
DE_PLATAFORMA = frozenset(
    {"E01_02", "E01_03", "E01_04", "E01_15", "E01_16", "E01_17", "E01_21", "ET_01"}
)
