"""Comparación entre las operaciones publicadas y el contrato aprobado."""

from typing import Any

from jsonschema import Draft202012Validator

PREFIJO = "/api/v1"
METODOS = {"get", "post", "put", "patch", "delete"}


def operaciones(documento: dict[str, Any], prefijo: str = "") -> set[tuple[str, str, str]]:
    return {
        (metodo, prefijo + ruta, operacion.get("operationId", ""))
        for ruta, metodos in documento["paths"].items()
        for metodo, operacion in metodos.items()
        if metodo in METODOS
    }


def fuera_del_contrato(
    publicado: dict[str, Any], contrato: dict[str, Any]
) -> set[tuple[str, str, str]]:
    propias = {o for o in operaciones(publicado) if o[1].startswith(PREFIJO)}
    return propias - operaciones(contrato, PREFIJO)


def validador(contrato: dict[str, Any], esquema: str) -> Draft202012Validator:
    return Draft202012Validator(
        {"$ref": f"#/components/schemas/{esquema}", "components": contrato["components"]},
        format_checker=Draft202012Validator.FORMAT_CHECKER,
    )
