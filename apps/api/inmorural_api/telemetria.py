"""Traza cada pedido. Usa la plantilla de la ruta, nunca la dirección pedida."""

from fastapi.routing import APIRoute
from opentelemetry.trace import StatusCode
from starlette.datastructures import Headers
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from inmorural_api.registro import PREFIJO
from inmorural_comun.telemetria import permitidos, registro, tramo_de_pedido

METODOS = {"GET", "HEAD", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"}


def _plantilla(pedido: Scope) -> str | None:
    ruta = pedido.get("route")
    if not isinstance(ruta, APIRoute):
        return None
    prefijo = PREFIJO if pedido["path"].startswith(f"{PREFIJO}/") else ""
    return ruta.path if ruta.path.startswith(PREFIJO) else prefijo + ruta.path


class TrazarPedidos:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        traceparent = Headers(scope=scope).get("traceparent") if scope["type"] == "http" else None
        # Los controles de estado internos no pasan por la entrada y se omiten.
        interno = traceparent is None and scope.get("path", "").startswith("/salud/")
        if scope["type"] != "http" or interno:
            await self.app(scope, receive, send)
            return
        # Un método inventado es texto libre del visitante.
        metodo = scope["method"] if scope["method"] in METODOS else "OTRO"
        datos: dict[str, object] = {"http.request.method": metodo}

        async def anotar(mensaje: Message) -> None:
            if mensaje["type"] == "http.response.start":
                datos["http.response.status_code"] = mensaje["status"]
            await send(mensaje)

        with tramo_de_pedido(metodo, traceparent) as tramo:
            try:
                await self.app(scope, receive, anotar)
            finally:
                if plantilla := _plantilla(scope):
                    datos["http.route"] = plantilla
                    tramo.update_name(f"{metodo} {plantilla}")
                tramo.set_attributes(permitidos(datos))
                if int(str(datos.get("http.response.status_code", 500))) >= 500:
                    tramo.set_status(StatusCode.ERROR)
                registro.info("Pedido atendido", **datos)
