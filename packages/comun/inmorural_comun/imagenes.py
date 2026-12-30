"""Fotos JPEG y PNG: reconocer el formato real y armar una copia sin metadatos.

El tipo sale del contenido, nunca de lo que declara quien lo envía. La copia se vuelve a codificar
desde los píxeles: no conserva EXIF, XMP, comentarios, perfiles ni bloques de texto, que pueden
llevar el autor, el equipo o el lugar donde se tomó.
"""

import warnings
from io import BytesIO
from typing import Literal

from PIL import Image, ImageOps

Tipo = Literal["image/jpeg", "image/png"]

LIMITE_DE_BYTES = 10 * 1024 * 1024
# Una foto de 48 MP entra; un archivo chico que se descomprime en gigabytes, no.
MAXIMO_DE_PIXELES = 50_000_000
CALIDAD_JPEG = 88
ADMITIDOS = ("JPEG", "PNG")
# MPO es un JPEG con imágenes extra (retrato o HDR de algunos celulares): vale la primera.
FORMATOS: dict[str, Tipo] = {"JPEG": "image/jpeg", "MPO": "image/jpeg", "PNG": "image/png"}
MODOS = {"image/jpeg": ("L", "RGB"), "image/png": ("L", "LA", "RGB", "RGBA")}
FALLAS = (OSError, SyntaxError, ValueError, Image.DecompressionBombError)


class ImagenNoAdmitida(ValueError):
    """No es un JPEG ni un PNG que se pueda decodificar entero."""


class ImagenDemasiadoGrande(ValueError):
    """Supera el límite de bytes o de píxeles."""


def _abrir(contenido: bytes) -> tuple[Image.Image, Tipo]:
    if len(contenido) > LIMITE_DE_BYTES:
        raise ImagenDemasiadoGrande
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            imagen = Image.open(BytesIO(contenido), formats=ADMITIDOS)
    except Image.DecompressionBombWarning, Image.DecompressionBombError:
        raise ImagenDemasiadoGrande from None
    except FALLAS:
        raise ImagenNoAdmitida from None
    tipo = FORMATOS.get(imagen.format or "")
    if tipo is None:
        raise ImagenNoAdmitida
    if imagen.width * imagen.height > MAXIMO_DE_PIXELES:
        raise ImagenDemasiadoGrande
    try:
        imagen.load()
    except FALLAS:
        raise ImagenNoAdmitida from None
    return imagen, tipo


def tipo_real(contenido: bytes) -> Tipo:
    """El tipo del contenido, si se puede decodificar entero."""
    return _abrir(contenido)[1]


def depurar(contenido: bytes) -> tuple[bytes, Tipo]:
    """Una copia con los mismos píxeles, en el mismo formato y sin ningún metadato."""
    imagen, tipo = _abrir(contenido)
    # Primero se aplica la orientación: después se pierde con el resto de los metadatos.
    imagen = ImageOps.exif_transpose(imagen)
    if imagen.mode.startswith("I;16"):
        # `convert` recorta a 255 en lugar de escalar y la foto sale blanca: se toma el byte alto.
        altos = imagen.tobytes("raw", "I;16B")[0::2]
        imagen = Image.frombytes("L", imagen.size, altos)
    if imagen.mode not in MODOS[tipo]:
        transparente = tipo == "image/png" and (
            "A" in imagen.getbands() or "transparency" in imagen.info
        )
        imagen = imagen.convert("RGBA" if transparente else "RGB")
    # Una imagen nueva, solo con los píxeles: `info` queda vacío.
    limpia = Image.frombytes(imagen.mode, imagen.size, imagen.tobytes())
    salida = BytesIO()
    if tipo == "image/jpeg":
        limpia.save(salida, "JPEG", quality=CALIDAD_JPEG)
    else:
        limpia.save(salida, "PNG")
    return salida.getvalue(), tipo
