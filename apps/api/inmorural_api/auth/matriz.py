"""Qué perfil puede pedir cada operación. Copia de `Definitiva/anexos/permisos.csv`.

El anexo no entra en las imágenes; una prueba exige que las dos coincidan. Lo que
no está acá no lo puede pedir ningún perfil de agencia.
"""

from typing import Literal

Perfil = Literal["responsable", "operador", "soporte"]
# «condicional»: se admite, y la operación además tiene que limitar qué hace ese perfil.
Permiso = Literal["si", "condicional"]


def _grupo(operaciones: str, **perfiles: Permiso) -> dict[str, dict[str, Permiso]]:
    return {operacion: perfiles for operacion in operaciones.split()}


PERMISOS: dict[str, dict[str, Permiso]] = {
    **_grupo(
        "E01_04 E02_01 E02_02 E02_03 E02_04 E02_05 E02_06 E02_08 E02_09 E02_11 E02_14"
        " E03_01 E07_01 E07_02 E07_03 E07_04 ET_01",
        responsable="si",
        operador="si",
        soporte="si",
    ),
    **_grupo(
        "E01_05 E01_06 E01_07 E01_08 E01_09 E01_12 E01_13 E02_10 E02_13 E05_03 E05_04"
        " E05_06 E05_07 E05_08 E07_05",
        responsable="si",
    ),
    **_grupo(
        "E01_11 E04_04 E04_05 E04_06 E05_01 E05_02 E05_05",
        responsable="si",
        operador="si",
    ),
    **_grupo(
        "E02_12 E03_02 E03_03",
        responsable="si",
        operador="condicional",
        soporte="condicional",
    ),
}
