"""Inventario reproducible. Regenera AC1.csv y Accesos.csv con Python 3.11+ y PyYAML."""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import runpy
import subprocess
import tomllib

import yaml

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]


def leer(nombre: str) -> str:
    return (RAIZ / nombre).read_text(encoding="utf-8-sig")


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=RAIZ)


def inventario() -> dict[str, object]:
    spec = importlib.util.spec_from_file_location("identificar", AQUI.parent / "UX-04/T24/identificar.py")
    if spec is None or spec.loader is None:
        raise RuntimeError("No se encontró el identificador de P01")
    origen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(origen)
    corte = origen.identificar()
    archivos = ["uv.lock", "pnpm-lock.yaml"]
    corte["dependencias"] = {
        archivo: {"sha256": hashlib.sha256((RAIZ / archivo).read_bytes()).hexdigest(),
                  "igual_a_base": git("show", "HEAD:" + archivo).decode().replace("\r\n", "\n")
                                  == leer(archivo)} for archivo in archivos
    }
    paquetes = tomllib.loads(leer("uv.lock"))["package"]
    npm = {f"{i}:{k}": v for i, doc in enumerate(yaml.safe_load_all(leer("pnpm-lock.yaml")))
           for k, v in doc["packages"].items()}
    externos = [v for v in paquetes if "registry" in v["source"]]
    corte["integridad"] = {
        "python_externos": len(externos), "npm_entradas": len(npm),
        "npm_sin_integridad": [k for k, v in npm.items()
                               if not v.get("resolution", {}).get("integrity")],
        "python_sin_hash": [p["name"] for p in externos
                              if not (p.get("wheels") or p.get("sdist"))
                              or not all(v.get("hash") for v in p.get("wheels", []))
                              or ("sdist" in p and "hash" not in p["sdist"])],
    }
    archivos = git("ls-files", "--cached", "--others", "--exclude-standard", "-z").decode().split("\0")
    elegibles = {p for p in archivos if p}
    cambios = set(git("diff", "--name-only", "-z", "HEAD").decode().split("\0"))
    cambios.update(git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0"))
    cambios.discard("")
    corte["cambios"] = {"plataforma": any(not re.match(
        r"^(knowledge-base|openspec|design-system)/|^[^/]+\.md$", nombre) for nombre in cambios),
        "archivos_del_proyecto": len(elegibles), "diferencias_locales": len(cambios)}
    corte["migraciones"] = sorted((RAIZ / "apps/api/inmorural_api/db/migraciones/versions").glob(
        "v[0-9][0-9][0-9][0-9]_*.py"))[-1].stem
    corte["portada"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in sorted((RAIZ / "apps/web/public/portada").glob("*.jpg"))}
    return corte


def matriz() -> list[list[str]]:
    filas = re.findall(r"^\| (E\d\d_\d\d) \| (Postergada|Opcional) \| ([^|]+) \|",
                       leer("Definitiva/03-Modulos.md"), re.MULTILINE)
    contrato = json.loads(leer("Definitiva/anexos/openapi.json"))
    rutas = {v["operationId"]: f"{metodo.upper()} {ruta}"
             for ruta, operaciones in contrato["paths"].items() for metodo, v in operaciones.items()
             if isinstance(v, dict) and "operationId" in v}
    manuales = {i for i, _, _ in filas if i in rutas}
    if len(set(i for i, _, _ in filas)) != 31 or len(filas) != 31 or manuales != {
        "E09_02", "E09_04", "E09_05", "E09_06"
    }:
        raise ValueError("Revisar cambios de alcance AC1")
    return [[i, estado, nombre, rutas.get(i, "Ausente"),
             "Manual según M27" if i in rutas else "Fuera del piloto",
             "Sin integración ni tarea externa", "db/test_ac1.py"] for i, estado, nombre in filas]


def accesos() -> list[list[str]]:
    """Respuestas esperadas de la dependencia de acceso probada con dos agencias."""
    permisos = runpy.run_path(str(RAIZ / "apps/api/inmorural_api/auth/matriz.py"))["PERMISOS"]
    respuestas = {None: "403", "si": "200", "condicional": "200 con condiciones"}
    perfiles = ("encargado", "vendedor", "colaborador")
    return [
        [op, *(respuestas[regla.get(p)] for p in perfiles), "404", "404",
         respuestas[regla.get("encargado")]]
        for op, regla in sorted(permisos.items())
    ]


if __name__ == "__main__":
    salida = inventario()
    filas = matriz()
    print(json.dumps(salida, ensure_ascii=False, indent=2))
    with (AQUI / "AC1.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";", lineterminator="\n")
        w.writerow(["ID", "Original", "Operación", "Ruta", "Alcance actual", "Trabajador", "Control"])
        w.writerows(filas)
    with (AQUI / "Accesos.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";", lineterminator="\n")
        w.writerow(["Operación", "Encargado en A", "Vendedor en A", "Colaborador en A",
                    "Encargado de A sin vínculo en B", "Vendedor de A sin vínculo en B",
                    "Colaborador de A encargado en B"])
        w.writerows(accesos())
