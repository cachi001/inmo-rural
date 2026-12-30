"""Lo que hacen las personas en el ensayo de recuperación, por la API y con sesiones de ensayo.

Corre en la imagen de la API, en la red de entrada. Un paso por llamada; lo que un paso necesita del
anterior viaja en JSON por la entrada y la salida. Todo es inventado.
"""

import io
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any
from uuid import uuid4

import jwt
from PIL import Image

API = "http://api:8000/api/v1"
ORIGEN = sys.argv[2]
EMISOR = "https://identidad.ensayo.invalid"
CLAVE = Path("/ensayo/clerk_clave_privada").read_text(encoding="utf-8")
CONTENIDO = {
    "titulo": "Campo del ensayo",
    "zona": "Pergamino",
    "precio": {"modo": "informado", "importe": "7800.00", "moneda": "USD", "base": "ha"},
    "ofrecida_m2": "361000.0000",
    "pendientes": [],
}
PERMISO = {
    "decision": "autorizada",
    "evidencia": "Folio inventado",
    "confirmada_en": "2026-12-27T15:00:00Z",
}


def llamar(
    metodo: str,
    ruta: str,
    cuerpo: object = None,
    quien: str | None = None,
    **cabeceras: str,
) -> tuple[int, Any]:
    datos = cuerpo if isinstance(cuerpo, bytes) else json.dumps(cuerpo).encode()
    pedido = urllib.request.Request(  # noqa: S310 # dirección fija de la red interna
        API + ruta, data=None if cuerpo is None else datos, method=metodo
    )
    pedido.add_header("Content-Type", "application/json")
    if quien:
        ahora = int(time.time())
        sesion = {"iss": EMISOR, "sub": quien, "azp": ORIGEN}
        sesion |= {"iat": ahora - 60, "nbf": ahora - 60, "exp": ahora + 300}
        pedido.add_header("Authorization", f"Bearer {jwt.encode(sesion, CLAVE, algorithm='RS256')}")
        pedido.add_header("Idempotency-Key", str(uuid4()))
    for nombre, valor in cabeceras.items():
        pedido.add_header(nombre.replace("_", "-"), valor)
    try:
        with urllib.request.urlopen(pedido, timeout=20) as r:  # noqa: S310
            contenido = r.read()
            es_json = "json" in r.headers.get("Content-Type", "")
            return r.status, json.loads(contenido) if es_json else None
    except urllib.error.HTTPError as error:
        contenido = error.read()
        return error.code, json.loads(contenido) if contenido else None


def hecho(respuesta: tuple[int, Any], esperado: int = 200) -> Any:  # noqa: ANN401
    codigo, cuerpo = respuesta
    if codigo != esperado:
        sys.exit(f"Se esperaba {esperado} y dio {codigo}: {cuerpo}")
    return cuerpo


class Encargado:
    def __init__(self, sujeto: str) -> None:
        self.sujeto = sujeto
        (acceso,) = hecho(llamar("GET", "/me", quien=sujeto))["accesos"]
        self.raiz = f"/agencias/{acceso['agencia_id']}"

    def __call__(
        self, metodo: str, ruta: str, cuerpo: object = None, version: int | None = None, **mas: str
    ) -> tuple[int, Any]:
        if version is not None:
            mas["X_Version_Esperada"] = str(version)
        return llamar(metodo, self.raiz + ruta, cuerpo, self.sujeto, **mas)

    def oferta(self, id_: str) -> Any:  # noqa: ANN401
        return hecho(self("GET", f"/ofertas/{id_}"))

    def foto(self, revision: str) -> str:
        imagen = io.BytesIO()
        Image.effect_noise((320, 240), 40).convert("RGB").save(imagen, "JPEG")
        cargada = self(
            "POST", "/archivos", imagen.getvalue(), X_Revision_Id=revision, Content_Type="image/jpeg"
        )
        return str(hecho(cargada, 201)["id"])

    def publicar(self, referencia: str, *, con_foto: bool = False) -> dict[str, str]:
        bien = {"codigo": referencia, "tipo": "campo", "fuente": "Ensayo"}
        inmueble = hecho(self("POST", "/inmuebles", bien), 201)["id"]
        datos = {"inmueble_id": inmueble, "referencia": referencia, "operacion": "venta"}
        oferta = hecho(self("POST", "/ofertas", datos), 201)["id"]
        borrador = hecho(self("PUT", f"/ofertas/{oferta}/borrador", CONTENIDO, 1))
        revision, version = borrador["id"], borrador["version_oferta"]
        creada = {"oferta": oferta, "revision": revision}
        if con_foto:
            foto = self.foto(revision)
            for _ in range(60):
                archivo = hecho(self("GET", f"/archivos/{foto}"))
                if archivo["estado"] == "listo":
                    break
                time.sleep(1)
            autorizar = {"accion": "autorizar", "evidencia": "Folio inventado"}
            hecho(self("POST", f"/archivos/{foto}/permiso", autorizar, archivo["version"]))
            edicion = CONTENIDO | {"fotos": [foto]}
            version = hecho(self("PUT", f"/ofertas/{oferta}/borrador", edicion, version))[
                "version_oferta"
            ]
            creada["foto"] = foto
        ruta = f"/ofertas/{oferta}/revisiones/{revision}/difusion"
        version = hecho(self("PUT", ruta, PERMISO, version))["version_oferta"]
        for accion in ("enviar", "aprobar"):
            decision = {"revision_id": revision, "accion": accion}
            hecho(self("POST", f"/ofertas/{oferta}/revision", decision, version))
            version += 1
        return creada

    def retirar(self, oferta: str) -> None:
        datos = {"accion": "retirar", "motivo": "Ensayo"}
        version = self.oferta(oferta)["version"]
        hecho(self("POST", f"/ofertas/{oferta}/visibilidad", datos, version))

    def reservar(self, oferta: str) -> None:
        version = self.oferta(oferta)["version"]
        hecho(self("POST", f"/ofertas/{oferta}/reservas", {"confirmado": True}, version))

    def revocar_foto(self, foto: str) -> None:
        version = hecho(self("GET", f"/archivos/{foto}"))["version"]
        datos = {"accion": "revocar", "evidencia": "Ensayo"}
        hecho(self("POST", f"/archivos/{foto}/permiso", datos, version))

    def preparar(self, oferta: str) -> str:
        datos = {
            "oferta_id": oferta,
            "version_oferta": self.oferta(oferta)["version_comercial"],
        }
        return str(hecho(self("POST", "/preparaciones", datos), 201)["id"])


def preparar() -> dict[str, Any]:
    norte, sur = Encargado("encargado-norte"), Encargado("encargado-sur")
    return {
        "retirada": norte.publicar("r-retirada"),
        "reservada": norte.publicar("r-reservada"),
        "foto": norte.publicar("r-foto", con_foto=True),
        "sigue": norte.publicar("r-sigue", con_foto=True),
        "sur": sur.publicar("r-retirada"),
        "sur_sigue": sur.publicar("r-sigue"),
    }


def bajas(e: dict[str, Any]) -> dict[str, Any]:
    """Lo que la copia no va a tener. Antes, dos respuestas sobre la que se retira."""
    norte, sur = Encargado("encargado-norte"), Encargado("encargado-sur")
    norte.retirar(e["retirada"]["oferta"])
    norte.reservar(e["reservada"]["oferta"])
    norte.revocar_foto(e["foto"]["foto"])
    sur.retirar(e["sur"]["oferta"])
    vendedor = next(
        m
        for m in hecho(norte("GET", "/miembros"))["items"]
        if m["nombre"] == "Martín Sosa"
    )
    cambio = {"accion": "revocar", "motivo": "Ensayo"}
    hecho(norte("POST", f"/miembros/{vendedor['id']}/cambios", cambio, vendedor["version"]))
    return e | {"acceso": vendedor["id"]}


def respuestas(e: dict[str, Any]) -> dict[str, Any]:
    norte = Encargado("encargado-norte")
    preparada, habilitada = (norte.preparar(e["retirada"]["oferta"]) for _ in range(2))
    hecho(norte("POST", f"/preparaciones/{habilitada}/salida", {"accion": "copiar"}, 1))
    return e | {"preparada": preparada, "habilitada": habilitada}


def cerrado(e: dict[str, Any]) -> dict[str, Any]:
    """Con el panel abierto y lo público cerrado."""
    for ruta in (
        "/publico/ofertas",
        "/publico/ensayo-norte/ofertas",
        "/publico/ensayo-norte/ofertas/r-sigue",
        f"/publico/ensayo-norte/ofertas/r-sigue/imagenes/{e['sigue']['foto']}",
    ):
        hecho(llamar("GET", ruta), 503)
    norte = Encargado("encargado-norte")
    hecho(norte("GET", f"/preparaciones/{e['preparada']}"), 503)
    # La copia las trae a la vista: por eso hay que conciliar.
    if norte.oferta(e["retirada"]["oferta"])["visibilidad"] != "publicada":
        sys.exit("La copia ya tenía la baja: el ensayo no prueba nada")
    codigo, sesion = llamar("GET", "/me", quien="vendedor-norte")
    if codigo == 200 and sesion["accesos"]:
        sys.exit("Quien no tenía acceso entró al panel")
    return e


def conciliar(e: dict[str, Any]) -> dict[str, Any]:
    norte, sur = Encargado("encargado-norte"), Encargado("encargado-sur")
    # Tareas en la cola, con el trabajador detenido: una foto queda y la otra se revoca antes.
    casa = next(
        o for o in hecho(norte("GET", "/ofertas"))["items"] if o["referencia"] == "casa-1"
    )
    revision = hecho(norte("GET", f"/ofertas/{casa['id']}"))["revision_trabajo_id"]
    e |= {"en_cola": norte.foto(revision), "revocada_en_cola": norte.foto(revision)}
    norte.revocar_foto(e["revocada_en_cola"])
    norte.retirar(e["retirada"]["oferta"])
    norte.reservar(e["reservada"]["oferta"])
    norte.revocar_foto(e["foto"]["foto"])
    sur.retirar(e["sur"]["oferta"])
    return e


def abierto(e: dict[str, Any]) -> dict[str, Any]:
    norte = Encargado("encargado-norte")
    publico = "/publico/ensayo-norte/ofertas"
    ver = {x["referencia"] for x in hecho(llamar("GET", publico))["items"]}
    if ver != {"r-foto", "r-sigue", "campo-1"}:
        sys.exit(f"A la vista en Norte: {sorted(ver)}")
    ver = {x["referencia"] for x in hecho(llamar("GET", "/publico/ensayo-sur/ofertas"))["items"]}
    if ver != {"r-sigue", "campo-1"}:
        sys.exit(f"A la vista en Sur: {sorted(ver)}")
    hecho(llamar("GET", f"{publico}/r-retirada"), 410)
    hecho(llamar("GET", "/publico/ensayo-sur/ofertas/r-retirada"), 410)
    if hecho(llamar("GET", f"{publico}/r-reservada"))["estado"] != "reservada":
        sys.exit("La reservada se sigue ofreciendo")
    hecho(llamar("GET", f"{publico}/r-sigue/imagenes/{e['sigue']['foto']}"))
    codigo, _ = llamar("GET", f"{publico}/r-foto/imagenes/{e['foto']['foto']}")
    if codigo not in (404, 410):
        sys.exit(f"La foto revocada da {codigo}")
    for preparacion in (e["preparada"], e["habilitada"]):
        leida = hecho(norte("GET", f"/preparaciones/{preparacion}"))
        if leida["estado"] != "caducada" or {"texto", "url"} & set(leida):
            sys.exit("Una respuesta anterior a la baja sigue vigente")
        salida = f"/preparaciones/{preparacion}/salida"
        hecho(norte("POST", salida, {"accion": "copiar"}, leida["version"]), 409)
    for _ in range(60):
        estado = hecho(norte("GET", f"/archivos/{e['en_cola']}"))["estado"]
        if estado == "listo":
            break
        time.sleep(1)
    else:
        sys.exit(f"La tarea en cola no terminó: la foto está {estado}")
    if hecho(norte("GET", f"/archivos/{e['revocada_en_cola']}"))["estado"] != "revocado":
        sys.exit("La cola revivió una foto revocada")
    return e


if __name__ == "__main__":
    paso = {
        "bajas": bajas,
        "respuestas": respuestas,
        "cerrado": cerrado,
        "conciliar": conciliar,
        "abierto": abierto,
    }
    nombre = sys.argv[1]
    print(json.dumps(preparar() if nombre == "preparar" else paso[nombre](json.load(sys.stdin))))
