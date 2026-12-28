"""La sesión propia (E01_01) y el cambio de la contraseña temporal (E01_20)."""

from uuid import UUID

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field, SecretStr
from sqlalchemy import text

from inmorural_api.auth.acceso_temporal import CuentasDeLaApi, pendiente, turno
from inmorural_api.auth.cuentas import ClaveNoAdmitida
from inmorural_api.auth.dependencias import ES_ADMINISTRADOR, IdentidadVerificada, Persona
from inmorural_api.auth.matriz import Perfil
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.tipos import Entrada, EstadoClaveTemporal
from inmorural_comun.telemetria import registro

router = APIRouter(tags=["E01"])

# Sin agencia fijada, la base ya limita a lo propio y activo; se repite acá a propósito.
ACCESOS = text(
    "SELECT a.id AS agencia_id, a.slug, a.nombre, m.id AS membresia_id, m.perfil"
    " FROM membresia m JOIN agencia a ON a.id = m.agencia_id"
    " WHERE m.persona_id = :persona AND m.estado = 'activa' AND a.estado = 'activa'"
    " ORDER BY a.nombre, a.id"
)

QUITAR = text("DELETE FROM acceso_temporal WHERE persona_id = :persona AND vence_en = :vence")


class MiAcceso(BaseModel):
    model_config = ConfigDict(extra="forbid")

    agencia_id: UUID
    slug: str = Field(min_length=1, max_length=40, pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")
    nombre: str = Field(min_length=1, max_length=80)
    membresia_id: UUID
    perfil: Perfil


class Sesion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    persona_id: UUID
    es_administrador: bool
    accesos: list[MiAcceso]
    # Ausente si no hay nada que cambiar.
    clave_temporal: EstadoClaveTemporal | None = None


class CambiarClave(Entrada):
    # `SecretStr`: no aparece si el pedido termina en un registro o en un error.
    clave: SecretStr = Field(min_length=15, max_length=72)


@router.get("/me", operation_id="E01_01", response_model_exclude_none=True)
def mi_sesion(persona: Persona, lectura: Lectura, response: Response) -> Sesion:
    with lectura.transaccion(persona=persona) as conexion:
        filas = conexion.execute(ACCESOS, {"persona": persona}).mappings().all()
        administra = bool(conexion.scalar(ES_ADMINISTRADOR, {"persona": persona}))
        clave_temporal = pendiente(conexion, persona)
    response.headers["Cache-Control"] = "no-store"
    accesos = [MiAcceso.model_validate(dict(f)) for f in filas]
    return Sesion(
        persona_id=persona,
        es_administrador=administra,
        accesos=accesos,
        clave_temporal=clave_temporal.estado if clave_temporal else None,
    )


@router.put("/me/clave", operation_id="E01_20", status_code=204)
def elegir_clave(
    pedido: CambiarClave,
    identidad: IdentidadVerificada,
    persona: Persona,
    lectura: Lectura,
    escritura: Escritura,
    cuentas: CuentasDeLaApi,
    response: Response,
) -> None:
    response.headers["Cache-Control"] = "no-store"
    clave = pedido.clave.get_secret_value()
    with turno():
        with lectura.transaccion(persona=persona) as conexion:
            actual = pendiente(conexion, persona)
        if actual is None:
            raise HTTPException(409)
        # Un token anterior es de una sesión que ya se cerró: la abrió quien conocía la contraseña
        # reemplazada, y no puede elegir la definitiva.
        if identidad.emitido_en < actual.emitida_en:
            raise HTTPException(401, headers={"WWW-Authenticate": "Bearer"})
        # Quien dio el alta conoce la contraseña temporal, pero no recibe el correo: sin esto
        # podría completar el primer ingreso y quedarse con la cuenta.
        if not cuentas.correo_confirmado(identidad.sujeto):
            raise HTTPException(403)
        vencida = actual.estado == "vencida"
        if actual.es_la_temporal(clave):
            raise HTTPException(403 if vencida else 422)
        # Si repite la que ya tiene y no es la temporal, la eligió con «Olvidé mi contraseña»:
        # vale como definitiva, aunque la temporal haya vencido. Otra distinta, ya no.
        if vencida and not cuentas.es_la_actual(identidad.sujeto, clave):
            raise HTTPException(403)
        try:
            cuentas.cambiar_clave(identidad.sujeto, clave)
        except ClaveNoAdmitida:
            raise HTTPException(422) from None
        # Después del cambio, que cierra las sesiones: ya nadie puede agregar nada. Un correo o un
        # dispositivo de más le dejaría una entrada a quien conocía la contraseña temporal.
        if cuentas.tiene_otros_medios(identidad.sujeto):
            registro.warning("Primer ingreso con otros medios en la cuenta")
            raise HTTPException(422)
        # Solo quita la emisión que se leyó: otra réplica pudo reemplazarla.
        with escritura.transaccion(persona=persona) as conexion:
            datos = {"persona": persona, "vence": actual.vence_en}
            if conexion.execute(QUITAR, datos).rowcount == 0:
                raise HTTPException(409)
