"""Lo que entra y sale, igual a los esquemas del contrato."""

from typing import Annotated, Literal, Self
from uuid import UUID

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    model_validator,
)

Tipo = Literal["campo", "lote", "loteo", "casa", "departamento", "local"]
Operacion = Literal["venta", "alquiler"]
Visibilidad = Literal["borrador", "publicada", "oculta", "retirada"]
Disponibilidad = Literal["disponible", "reservada", "vendida", "alquilada"]
EstadoDeRevision = Literal[
    "borrador", "en_revision", "aprobada", "rechazada", "sustituida", "reemplazada"
]

VERSION_MAXIMA = 9007199254740991

Slug = Annotated[str, StringConstraints(max_length=40, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*\z")]
Corto = Annotated[str, StringConstraints(min_length=1, max_length=80)]
Linea = Annotated[str, StringConstraints(min_length=1, max_length=200)]
Destacado = Annotated[str, StringConstraints(min_length=1, max_length=150)]
Clave = Annotated[str, StringConstraints(min_length=1, max_length=150)]
Texto = Annotated[
    str, StringConstraints(min_length=1, max_length=500, pattern=r"[A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ]")
]
Importe = Annotated[str, StringConstraints(pattern=r"^(?!0\.00\z)(0|[1-9][0-9]{0,15})\.[0-9]{2}\z")]
Area = Annotated[str, StringConstraints(pattern=r"^(?!0\.0000\z)(0|[1-9][0-9]{0,13})\.[0-9]{4}\z")]


def _sin_nulos_ni_ceros(datos: object) -> None:
    """El contrato no admite `null`, y la base no admite el carácter cero."""
    # Con una pila y no con recursión: un cuerpo muy anidado no puede agotar la memoria de llamadas.
    pendientes = [datos]
    while pendientes:
        valor = pendientes.pop()
        if valor is None or (isinstance(valor, str) and "\x00" in valor):
            raise ValueError("valor no admitido")
        if isinstance(valor, dict):
            pendientes.extend(valor.values())
        if isinstance(valor, list):
            pendientes.extend(valor)


class Modelo(BaseModel):
    model_config = ConfigDict(extra="forbid", regex_engine="python-re")


class Pedido(Modelo):
    @model_validator(mode="before")
    @classmethod
    def revisar(cls, datos: object) -> object:
        _sin_nulos_ni_ceros(datos)
        return datos


class AltaBien(Pedido):
    codigo: Corto
    tipo: Tipo
    conjunto_id: UUID | None = None
    numero_lote: Corto | None = None
    fuente: Texto

    @model_validator(mode="after")
    def lote_completo(self) -> Self:
        if (self.conjunto_id is None) != (self.numero_lote is None):
            raise ValueError("conjunto_id y numero_lote van juntos")
        return self


class Bien(Modelo):
    id: UUID
    codigo: str
    tipo: Tipo
    conjunto_id: UUID | None = None
    numero_lote: str | None = None
    fuente: str


class CrearOferta(Pedido):
    inmueble_id: UUID
    referencia: Slug
    operacion: Operacion


class Pendiente(Pedido):
    modo: Literal["pendiente"]


class Consultar(Pedido):
    modo: Literal["consultar"]


class Monto(Pedido):
    modo: Literal["informado"]
    importe: Importe
    moneda: Literal["USD", "ARS"]
    base: Literal["total", "ha"]


Precio = Annotated[Pendiente | Consultar | Monto, Field(discriminator="modo")]


class Edicion(Pedido):
    titulo: Corto | None = None
    zona: Corto | None = None
    descripcion: Annotated[str, StringConstraints(min_length=1, max_length=2000)] | None = None
    precio: Precio
    ofrecida_m2: Area | None = None
    terreno_m2: Area | None = None
    cubierta_m2: Area | None = None
    financiacion: Linea | None = None
    destacados: Annotated[list[Destacado], Field(max_length=12)] | None = None
    # Hasta 30 (RN14). El tope lo aplica la API con 422, como las demás reglas de las fotos.
    fotos: list[UUID] | None = None
    pendientes: list[Clave]
    uso_actual: Linea | None = None
    acceso: Linea | None = None
    agua: Linea | None = None
    mejoras: Linea | None = None

    @model_validator(mode="after")
    def fotos_sin_repetir(self) -> Self:
        if self.fotos is not None and len(set(self.fotos)) != len(self.fotos):
            raise ValueError("fotos repetidas")
        return self


class Resumen(Modelo):
    tipo: Tipo
    portada_id: UUID | None = None
    difusion_solicitada_en: AwareDatetime | None = None
    estado: EstadoDeRevision | None = None
    titulo: str | None = None
    zona: str | None = None
    ofrecida_m2: str | None = None
    cubierta_m2: str | None = None
    loteo: str | None = None
    numero_lote: str | None = None
    precio: Precio | None = None


class Oferta(Modelo):
    id: UUID
    inmueble_id: UUID
    referencia: str
    operacion: Operacion
    version: int
    disponibilidad: Disponibilidad
    visibilidad: Visibilidad
    version_comercial: int
    revision_publica_id: UUID | None = None
    revision_trabajo_id: UUID | None = None
    origen_id: UUID | None = None
    resumen: Resumen | None = None


class PermisoDifusion(Pedido):
    """Lo que el encargado confirmó con el propietario sobre esta revisión (C-08)."""

    decision: Literal["autorizada", "bloqueada"]
    evidencia: Texto
    confirmada_en: AwareDatetime


class Revision(Modelo):
    id: UUID
    oferta_id: UUID
    numero: int
    version_oferta: int
    estado: EstadoDeRevision
    contenido: Edicion
    autorizacion: PermisoDifusion | None = None


class PaginaBien(Modelo):
    items: list[Bien]
    siguiente: str | None = None


class PaginaOferta(Modelo):
    items: list[Oferta]
    siguiente: str | None = None


class Resultado(Modelo):
    estado: Literal["pendiente", "confirmado", "rechazado"]
    operacion: str
    recurso_id: UUID | None = None
    codigo: int | None = None
    version_resultado: int | None = None
