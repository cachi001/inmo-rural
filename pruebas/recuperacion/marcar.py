"""Completa las listas como las devolvería cada encargado: `marcar.py <carpeta> <estado.json>`.

Todo «sigue», salvo lo que se dio de baja antes de la caída. Es lo único que en una recuperación
real hace una persona.
"""

import csv
import json
import sys
from pathlib import Path

carpeta, estado = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
BAJAS = {
    estado["acceso"],
    estado["retirada"]["oferta"],
    estado["reservada"]["oferta"],
    estado["foto"]["foto"],
    estado["sur"]["oferta"],
}
halladas = set()
for archivo in sorted(carpeta.glob("*.csv")):
    with archivo.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f, delimiter=";"))
    for fila in filas:
        if fila["Clase"] == "tareas":
            continue
        es_baja = fila["Id"] in BAJAS
        halladas |= {fila["Id"]} & BAJAS
        fila |= {"Decisión": "baja" if es_baja else "sigue", "Quién": "Ensayo", "Cuándo": "10:00"}
    # Como la guarda Excel: con la marca de UTF-8.
    with archivo.open("w", encoding="utf-8-sig", newline="") as f:
        planilla = csv.DictWriter(f, fieldnames=list(filas[0]), delimiter=";")
        planilla.writeheader()
        planilla.writerows(filas)
if halladas != BAJAS:
    sys.exit(f"Las listas no nombran {len(BAJAS - halladas)} de las bajas perdidas")
