"""Errores con el esquema `Fallo` del contrato."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict
from sqlalchemy.exc import OperationalError
from starlette.exceptions import HTTPException
from starlette.middleware.base import RequestResponseEndpoint
from starlette.responses import Response

from inmorural_api.auth.cuentas import CuentasNoDisponibles
from inmorural_api.limites.entrada import tipo_del_pedido
from inmorural_comun.base import CupoAgotado
from inmorural_comun.telemetria import datos_del_error, identificador_de_traza, registro

# Dominio reservado: identifica el tipo de error y no se consulta.
BASE_DE_TIPOS = "https://inmorural.invalid/errores/"

FALLOS: dict[int, tuple[str, str, str]] = {
    400: ("pedido_invalido", "Pedido inválido", "Revisá los datos enviados."),
    401: ("sin_identidad", "Falta iniciar sesión", "Iniciá sesión y volvé a intentar."),
    403: ("sin_permiso", "Sin permiso", "No tenés permiso para esta acción."),
    404: ("no_encontrado", "No encontrado", "No encontramos lo que buscás."),
    405: ("metodo_no_admitido", "Método no admitido", "Esta dirección no admite esa acción."),
    409: ("conflicto", "Los datos cambiaron", "Volvé a cargar los datos antes de seguir."),
    410: ("retirado", "Ya no está disponible", "Este contenido se retiró."),
    413: ("demasiado_grande", "Contenido demasiado grande", "Reducí el tamaño del envío."),
    415: ("formato_no_admitido", "Formato no admitido", "Enviá los datos en otro formato."),
    422: ("regla_incumplida", "No se puede completar", "Los datos no cumplen una regla."),
    429: ("demasiados_pedidos", "Demasiados pedidos", "Esperá un momento y volvé a intentar."),
    500: ("error_interno", "Error interno", "Algo falló de nuestro lado."),
    503: ("no_disponible", "Servicio no disponible", "Esperá unos segundos y volvé a intentar."),
}


class Fallo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    type: str
    title: str
    status: int
    code: str
    detail: str
    trace_id: str
    campos: list[str] | None = None
    version_actual: int | None = None


class Conflicto(HTTPException):
    """409 que informa la versión vigente o nombra el campo que choca.

    El campo, solo cuando saberlo no revela datos ajenos.
    """

    def __init__(self, version_actual: int | None = None, campos: list[str] | None = None) -> None:
        super().__init__(409)
        self.version_actual = version_actual
        self.campos = campos


class ReglaIncumplida(HTTPException):
    """422 que nombra lo que falta. Solo códigos de regla: nunca el contenido."""

    def __init__(self, campos: list[str] | None = None) -> None:
        super().__init__(422)
        self.campos = campos or None


def respuesta_de_fallo(
    estado: int,
    campos: list[str] | None = None,
    cabeceras: dict[str, str] | None = None,
    version_actual: int | None = None,
) -> JSONResponse:
    if estado not in FALLOS:
        estado = 500 if estado >= 500 else 400
    codigo, titulo, detalle = FALLOS[estado]
    fallo = Fallo(
        type=BASE_DE_TIPOS + codigo,
        title=titulo,
        status=estado,
        code=codigo,
        detail=detalle,
        trace_id=identificador_de_traza(),
        campos=campos,
        version_actual=version_actual,
    )
    return JSONResponse(
        fallo.model_dump(exclude_none=True),
        status_code=estado,
        headers=cabeceras,
        media_type="application/problem+json",
    )


async def _http(_: Request, error: Exception) -> Response:
    # El detalle original no se devuelve: puede contener información interna.
    if not isinstance(error, HTTPException):
        raise error
    cabeceras = dict(error.headers) if error.headers else None
    version = error.version_actual if isinstance(error, Conflicto) else None
    campos = error.campos if isinstance(error, Conflicto | ReglaIncumplida) else None
    return respuesta_de_fallo(
        error.status_code, campos=campos, cabeceras=cabeceras, version_actual=version
    )


async def _validacion(_: Request, error: Exception) -> Response:
    if not isinstance(error, RequestValidationError):
        raise error
    # `loc` empieza con el origen (body, query, path); interesa el campo.
    rutas = (".".join(str(parte) for parte in e["loc"][1:])[:150] for e in error.errors())
    campos = sorted({ruta for ruta in rutas if ruta})
    return respuesta_de_fallo(400, campos=campos or None)


async def _saturado(request: Request, _: Exception) -> Response:
    # Solo el tipo de pedido: ni la inmobiliaria ni la dirección.
    registro.warning("Cupo agotado", cupo=tipo_del_pedido(request).nombre)
    return respuesta_de_fallo(429, cabeceras={"Retry-After": "1"})


async def _sin_base(_: Request, error: Exception) -> Response:
    registro.error("La base no respondió", **datos_del_error(error))
    return respuesta_de_fallo(503, cabeceras={"Retry-After": "1"})


async def _sin_cuentas(_: Request, __: Exception) -> Response:
    registro.error("El proveedor de identidad no respondió")
    return respuesta_de_fallo(503, cabeceras={"Retry-After": "5"})


async def _inesperado(request: Request, siguiente: RequestResponseEndpoint) -> Response:
    try:
        return await siguiente(request)
    except Exception as error:
        respuesta = respuesta_de_fallo(500)
        # Solo el tipo: el mensaje y los parámetros pueden traer datos personales.
        registro.error("Falla no prevista", **datos_del_error(error))
        return respuesta


def instalar_errores(app: FastAPI) -> None:
    app.add_exception_handler(HTTPException, _http)
    app.add_exception_handler(RequestValidationError, _validacion)
    app.add_exception_handler(CupoAgotado, _saturado)
    app.add_exception_handler(OperationalError, _sin_base)
    app.add_exception_handler(CuentasNoDisponibles, _sin_cuentas)
    app.middleware("http")(_inesperado)
