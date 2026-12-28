"""Tipos de datos del contrato que comparten varios módulos."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints

LETRAS = "A-Za-z0-9ÁÉÍÓÚÜÑáéíóúüñ"

Nombre = Annotated[str, StringConstraints(min_length=1, max_length=80, pattern=f"[{LETRAS}]")]
Texto = Annotated[str, StringConstraints(min_length=1, max_length=500, pattern=f"[{LETRAS}]")]
Slug = Annotated[
    str, StringConstraints(min_length=1, max_length=40, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
]
Correo = Annotated[str, StringConstraints(max_length=254, pattern=r"^[^@\s]+@[^@\s]+$")]
Telefono = Annotated[
    str, StringConstraints(min_length=6, max_length=30, pattern=r"^[+(]?[0-9][0-9 ()-]*$")
]
Matricula = Annotated[str, StringConstraints(min_length=1, max_length=40, pattern="[A-Za-z0-9]")]
Direccion = Annotated[str, StringConstraints(min_length=1, max_length=150, pattern=f"[{LETRAS}]")]
ProvinciaId = Annotated[str, StringConstraints(pattern=r"^[0-9]{2}$")]
LocalidadId = Annotated[str, StringConstraints(pattern=r"^[0-9]{8,11}$")]
EstadoDeAgencia = Literal["activa", "suspendida"]
EstadoClaveTemporal = Literal["vigente", "vencida"]


class Modelo(BaseModel):
    """Rechaza campos no declarados, a la entrada y a la salida."""

    model_config = ConfigDict(extra="forbid")
