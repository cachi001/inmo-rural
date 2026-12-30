from pathlib import Path
from typing import Any

import pytest

from inmorural_comun.almacen import AlmacenNoDisponible, AlmacenS3


@pytest.mark.parametrize("url", ["http://proyecto_almacen:3900", "http://almacen:3900"])
def test_los_pedidos_salen_al_nombre_configurado(tmp_path: Path, url: str) -> None:
    for nombre in ("almacen_clave_id", "almacen_clave_secreta"):
        (tmp_path / nombre).write_text("inventada", encoding="utf-8")
    almacen = AlmacenS3(url=url, cubeta="fotos", claves_en=tmp_path)
    enviados: list[str] = []

    def cortar(request: Any, **_: object) -> None:  # noqa: ANN401
        enviados.append(request.url)
        raise ConnectionError

    almacen._cliente.meta.events.register("before-send.s3", cortar)
    with pytest.raises((AlmacenNoDisponible, ConnectionError)):
        almacen.guardar("a", b"x", "image/png")
    assert enviados[0].startswith(f"{url}/fotos/a")
