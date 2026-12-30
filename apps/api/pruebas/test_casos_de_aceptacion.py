import re
from pathlib import Path

PRUEBAS = Path(__file__).parent
RAIZ = Path(__file__).parents[3]


def test_cada_prueba_citada_en_los_casos_existe() -> None:
    texto = (PRUEBAS / "casos_de_aceptacion.md").read_text(encoding="utf-8")
    citadas = re.findall(r"`([\w./-]+\.(?:py|tsx?))::([^`]+)`", texto)
    assert citadas
    faltan = []
    for archivo, nombre in citadas:
        if archivo.startswith("web/"):
            ruta = RAIZ / "apps/web/pruebas" / archivo.removeprefix("web/")
            buscado = f'test("{nombre}"'
        else:
            ruta = (RAIZ if archivo.startswith("packages/") else PRUEBAS) / archivo
            buscado = f"def test_{nombre}("
        if buscado not in ruta.read_text(encoding="utf-8"):
            faltan.append(f"{archivo}::{nombre}")
    assert faltan == []
