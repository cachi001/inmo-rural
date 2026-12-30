"""El turno de cada pedido. `registrar_modulos` lo pone antes que cualquier otro control."""

from collections.abc import AsyncIterator
from uuid import UUID

from fastapi import Depends, HTTPException, Request
from fastapi.security.utils import get_authorization_scheme_param

from inmorural_api.auth.token import TokenInvalido, verificar
from inmorural_api.limites.tipos import SIN_SESION, Tipo, tipo_de
from inmorural_api.limites.turnos import Turnos


def tipo_del_pedido(request: Request) -> Tipo:
    operacion = getattr(request.scope.get("route"), "operation_id", None)
    return tipo_de(operacion, request.method)


def _sujeto(request: Request) -> str:
    """Quién pide, con la sesión verificada y sin usar la base: sin sesión no se ocupa lugar."""
    esquema, credencial = get_authorization_scheme_param(request.headers.get("Authorization"))
    if esquema.lower() == "bearer" and credencial:
        try:
            return verificar(credencial, request.app.state.clerk).sujeto
        except TokenInvalido:
            pass
    raise HTTPException(401, headers={"WWW-Authenticate": "Bearer"})


def _agencia(request: Request, sujeto: str) -> str:
    """La inmobiliaria de la ruta. Sin ella (`/me`), cada persona cuenta por su lado."""
    valor = request.path_params.get("agenciaId")
    if valor is None:
        return f"persona:{sujeto}"
    try:
        return str(UUID(valor))
    except ValueError:
        # La validación lo rechaza después, con 400.
        return "invalida"


async def _turno(request: Request) -> AsyncIterator[None]:
    tipo = tipo_del_pedido(request)
    operacion = getattr(request.scope.get("route"), "operation_id", None)
    persona: str | None = None
    if operacion in SIN_SESION:
        agencia = str(request.path_params.get("slug", "solicitudes"))
    else:
        persona = _sujeto(request)
        agencia = _agencia(request, persona)
    turnos: dict[str, Turnos] = request.app.state.grupos.turnos
    async with turnos[tipo.nombre].tomar(agencia, persona):
        yield


# Se devuelve antes de enviar la respuesta: una conexión lenta del visitante no lo retiene.
TURNO = Depends(_turno, scope="function")
