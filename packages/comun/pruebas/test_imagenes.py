"""La copia de una foto no conserva metadatos, y solo se admiten JPEG y PNG reales."""

from io import BytesIO

import pytest
from PIL import Image, PngImagePlugin

from inmorural_comun.imagenes import (
    LIMITE_DE_BYTES,
    MAXIMO_DE_PIXELES,
    ImagenDemasiadoGrande,
    ImagenNoAdmitida,
    depurar,
    tipo_real,
)

SECRETO = "Autor Inventado, -34.6,-58.4"
ORIENTACION = 0x0112
DESCRIPCION = 0x010E


def jpeg(ancho: int = 40, alto: int = 20, orientacion: int | None = None) -> bytes:
    imagen = Image.new("RGB", (ancho, alto), (200, 30, 30))
    exif = Image.Exif()
    exif[DESCRIPCION] = SECRETO
    if orientacion:
        exif[ORIENTACION] = orientacion
    salida = BytesIO()
    imagen.save(salida, "JPEG", exif=exif, comment=SECRETO.encode())
    return salida.getvalue()


def png(modo: str = "RGB") -> bytes:
    imagen = Image.new(modo, (8, 8))
    texto = PngImagePlugin.PngInfo()
    texto.add_text("Author", SECRETO)
    salida = BytesIO()
    imagen.save(salida, "PNG", pnginfo=texto)
    return salida.getvalue()


@pytest.mark.parametrize(
    ("contenido", "tipo"),
    [
        (jpeg(), "image/jpeg"),
        (png(), "image/png"),
        (png("P"), "image/png"),
        (png("RGBA"), "image/png"),
    ],
)
def test_la_copia_no_lleva_metadatos(contenido: bytes, tipo: str) -> None:
    assert SECRETO.encode() in contenido
    copia, obtenido = depurar(contenido)
    assert obtenido == tipo == tipo_real(copia)
    assert SECRETO.encode() not in copia
    leida = Image.open(BytesIO(copia))
    assert not leida.getexif()
    assert not {"exif", "comment", "icc_profile", "xmp", "Author"} & set(leida.info)


def test_la_copia_aplica_la_orientacion_antes_de_quitarla() -> None:
    # 6: la cámara estaba girada; la foto se ve de pie.
    copia, _ = depurar(jpeg(40, 20, orientacion=6))
    assert Image.open(BytesIO(copia)).size == (20, 40)


def test_una_transparencia_se_conserva() -> None:
    copia, _ = depurar(png("RGBA"))
    assert Image.open(BytesIO(copia)).mode == "RGBA"


@pytest.mark.parametrize(
    "contenido",
    [
        b"",
        b"no soy una imagen",
        b"GIF89a\x01\x00\x01\x00\x00\x00\x00;",
        jpeg()[:200],  # cortado: el encabezado está, los píxeles no
        b"\x89PNG\r\n\x1a\n" + b"\x00" * 40,
    ],
)
def test_rechaza_lo_que_no_es_jpeg_ni_png_entero(contenido: bytes) -> None:
    with pytest.raises(ImagenNoAdmitida):
        tipo_real(contenido)


def test_rechaza_otro_formato_que_pillow_sabe_leer() -> None:
    salida = BytesIO()
    Image.new("RGB", (4, 4)).save(salida, "BMP")
    with pytest.raises(ImagenNoAdmitida):
        tipo_real(salida.getvalue())


def test_rechaza_lo_que_pasa_del_limite_de_bytes() -> None:
    with pytest.raises(ImagenDemasiadoGrande):
        tipo_real(png() + b"\x00" * LIMITE_DE_BYTES)


def test_rechaza_una_imagen_chica_que_se_descomprime_enorme() -> None:
    # Un PNG de pocos bytes que declara más píxeles que el máximo.
    lado = int(MAXIMO_DE_PIXELES**0.5) + 1
    encabezado = Image.new("1", (lado, lado))
    salida = BytesIO()
    encabezado.save(salida, "PNG")
    assert len(salida.getvalue()) < LIMITE_DE_BYTES
    with pytest.raises(ImagenDemasiadoGrande):
        tipo_real(salida.getvalue())
