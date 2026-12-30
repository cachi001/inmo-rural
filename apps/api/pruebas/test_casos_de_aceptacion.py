import re
from pathlib import Path


def test_cada_prueba_citada_en_los_casos_existe() -> None:
    texto = Path(__file__).with_name("casos_de_aceptacion.md").read_text(encoding="utf-8")
    citadas = re.findall(r"`((?:db|acceso)/test_\w+\.py)::(\w+)`", texto)
    assert citadas
    pruebas = Path(__file__).parent
    faltan = [
        f"{archivo}::{nombre}"
        for archivo, nombre in citadas
        if f"def test_{nombre}(" not in (pruebas / archivo).read_text(encoding="utf-8")
    ]
    assert faltan == []
