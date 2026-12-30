"""Almacén privado de archivos, compatible con S3.

La API y el trabajador lo usan con la misma forma, `Almacen`. En las pruebas se reemplaza por un
doble en memoria. Las claves de acceso son secretos en archivos, como las de la base, y se leen
recién en el primer uso: el servicio arranca aunque el almacén no esté.

Ningún objeto es público: la cubeta no tiene sitio web ni lectura anónima, y lo que se sirve pasa
siempre por la API.
"""

import os
from collections.abc import Iterator
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path
from typing import Any, Protocol, cast
from uuid import UUID

import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

from inmorural_comun.secretos import leer_secreto

URL_POR_DEFECTO = "http://almacen:3900"
CUBETA_POR_DEFECTO = "inmorural-fotos"
REGION_POR_DEFECTO = "garage"
DIRECTORIO_DE_CLAVES = "/run/almacen"
INEXISTENTE = {"NoSuchKey", "404", "NotFound"}


class Almacen(Protocol):
    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        """Guarda o reemplaza el objeto. Volver a guardar lo mismo no cambia nada."""

    def leer(self, clave: str) -> bytes:
        """El contenido. Si no existe, `KeyError`."""

    def borrar(self, clave: str) -> None:
        """Borra el objeto. Si no existe, no hace nada."""

    def claves(self, prefijo: str = "") -> list[str]:
        """Las claves que empiezan con `prefijo`."""


class AlmacenNoDisponible(RuntimeError):
    """El almacén no respondió o rechazó el pedido. El mensaje no lleva claves ni contenido."""


class ObjetoInexistente(KeyError):
    """No hay un objeto con esa clave."""


@dataclass(frozen=True)
class AlmacenS3:
    url: str
    cubeta: str
    region: str = REGION_POR_DEFECTO
    claves_en: Path = field(default_factory=lambda: Path(DIRECTORIO_DE_CLAVES))

    @classmethod
    def desde_entorno(cls) -> AlmacenS3:
        return cls(
            url=os.environ.get("INMORURAL_ALMACEN_URL", URL_POR_DEFECTO),
            cubeta=os.environ.get("INMORURAL_ALMACEN_CUBETA", CUBETA_POR_DEFECTO),
            region=os.environ.get("INMORURAL_ALMACEN_REGION", REGION_POR_DEFECTO),
            claves_en=Path(os.environ.get("INMORURAL_ALMACEN_CLAVES", DIRECTORIO_DE_CLAVES)),
        )

    @cached_property
    def _cliente(self) -> Any:  # noqa: ANN401 # boto3 no publica sus tipos
        configuracion = Config(
            signature_version="s3v4",
            s3={"addressing_style": "path"},
            connect_timeout=3,
            read_timeout=15,
            retries={"max_attempts": 2, "mode": "standard"},
            # Solo las sumas que el pedido exige: no todos los compatibles admiten las nuevas.
            request_checksum_calculation="when_required",
            response_checksum_validation="when_required",
        )
        # EasyPanel nombra sus servicios con «_», que botocore rechaza: se crea el cliente con «-»
        # y cada pedido se firma y sale con el nombre real.
        aceptada = self.url.replace("_", "-")
        cliente = boto3.session.Session().client(
            "s3",
            endpoint_url=aceptada,
            region_name=self.region,
            aws_access_key_id=leer_secreto("almacen_clave_id", self.claves_en),
            aws_secret_access_key=leer_secreto("almacen_clave_secreta", self.claves_en),
            config=configuracion,
        )

        def usar_nombre_real(request: Any, **_: object) -> None:  # noqa: ANN401
            request.url = request.url.replace(aceptada, self.url, 1)

        if aceptada != self.url:
            cliente.meta.events.register("before-sign.s3", usar_nombre_real)
        return cliente

    def guardar(self, clave: str, contenido: bytes, tipo: str) -> None:
        try:
            self._cliente.put_object(
                Bucket=self.cubeta, Key=clave, Body=contenido, ContentType=tipo
            )
        except (BotoCoreError, ClientError) as error:
            raise AlmacenNoDisponible("No se pudo guardar el objeto") from error

    def leer(self, clave: str) -> bytes:
        try:
            respuesta = self._cliente.get_object(Bucket=self.cubeta, Key=clave)
            return cast(bytes, respuesta["Body"].read())
        except ClientError as error:
            if error.response.get("Error", {}).get("Code") in INEXISTENTE:
                raise ObjetoInexistente(clave) from None
            raise AlmacenNoDisponible("No se pudo leer el objeto") from error
        except BotoCoreError as error:
            raise AlmacenNoDisponible("No se pudo leer el objeto") from error

    def borrar(self, clave: str) -> None:
        try:
            self._cliente.delete_object(Bucket=self.cubeta, Key=clave)
        except (BotoCoreError, ClientError) as error:
            raise AlmacenNoDisponible("No se pudo borrar el objeto") from error

    def claves(self, prefijo: str = "") -> list[str]:
        try:
            return list(self._recorrer(prefijo))
        except (BotoCoreError, ClientError) as error:
            raise AlmacenNoDisponible("No se pudo listar el almacén") from error

    def _recorrer(self, prefijo: str) -> Iterator[str]:
        paginas = self._cliente.get_paginator("list_objects_v2")
        for pagina in paginas.paginate(Bucket=self.cubeta, Prefix=prefijo):
            for objeto in pagina.get("Contents", []):
                yield cast(str, objeto["Key"])


# Claves de las fotos. La API guarda el original y el trabajador deja la copia al lado: las dos
# dependen solo de la agencia, el archivo y su revisión de origen.
ORIGINAL = "original"
COPIA = "copia"


def clave_del_original(agencia: UUID, archivo: UUID, revision: UUID) -> str:
    return f"{agencia}/{archivo}/{revision}/{ORIGINAL}"


def clave_de_la_copia(agencia: UUID, archivo: UUID, revision: UUID) -> str:
    return f"{agencia}/{archivo}/{revision}/{COPIA}"
