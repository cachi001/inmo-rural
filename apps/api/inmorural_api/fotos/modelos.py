"""Lo que entra y sale de E07: los esquemas `Archivo`, `PaginaArchivo` y `PermisoArchivo`."""

from typing import Annotated, Literal
from uuid import UUID

from pydantic import Field

from inmorural_api.ofertas.modelos import VERSION_MAXIMA, Modelo, Pedido
from inmorural_api.tipos import Texto
from inmorural_comun.imagenes import Tipo

V = Annotated[int, Field(ge=1, le=VERSION_MAXIMA)]
EstadoDeArchivo = Literal["pendiente", "listo", "autorizado", "revocado", "fallido"]


class Archivo(Modelo):
    """Sin claves de almacenamiento ni evidencia: solo lo que hace falta para seguirlo."""

    id: UUID
    tipo: Tipo
    bytes: V
    estado: EstadoDeArchivo
    version: V
    nombre_original: Annotated[str, Field(min_length=1, max_length=255)] | None = None


class PaginaArchivo(Modelo):
    items: list[Archivo]
    recepcion_verificada: Literal[True] | None = None
    siguiente: Annotated[str, Field(min_length=1, max_length=150)] | None = None


class PermisoArchivo(Pedido):
    accion: Literal["autorizar", "revocar"]
    evidencia: Texto
