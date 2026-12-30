"""Deja el almacén listo y termina: nodo con capacidad, cubeta privada y una clave por servicio.

Se puede repetir: lo que ya está se conserva. Usa la API de administración de Garage, con el
token de su volumen. Las claves de la API y del trabajador las crea `preparar-claves` y acá
solo se importan, así nunca pasan por la configuración ni por el repositorio.
"""

import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ADMINISTRACION = os.environ.get("ALMACEN_ADMINISTRACION", "http://almacen:3903")
CUBETA = os.environ.get("ALMACEN_CUBETA", "inmorural-fotos")
CAPACIDAD = int(os.environ.get("ALMACEN_CAPACIDAD", str(20 * 1024**3)))
TOKEN = Path("/run/almacen/admin_token").read_text(encoding="utf-8").strip()
# `nombre:rw` lee y escribe; `nombre:r` solo lee, como los respaldos.
SERVICIOS = dict(
    par.split(":")
    for par in os.environ.get("ALMACEN_SERVICIOS", "api:rw,trabajador:rw,respaldo:r").split(",")
)


def pedir(metodo: str, ruta: str, cuerpo: object | None = None) -> Any:  # noqa: ANN401
    datos = None if cuerpo is None else json.dumps(cuerpo).encode()
    pedido = urllib.request.Request(  # noqa: S310 # dirección fija de la red interna
        ADMINISTRACION + ruta,
        data=datos,
        method=metodo,
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(pedido, timeout=10) as respuesta:  # noqa: S310
        texto = respuesta.read()
    return json.loads(texto) if texto else None


def existe(ruta: str) -> bool:
    try:
        pedir("GET", ruta)
    except urllib.error.HTTPError as error:
        if error.code in (400, 404):
            return False
        raise
    return True


def esperar() -> None:
    for _ in range(30):
        try:
            pedir("GET", "/v2/GetClusterStatus")
            return
        except OSError:
            time.sleep(1)
    sys.exit("El almacén no respondió")


def nodo() -> None:
    estado = pedir("GET", "/v2/GetClusterStatus")
    if any(n.get("role") for n in estado["nodes"]):
        print("Nodo del almacén: se conserva")
        return
    propio = estado["nodes"][0]["id"]
    rol = {"id": propio, "zone": "local", "capacity": CAPACIDAD, "tags": []}
    pedir("POST", "/v2/UpdateClusterLayout", {"roles": [rol]})
    version = pedir("GET", "/v2/GetClusterLayout")["version"] + 1
    pedir("POST", "/v2/ApplyClusterLayout", {"version": version})
    print("Nodo del almacén: asignado")


def cubeta() -> str:
    if not existe(f"/v2/GetBucketInfo?globalAlias={CUBETA}"):
        pedir("POST", "/v2/CreateBucket", {"globalAlias": CUBETA})
        print("Cubeta: creada")
    identificador: str = pedir("GET", f"/v2/GetBucketInfo?globalAlias={CUBETA}")["id"]
    return identificador


def clave(nombre: str, acceso: str, de_cubeta: str) -> None:
    carpeta = Path("/run/claves") / nombre
    propia = (carpeta / "almacen_clave_id").read_text(encoding="utf-8").strip()
    secreta = (carpeta / "almacen_clave_secreta").read_text(encoding="utf-8").strip()
    if not existe(f"/v2/GetKeyInfo?id={propia}"):
        datos = {"accessKeyId": propia, "secretAccessKey": secreta, "name": f"inmorural-{nombre}"}
        pedir("POST", "/v2/ImportKey", datos)
        print(f"Clave de {nombre}: importada")
    # Sobre esta cubeta, sin administrarla ni crear otras.
    permisos = {"read": True, "write": acceso == "rw", "owner": False}
    pedir(
        "POST",
        "/v2/AllowBucketKey",
        {"bucketId": de_cubeta, "accessKeyId": propia, "permissions": permisos},
    )


def main() -> None:
    esperar()
    nodo()
    de_cubeta = cubeta()
    for nombre, acceso in SERVICIOS.items():
        clave(nombre, acceso, de_cubeta)
    print("Almacén listo")


if __name__ == "__main__":
    main()
