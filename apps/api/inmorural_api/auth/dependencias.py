"""El control que usa cualquier pedido privado.

En una operación de agencia:

    acceso: Annotated[Acceso, Depends(exigir("E02_05"))]

La ruta tiene que llevar `{agenciaId}`. Recién con el `Acceso` se abre la transacción
de esa agencia. Nada se guarda entre pedidos: una baja rige en el siguiente.

Con una contraseña temporal sin cambiar no se admite ninguna operación de este módulo.
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import text

from inmorural_api.auth.acceso_temporal import pendiente
from inmorural_api.auth.configuracion import ConfiguracionClerk
from inmorural_api.auth.matriz import DE_PLATAFORMA, PERMISOS, Perfil
from inmorural_api.auth.token import Identidad, TokenInvalido, verificar
from inmorural_api.db.grupos import Lectura

_portador = HTTPBearer(auto_error=False, scheme_name="ClerkSession")

PERSONA = text("SELECT persona_por_identidad(:emisor, :sujeto)")
ES_ADMINISTRADOR = text("SELECT es_administrador(:persona)")
VINCULO = text(
    "SELECT m.id, m.perfil, a.estado AS estado_de_agencia"
    " FROM membresia m JOIN agencia a ON a.id = m.agencia_id"
    " WHERE m.agencia_id = :agencia AND m.persona_id = :persona AND m.estado = 'activa'"
)


def _configuracion(request: Request) -> ConfiguracionClerk:
    configuracion: ConfiguracionClerk = request.app.state.clerk
    return configuracion


Configuracion = Annotated[ConfiguracionClerk, Depends(_configuracion)]


def _identidad(
    credenciales: Annotated[HTTPAuthorizationCredentials | None, Depends(_portador)],
    configuracion: Configuracion,
) -> Identidad:
    if credenciales is not None:
        try:
            return verificar(credenciales.credentials, configuracion)
        except TokenInvalido:
            pass
    raise HTTPException(401, headers={"WWW-Authenticate": "Bearer"})


IdentidadVerificada = Annotated[Identidad, Depends(_identidad)]


def _persona(identidad: IdentidadVerificada, lectura: Lectura) -> UUID:
    with lectura.transaccion() as conexion:
        persona: UUID | None = conexion.scalar(
            PERSONA, {"emisor": identidad.emisor, "sujeto": identidad.sujeto}
        )
    # Una identidad de Clerk sin persona local no tiene nada: no se la crea.
    if persona is None:
        raise HTTPException(403)
    return persona


Persona = Annotated[UUID, Depends(_persona)]


@dataclass(frozen=True)
class Acceso:
    """Lo que la persona puede hacer en este pedido."""

    agencia: UUID
    persona: UUID
    membresia: UUID
    perfil: Perfil
    # La operación tiene que aplicar además el límite de su perfil (ver `matriz.py`).
    condicional: bool


def exigir(operacion: str) -> Callable[..., Acceso]:
    """Comprueba vínculo activo, agencia activa, perfil y, si se exige, segundo factor."""
    # Falla al cargar el módulo si la operación no es de ningún perfil de agencia.
    admitidos = PERMISOS[operacion]

    def comprobar(
        agenciaId: UUID,
        identidad: IdentidadVerificada,
        persona: Persona,
        lectura: Lectura,
        configuracion: Configuracion,
    ) -> Acceso:
        with lectura.transaccion(agencia=agenciaId, persona=persona) as conexion:
            vinculo = conexion.execute(
                VINCULO, {"agencia": agenciaId, "persona": persona}
            ).one_or_none()
            falta_cambiar_clave = pendiente(conexion, persona) is not None
        # Igual que si la agencia no existiera: no se revela cuáles hay.
        if vinculo is None:
            raise HTTPException(404)
        perfil: Perfil = vinculo.perfil
        if falta_cambiar_clave:
            raise HTTPException(403)
        permiso = admitidos.get(perfil)
        if vinculo.estado_de_agencia != "activa" or permiso is None:
            raise HTTPException(403)
        if (
            configuracion.exigir_segundo_factor
            and perfil == "encargado"
            and not identidad.segundo_factor
        ):
            raise HTTPException(403)
        return Acceso(agenciaId, persona, vinculo.id, perfil, permiso == "condicional")

    return comprobar


def exigir_administrador(operacion: str) -> Callable[..., UUID]:
    """La persona administra la plataforma. Devuelve su identificador."""
    if operacion not in DE_PLATAFORMA:
        raise KeyError(operacion)

    def comprobar(
        identidad: IdentidadVerificada,
        persona: Persona,
        lectura: Lectura,
        configuracion: Configuracion,
    ) -> UUID:
        with lectura.transaccion(persona=persona) as conexion:
            administra = conexion.scalar(ES_ADMINISTRADOR, {"persona": persona})
            falta_cambiar_clave = pendiente(conexion, persona) is not None
        if not administra or falta_cambiar_clave:
            raise HTTPException(403)
        if configuracion.exigir_segundo_factor and not identidad.segundo_factor:
            raise HTTPException(403)
        return persona

    return comprobar
