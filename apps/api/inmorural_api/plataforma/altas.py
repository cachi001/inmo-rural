"""El alta de una inmobiliaria con su encargado, a mano o al aprobar una solicitud.

Los dos caminos comparten `dar_alta`:

1. Se busca el comando y se valida todo lo que se pueda.
2. Fuera de toda transacción se prepara la cuenta en Clerk.
3. Una sola transacción guarda el resto. Si falla no queda nada, y el reintento retoma la
   cuenta que ya se creó.
"""

from dataclasses import dataclass
from uuid import UUID, uuid4

from fastapi import HTTPException
from sqlalchemy import Connection, text

from inmorural_api.auth.acceso_temporal import (
    YA_ENTREGADA,
    Acceso,
    emitir,
    preparar_cuenta,
    reemplazar,
    registrar_persona,
    turno,
)
from inmorural_api.auth.cuentas import Cuentas
from inmorural_api.db import comandos
from inmorural_api.db.comandos import Pedido
from inmorural_api.errores import Conflicto
from inmorural_api.plataforma import consultas
from inmorural_api.plataforma.esquemas import (
    RESERVADOS,
    ZONA_HORARIA,
    AgenciaAdministrada,
    AltaAgencia,
    Solicitud,
)
from inmorural_comun.base import Grupo

OCUPADA = text("SELECT EXISTS (SELECT 1 FROM agencia WHERE slug = :slug)")
EXISTE = text("SELECT EXISTS (SELECT 1 FROM agencia WHERE id = :id)")
# `contacto` es de la versión anterior: obligatorio, y más corto que un correo.
CREAR_AGENCIA = text(
    "INSERT INTO agencia (id, slug, nombre, contacto, estado, zona_horaria, provincia_id,"
    " localidad_id, whatsapp, correo, matricula, direccion) VALUES (:id, :slug, :nombre,"
    " left(:correo, 150), 'activa', :zona_horaria, :provincia_id, :localidad_id, :whatsapp,"
    " :correo, :matricula, :direccion) ON CONFLICT DO NOTHING"
)
VINCULAR = text(
    "INSERT INTO membresia (agencia_id, id, persona_id, perfil, estado, cambio_por)"
    " VALUES (:agencia, :id, :persona, 'encargado', 'activa', :por)"
)
GUARDAR_APROBADA = text(
    "INSERT INTO solicitud_alta (id, estado, nombre, slug, provincia_id, localidad_id, whatsapp,"
    " correo, matricula, encargado_nombre, encargado_correo, resuelta_en, resuelta_por,"
    " agencia_id, encargado_id) VALUES (:id, 'aprobada', :nombre, :slug, :provincia_id,"
    " :localidad_id, :whatsapp, :correo, :matricula, :encargado_nombre, :encargado_correo, now(),"
    " :por, :agencia, :encargado)"
)
# Conserva el motivo de un rechazo anterior.
APROBAR = text(
    "UPDATE solicitud_alta SET estado = 'aprobada', version = version + 1, slug = :slug,"
    " resuelta_en = now(), resuelta_por = :por, agencia_id = :agencia, encargado_id = :encargado"
    " WHERE id = :id AND version = :version AND estado <> 'aprobada'"
)
ENCARGADO_INICIAL = text(
    "SELECT a.version, s.encargado_id, sujeto_del_encargado_inicial(a.id) AS sujeto"
    " FROM agencia a LEFT JOIN solicitud_alta s ON s.agencia_id = a.id WHERE a.id = :agencia"
)


@dataclass(frozen=True)
class Aprobacion:
    """La solicitud que se aprueba, con la versión que vio quien la resuelve."""

    solicitud: UUID
    version: int
    slug: str


@dataclass(frozen=True)
class Alta:
    agencia: AgenciaAdministrada
    solicitud: Solicitud
    acceso: Acceso


def dar_alta(
    plataforma: Grupo,
    lectura: Grupo,
    cuentas: Cuentas,
    *,
    emisor: str,
    pedido: Pedido,
    origen: AltaAgencia | Aprobacion,
) -> Alta:
    codigo = 201 if isinstance(origen, AltaAgencia) else 200
    with turno():
        with plataforma.transaccion(agencia=pedido.agencia, persona=pedido.persona) as conexion:
            if comandos.previo(conexion, pedido) is not None:
                return _alta(conexion, pedido.agencia, YA_ENTREGADA)
            datos = _datos(conexion, origen)
            if conexion.scalar(EXISTE, {"id": pedido.agencia}):
                raise HTTPException(409)
            if datos["slug"] in RESERVADOS or conexion.scalar(OCUPADA, datos):
                raise Conflicto(campos=["slug"])
        cuenta = preparar_cuenta(
            cuentas,
            lectura,
            emisor=emisor,
            correo=str(datos["encargado_correo"]),
            agencia=pedido.agencia,
            alta=pedido.clave,
        )
        with plataforma.transaccion(agencia=pedido.agencia, persona=pedido.persona) as conexion:
            # La tomó otra alta mientras respondía Clerk.
            if conexion.execute(CREAR_AGENCIA, datos | {"id": pedido.agencia}).rowcount == 0:
                raise Conflicto(campos=["slug"])
            encargado = registrar_persona(
                conexion, cuenta, emisor=emisor, nombre=str(datos["encargado_nombre"])
            )
            quienes = {"agencia": pedido.agencia, "por": pedido.persona}
            conexion.execute(VINCULAR, quienes | {"id": uuid4(), "persona": encargado})
            acceso = emitir(
                conexion, cuenta, agencia=pedido.agencia, persona=encargado, por=pedido.persona
            )
            quienes["encargado"] = encargado
            if isinstance(origen, Aprobacion):
                resuelta = {"id": origen.solicitud, "version": origen.version, "slug": origen.slug}
                # Otra persona la resolvió mientras respondía Clerk.
                if conexion.execute(APROBAR, quienes | resuelta).rowcount == 0:
                    raise HTTPException(409)
            else:
                conexion.execute(GUARDAR_APROBADA, datos | quienes | {"id": uuid4()})
            comandos.confirmar(
                conexion,
                pedido,
                tipo="agencia_creada",
                recurso="agencia",
                recurso_id=pedido.agencia,
                version=1,
                codigo=codigo,
            )
            # Se lee acá: si fallara después de guardar, se perdería la contraseña.
            return _alta(conexion, pedido.agencia, acceso)


def reemplazar_inicial(plataforma: Grupo, cuentas: Cuentas, pedido: Pedido) -> Acceso:
    """Otra contraseña temporal para el encargado inicial, si no cambió la que recibió."""
    with turno():
        with plataforma.transaccion(agencia=pedido.agencia, persona=pedido.persona) as conexion:
            if comandos.previo(conexion, pedido) is not None:
                return YA_ENTREGADA
            fila = conexion.execute(ENCARGADO_INICIAL, {"agencia": pedido.agencia}).one_or_none()
        if fila is None:
            raise HTTPException(404)
        if fila.sujeto is None:
            raise HTTPException(409)
        acceso = reemplazar(
            plataforma,
            cuentas,
            sujeto=fila.sujeto,
            agencia=pedido.agencia,
            persona=fila.encargado_id,
            por=pedido.persona,
        )
        # Va después: si se corta antes, el reintento genera otra en vez de perderla.
        with plataforma.transaccion(agencia=pedido.agencia, persona=pedido.persona) as conexion:
            comandos.confirmar(
                conexion,
                pedido,
                tipo="clave_reemplazada",
                recurso="persona",
                recurso_id=fila.encargado_id,
                version=fila.version,
            )
        return acceso


def _datos(conexion: Connection, origen: AltaAgencia | Aprobacion) -> dict[str, object]:
    if isinstance(origen, AltaAgencia):
        datos = origen.model_dump(exclude={"id", "encargado"})
        nombre, correo = origen.encargado.nombre, origen.encargado.correo
    else:
        solicitud = consultas.solicitud(conexion, origen.solicitud)
        if solicitud is None:
            raise HTTPException(404)
        if solicitud.version != origen.version or solicitud.estado == "aprobada":
            raise HTTPException(409)
        campos = {"nombre", "provincia_id", "localidad_id", "whatsapp", "correo", "matricula"}
        datos = solicitud.model_dump(include=campos)
        datos |= {"slug": origen.slug, "direccion": None, "zona_horaria": ZONA_HORARIA}
        nombre, correo = solicitud.encargado.nombre, solicitud.encargado.correo
    return datos | {"encargado_nombre": nombre, "encargado_correo": correo}


def _alta(conexion: Connection, id_: UUID, acceso: Acceso) -> Alta:
    agencia = consultas.agencia(conexion, id_)
    solicitud = consultas.solicitud(conexion, agencia=id_)
    if agencia is None or solicitud is None:
        raise HTTPException(404)
    return Alta(agencia, solicitud, acceso)
