"""RN08: qué dato falta, según el tipo, antes de publicar. No aprueba ni autoriza.

Respeta el contrato del laboratorio de ZEN (`Definitiva/laboratorio-zen/vigente-S6`), que
vuelve después del piloto: alcanza con pasar otro `motor`.
"""

from collections.abc import Callable
from typing import Literal, Self

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict, Field, model_validator
from pydantic.alias_generators import to_camel

from inmorural_comun.telemetria import datos_del_error, registro

VERSION = "RN08-S2.1"

Tipo = Literal["campo", "casa", "lote"]
Faltante = Literal["cubierta_m2", "fraccion_confirmada", "ofrecida_m2"]


class Hechos(BaseModel):
    """Lo único que ve la regla: ni agencia, ni precio, ni fotos, ni ubicación."""

    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        frozen=True,
        alias_generator=to_camel,
        validate_by_name=True,
    )

    tipo: Tipo
    medida_apta: bool
    fraccion_confirmada: bool

    @model_validator(mode="after")
    def _fraccion_solo_en_lote(self) -> Self:
        if self.fraccion_confirmada and self.tipo != "lote":
            raise ValueError("solo un lote tiene fracción")
        return self


class Resultado(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)

    decision: Literal["COMPLETAR", "CONFORME"]
    faltantes: list[Faltante] = Field(max_length=2)

    @model_validator(mode="after")
    def _coherente(self) -> Self:
        if len(set(self.faltantes)) != len(self.faltantes):
            raise ValueError("faltantes repetidos")
        if (self.decision == "COMPLETAR") != bool(self.faltantes):
            raise ValueError("la decisión no coincide con los faltantes")
        return self


Motor = Callable[[Hechos], object]


class ReglaNoDisponible(HTTPException):
    """La regla falló: la acción que depende de ella no sigue."""

    def __init__(self) -> None:
        super().__init__(503, headers={"Retry-After": "1"})


def _faltantes(hechos: Hechos) -> list[Faltante]:
    faltantes: list[Faltante] = []
    if hechos.tipo == "lote" and not hechos.fraccion_confirmada:
        faltantes.append("fraccion_confirmada")
    if not hechos.medida_apta:
        faltantes.append("cubierta_m2" if hechos.tipo == "casa" else "ofrecida_m2")
    return faltantes


def _en_python(hechos: Hechos) -> object:
    faltantes = _faltantes(hechos)
    return {"decision": "COMPLETAR" if faltantes else "CONFORME", "faltantes": faltantes}


def evaluar(
    tipo: Tipo, *, medida_apta: bool, fraccion_confirmada: bool, motor: Motor = _en_python
) -> Resultado:
    """Evalúa los datos ya confirmados.

    `medida_apta`: hay una medida positiva y confirmada de la clase que pide el tipo
    (cubierta en casa, ofrecida en campo y lote). El terreno o el contorno no la reemplazan.
    `fraccion_confirmada`: solo en lote; en los demás tipos es falsa.
    """
    try:
        hechos = Hechos(tipo=tipo, medida_apta=medida_apta, fraccion_confirmada=fraccion_confirmada)
        resultado = Resultado.model_validate(motor(hechos))
        # Un motor puede contestar con la forma correcta y aun así contradecir los hechos.
        if resultado.faltantes != _faltantes(hechos):
            raise ValueError("los faltantes no corresponden a los hechos")
        return resultado
    except Exception as error:
        registro.error("RN08 no respondió", **{"rn08.version": VERSION}, **datos_del_error(error))
        raise ReglaNoDisponible from error
