"""P01. Identifica la candidata local sin escribir en Git, leer secretos ni contactar un servidor."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[4]
ALCANCE = ["apps", "packages", "infra", ".github/workflows", "package.json", "pnpm-lock.yaml",
           "pnpm-workspace.yaml", "pyproject.toml", "uv.lock", "design-system/tokens.css",
           "design-system/assets", "Definitiva/anexos/openapi.json", "Definitiva/anexos/modelo.dbml"]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def identificar():
    archivos = git("ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", *ALCANCE)
    huella = sha256()
    cantidad = 0
    for ruta in sorted(set(archivos.split(b"\0")) - {b""}):
        archivo = ROOT / ruta.decode("utf-8")
        if archivo.is_symlink() or not archivo.is_file() or not archivo.resolve().is_relative_to(ROOT):
            raise ValueError("Revisar archivos borrados o enlaces en el alcance")
        if archivo.name.startswith(".env") or archivo.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}:
            continue
        huella.update(ruta + b"\0" + sha256(archivo.read_bytes()).digest())
        cantidad += 1
    return {"base": git("rev-parse", "HEAD").decode().strip(),
            "rama": git("branch", "--show-current").decode().strip(),
            "archivos": cantidad, "sha256_conjunto": huella.hexdigest(),
            "alcance": ALCANCE, "excluidos": "Archivos ignorados, .env*, .pem, .key, .p12 y .pfx."}


if __name__ == "__main__":
    print(json.dumps(identificar(), ensure_ascii=False, indent=2))
