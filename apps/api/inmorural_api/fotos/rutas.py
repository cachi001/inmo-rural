"""E07_01 a E07_05: recibir una foto, consultarla, ver su copia depurada, autorizarla y revocarla.

El original queda en el almacén privado y nunca sale por la API: solo se sirve la copia que
prepara el trabajador. Recibir guarda el objeto sin ninguna transacción abierta, para que un
almacén lento no ocupe las conexiones de escritura, y después registra archivo, comando y tarea en
la transacción del comando. Si esa transacción no se confirma, el objeto queda huérfano y lo
nombra `inmorural_worker.fotos.huerfanos`; repetir con la misma clave registra uno nuevo.
"""

import json
import re
import unicodedata
from hashlib import sha256
from typing import Annotated, Any
from urllib.parse import unquote
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Query, Request, Response
from fastapi.concurrency import run_in_threadpool
from sqlalchemy import Connection, Row, text
from sqlalchemy.exc import DBAPIError, OperationalError

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.fotos import asociar
from inmorural_api.fotos.modelos import Archivo, PaginaArchivo, PermisoArchivo
from inmorural_api.limites.tipos import ANALISIS
from inmorural_api.limites.turnos import Turnos
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import VERSION_MAXIMA
from inmorural_api.trabajos import encolar
from inmorural_comun.almacen import Almacen, clave_del_original
from inmorural_comun.base import CupoAgotado, Grupo
from inmorural_comun.imagenes import (
    LIMITE_DE_BYTES,
    ImagenDemasiadoGrande,
    ImagenNoAdmitida,
    Tipo,
    tipo_real,
)
from inmorural_comun.telemetria import datos_del_error, registro


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E07"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
RevisionDeOrigen = Annotated[UUID, Header(alias="X-Revision-Id")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]
Cursor = Annotated[str | None, Query(min_length=1, max_length=150, pattern=r"^[^\x00]*$")]
Limite = Annotated[int, Query(ge=1, le=100)]

MEDIOS = {"image/jpeg", "image/png"}
SIN_CACHE = {"Cache-Control": "no-store"}
# Lo que se lista: lo disponible y lo que espera su copia. Revocado sale de la lista.
LISTADOS = ("pendiente", "listo", "autorizado", "fallido")
CON_COPIA = ("listo", "autorizado")
DESDE = {"autorizar": ("listo",), "revocar": ("pendiente", "listo", "autorizado")}

# Una sola vez por pedido: la carga y la lectura del cuerpo usan el mismo control.
_puede_subir = exigir("E07_01")

# El último actor puede ser quien autorizó la imagen, no quien la subió.
CAMPOS_ARCHIVO = (
    "SELECT a.id, a.tipo, a.bytes, a.estado, a.version,"
    " CASE WHEN a.subido_por_id = :membresia AND a.estado <> 'revocado'"
    " THEN a.nombre_original END AS nombre_original"
)
ARCHIVO = text(f"{CAMPOS_ARCHIVO} FROM archivo a WHERE a.agencia_id = :agencia AND a.id = :id")
REVISION_DE_ORIGEN = (
    "SELECT r.estado, o.visibilidad, o.disponibilidad FROM revision r"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " WHERE r.agencia_id = :agencia AND r.id = :revision"
)
BORRADOR = text(REVISION_DE_ORIGEN)
BORRADOR_TOMADO = text(f"{REVISION_DE_ORIGEN} FOR SHARE OF r")
REGISTRAR = text(
    "INSERT INTO archivo (agencia_id, id, revision_origen_id, clave, tipo, bytes, actor_id,"
    " nombre_original, subido_por_id)"
    " VALUES (:agencia, :id, :revision, :clave, :tipo, :bytes, :actor, :nombre, :autor)"
)
# El comando que `ejecutar` dejó reservado en esta misma transacción.
COMANDO = text(
    "SELECT id FROM comando"
    " WHERE agencia_id = :agencia AND persona_id = :persona AND clave = :clave"
)
# Solo un comando confirmado de la propia persona puede acreditar la recepción.
# No inferir la relación por el nombre, tamaño ni posición en la galería.
RECEPCION = text(
    f"{CAMPOS_ARCHIVO} FROM comando c"
    " JOIN archivo a ON a.agencia_id = c.agencia_id AND a.id = c.recurso_id"
    " WHERE c.agencia_id = :agencia AND c.persona_id = :persona AND c.clave = :clave"
    " AND c.operacion = 'E07_01' AND c.estado = 'confirmado'"
    " AND a.revision_origen_id = :revision AND a.estado = ANY(:estados)"
)
# La revisión de origen identifica la oferta aunque la foto aún no esté elegida.
# El cursor pertenece al mismo ámbito incluso si su foto se revocó entre páginas.
DESDE_GALERIA = (
    " FROM archivo a"
    " WHERE a.agencia_id = :agencia AND a.estado = ANY(:estados)"
    " AND (CAST(:oferta AS uuid) IS NULL OR EXISTS (SELECT 1 FROM revision r"
    " WHERE r.agencia_id = a.agencia_id AND r.id = a.revision_origen_id"
    " AND r.oferta_id = CAST(:oferta AS uuid)))"
    " AND (CAST(:desde AS uuid) IS NULL OR (a.creado_en, a.id) > (SELECT creado_en, id FROM archivo"
    " WHERE agencia_id = :agencia AND id = CAST(:desde AS uuid)))"
    " ORDER BY a.creado_en, a.id LIMIT :limite"
)
PAGINA = text(CAMPOS_ARCHIVO + DESDE_GALERIA)
EXISTE = text(
    "SELECT 1 FROM archivo a WHERE a.agencia_id = :agencia AND a.id = :id"
    " AND (CAST(:oferta AS uuid) IS NULL OR EXISTS (SELECT 1 FROM revision r"
    " WHERE r.agencia_id = a.agencia_id AND r.id = a.revision_origen_id"
    " AND r.oferta_id = CAST(:oferta AS uuid)))"
)
CONTENIDO = text("SELECT tipo, estado, copia FROM archivo WHERE agencia_id = :agencia AND id = :id")
TOMAR = text(
    "SELECT estado, version FROM archivo WHERE agencia_id = :agencia AND id = :id FOR UPDATE"
)
AUTORIZAR = text(
    "UPDATE archivo SET estado = 'autorizado', derecho = :evidencia, actor_id = :actor,"
    " version = version + 1 WHERE agencia_id = :agencia AND id = :id"
)
REVOCAR = text(
    "UPDATE archivo SET estado = 'revocado', actor_id = :actor, version = version + 1"
    " WHERE agencia_id = :agencia AND id = :id"
)


def _almacen(request: Request) -> Almacen:
    almacen: Almacen = request.app.state.almacen
    return almacen


AlmacenPrivado = Annotated[Almacen, Depends(_almacen)]


def _proyectar(fila: Row[Any]) -> Archivo:
    return Archivo(
        id=fila.id,
        tipo=fila.tipo,
        bytes=fila.bytes,
        estado=fila.estado,
        version=fila.version,
        nombre_original=fila.nombre_original,
    )


def _leer(conexion: Connection, acceso: Acceso, archivo: UUID) -> Archivo:
    """De otra agencia o inexistente: 404."""
    valores = {"agencia": acceso.agencia, "membresia": acceso.membresia, "id": archivo}
    fila = conexion.execute(ARCHIVO, valores).one_or_none()
    if fila is None:
        raise HTTPException(404)
    return _proyectar(fila)


def _no_disponible(mensaje: str, error: Exception) -> HTTPException:
    registro.error(mensaje, **datos_del_error(error))
    return HTTPException(503, headers={"Retry-After": "1"})


# E07_01 ---------------------------------------------------------------------------------


async def _foto(request: Request, _: Annotated[Acceso, Depends(_puede_subir)]) -> bytes:
    """El cuerpo, recién con el permiso comprobado y sin pasar del límite."""
    medio = request.headers.get("content-type", "").split(";")[0].strip().lower()
    if medio not in MEDIOS:
        raise HTTPException(415)
    declarado = request.headers.get("content-length", "")
    if declarado.isdigit() and int(declarado) > LIMITE_DE_BYTES:
        raise HTTPException(413)
    recibido = bytearray()
    async for trozo in request.stream():
        recibido += trozo
        if len(recibido) > LIMITE_DE_BYTES:
            raise HTTPException(413)
    return bytes(recibido)


def _verificar_borrador(
    conexion: Connection, acceso: Acceso, revision: UUID, *, tomar: bool = False
) -> None:
    consulta = BORRADOR_TOMADO if tomar else BORRADOR
    fila = conexion.execute(
        consulta, {"agencia": acceso.agencia, "revision": revision}
    ).one_or_none()
    if fila is None:
        raise HTTPException(404)
    if fila.estado != "borrador":
        raise ReglaIncumplida(["revision_no_editable"])
    if fila.visibilidad == "retirada" or fila.disponibilidad in ("vendida", "alquilada"):
        raise ReglaIncumplida(["oferta_cerrada"])


def _recibir(
    conexion: Connection,
    acceso: Acceso,
    clave: UUID,
    archivo: UUID,
    revision: UUID,
    contenido: bytes,
    tipo: Tipo,
    nombre: str | None,
) -> Hecho:
    # De nuevo y con la fila tomada: la revisión pudo cerrarse mientras llegaba el objeto.
    _verificar_borrador(conexion, acceso, revision, tomar=True)
    objeto = clave_del_original(acceso.agencia, archivo, revision)
    conexion.execute(
        REGISTRAR,
        {
            "agencia": acceso.agencia,
            "id": archivo,
            "revision": revision,
            "clave": objeto,
            "tipo": tipo,
            "bytes": len(contenido),
            "nombre": nombre,
            "autor": acceso.membresia if nombre is not None else None,
            "actor": acceso.membresia,
        },
    )
    comando: UUID = conexion.execute(
        COMANDO, {"agencia": acceso.agencia, "persona": acceso.persona, "clave": clave}
    ).scalar_one()
    encolar(
        conexion, agencia=acceso.agencia, comando=comando, tipo="preparar_copia", recurso=archivo
    )
    return Hecho(archivo, 1)


def _analisis(request: Request) -> Turnos:
    turnos: Turnos = request.app.state.grupos.turnos[ANALISIS.nombre]
    return turnos


async def _reconocer(turnos: Turnos, agencia: UUID, contenido: bytes) -> Tipo:
    """Espera su turno sin ocupar un hilo: recién lo usa para decodificar."""
    try:
        async with turnos.tomar(str(agencia)):
            return await run_in_threadpool(tipo_real, contenido)
    except CupoAgotado:
        registro.warning("Cupo agotado", cupo=ANALISIS.nombre)
        raise HTTPException(503, headers={"Retry-After": "1"}) from None
    except ImagenDemasiadoGrande:
        raise HTTPException(413) from None
    except ImagenNoAdmitida:
        raise HTTPException(415) from None


def _guardar_original(
    lectura: Lectura,
    acceso: Acceso,
    clave: UUID,
    almacen: Almacen,
    revision: UUID,
    contenido: bytes,
    tipo: Tipo,
) -> UUID:
    """Deja el objeto antes de registrar: un registro nunca apunta a uno que no llegó.

    Una intención ya registrada no vuelve a subir nada: `ejecutar` devuelve lo que dejó.
    """
    archivo = uuid4()
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        intencion = {"agencia": acceso.agencia, "persona": acceso.persona, "clave": clave}
        if conexion.execute(COMANDO, intencion).first() is not None:
            return archivo
        _verificar_borrador(conexion, acceso, revision)
    try:
        almacen.guardar(clave_del_original(acceso.agencia, archivo, revision), contenido, tipo)
    except Exception as error:
        raise _no_disponible("El almacén no recibió la foto", error) from None
    return archivo


def _nombre_original(valor: str | None) -> str | None:
    """Solo una etiqueta. No se usa como ruta, clave de objeto ni dato de registro."""
    if valor is None:
        return None
    if len(valor) > 3060 or not valor.isascii() or re.search(r"%(?![0-9a-fA-F]{2})", valor):
        raise HTTPException(400)
    try:
        nombre = unquote(valor, encoding="utf-8", errors="strict")
    except UnicodeDecodeError:
        raise HTTPException(400) from None
    if (
        not nombre.strip()
        or len(nombre) > 255
        or nombre.strip() in {".", ".."}
        or "/" in nombre
        or chr(92) in nombre
        or re.match(r"^[a-zA-Z]:", nombre)
        or any(unicodedata.category(c) in {"Cc", "Cs", "Zl", "Zp"} for c in nombre)
        or any(
            unicodedata.bidirectional(c)
            in {"RLO", "LRO", "RLE", "LRE", "PDF", "LRI", "RLI", "FSI", "PDI"}
            for c in nombre
        )
    ):
        raise HTTPException(400)
    return nombre


@router.post("/archivos", operation_id="E07_01", status_code=201, response_model_exclude_none=True)
async def subir(
    acceso: Annotated[Acceso, Depends(_puede_subir)],
    contenido: Annotated[bytes, Depends(_foto)],
    lectura: Lectura,
    escritura: Escritura,
    almacen: AlmacenPrivado,
    clave: ClaveDeIntento,
    revision: RevisionDeOrigen,
    analisis: Annotated[Turnos, Depends(_analisis)],
    nombre_archivo: Annotated[str | None, Header(alias="X-Nombre-Archivo")] = None,
) -> Archivo:
    nombre = _nombre_original(nombre_archivo)
    tipo = await _reconocer(analisis, acceso.agencia, contenido)
    return await run_in_threadpool(
        _guardar, lectura, escritura, acceso, clave, almacen, revision, contenido, tipo, nombre
    )


def _guardar(
    lectura: Grupo,
    escritura: Grupo,
    acceso: Acceso,
    clave: UUID,
    almacen: Almacen,
    revision: UUID,
    contenido: bytes,
    tipo: Tipo,
    nombre: str | None = None,
) -> Archivo:
    # La revisión, el contenido y el destino: otra revisión con la misma clave da 409.
    partes = ["E07_01", str(acceso.agencia), str(revision), sha256(contenido).hexdigest()]
    huella = sha256(json.dumps(partes).encode()).hexdigest()
    try:
        archivo = _guardar_original(lectura, acceso, clave, almacen, revision, contenido, tipo)
        return ejecutar(
            escritura,
            acceso,
            clave,
            Intencion("E07_01", 201, "foto_recibida", "archivo"),
            huella,
            lambda conexion: _recibir(
                conexion, acceso, clave, archivo, revision, contenido, tipo, nombre
            ),
            lambda conexion, hecho: _leer(conexion, acceso, hecho.recurso_id),
        )
    except OperationalError:
        raise
    except DBAPIError as error:
        # No se sabe si quedó algo a medias en el almacén: se informa como incierto.
        raise _no_disponible("La base no registró la foto", error) from None


# E07_02 y E07_03 ------------------------------------------------------------------------


@router.get("/archivos", operation_id="E07_02", response_model_exclude_none=True)
def listar(
    acceso: Annotated[Acceso, Depends(exigir("E07_02"))],
    lectura: Lectura,
    ofertaId: UUID | None = None,
    cursor: Cursor = None,
    limite: Limite = 25,
    clave: Annotated[UUID | None, Header(alias="Idempotency-Key")] = None,
    revision: Annotated[UUID | None, Header(alias="X-Revision-Id")] = None,
) -> PaginaArchivo:
    if clave is not None or revision is not None:
        if clave is None or revision is None or ofertaId is not None or cursor is not None:
            raise HTTPException(400)
        with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
            fila = conexion.execute(
                RECEPCION,
                {
                    "agencia": acceso.agencia,
                    "persona": acceso.persona,
                    "membresia": acceso.membresia,
                    "clave": clave,
                    "revision": revision,
                    "estados": list(LISTADOS),
                },
            ).one_or_none()
        return PaginaArchivo(
            items=[_proyectar(fila)] if fila is not None else [], recepcion_verificada=True
        )
    try:
        desde = UUID(cursor) if cursor is not None else None
    except ValueError:
        raise HTTPException(400) from None
    valores = {
        "agencia": acceso.agencia,
        "oferta": ofertaId,
        "membresia": acceso.membresia,
        "estados": list(LISTADOS),
        "desde": desde,
        "limite": limite + 1,
    }
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        if desde is not None and conexion.scalar(EXISTE, {**valores, "id": desde}) is None:
            raise HTTPException(400)
        filas = conexion.execute(PAGINA, valores).all()
    items = [_proyectar(fila) for fila in filas[:limite]]
    siguiente = str(items[-1].id) if len(filas) > limite else None
    return PaginaArchivo(items=items, siguiente=siguiente)


@router.get("/archivos/{archivoId}", operation_id="E07_03", response_model_exclude_none=True)
def consultar(
    archivoId: UUID, acceso: Annotated[Acceso, Depends(exigir("E07_03"))], lectura: Lectura
) -> Archivo:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        return _leer(conexion, acceso, archivoId)


# E07_04 ---------------------------------------------------------------------------------


@router.get(
    "/archivos/{archivoId}/contenido",
    operation_id="E07_04",
    response_class=Response,
    responses={200: {"content": {"image/jpeg": {}, "image/png": {}}}},
)
def contenido(
    archivoId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E07_04"))],
    lectura: Lectura,
    almacen: AlmacenPrivado,
) -> Response:
    """Solo la copia depurada, y solo lista o autorizada. El original no sale nunca."""
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        fila = conexion.execute(
            CONTENIDO, {"agencia": acceso.agencia, "id": archivoId}
        ).one_or_none()
    if fila is None or fila.estado not in CON_COPIA or not fila.copia:
        raise HTTPException(404)
    try:
        copia = almacen.leer(fila.copia)
    except Exception as error:
        raise _no_disponible("El almacén no entregó la copia", error) from None
    return Response(copia, media_type=fila.tipo, headers=SIN_CACHE)


# E07_05 ---------------------------------------------------------------------------------


def _permitir(
    conexion: Connection, acceso: Acceso, archivo: UUID, esperada: int, pedido: PermisoArchivo
) -> Hecho:
    datos = {"agencia": acceso.agencia, "id": archivo, "actor": acceso.membresia}
    # Primero la oferta y después el archivo, como al guardar el borrador.
    asociar.tomar_oferta(conexion, acceso.agencia, archivo)
    # La fila queda tomada: el trabajador, que también la toma, confirma antes o ve la revocación.
    fila = conexion.execute(TOMAR, datos).one_or_none()
    if fila is None:
        raise HTTPException(404)
    if fila.version != esperada or fila.estado not in DESDE[pedido.accion]:
        raise Conflicto(fila.version)
    if pedido.accion == "autorizar":
        conexion.execute(AUTORIZAR, datos | {"evidencia": pedido.evidencia})
    else:
        conexion.execute(REVOCAR, datos)
        # En la misma operación: sale de todas las revisiones y caduca lo preparado.
        asociar.sacar_revocada(conexion, acceso.agencia, archivo)
    return Hecho(archivo, esperada + 1)


@router.post(
    "/archivos/{archivoId}/permiso", operation_id="E07_05", response_model_exclude_none=True
)
def permiso(
    archivoId: UUID,
    pedido: PermisoArchivo,
    acceso: Annotated[Acceso, Depends(exigir("E07_05"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Archivo:
    tipo = "foto_autorizada" if pedido.accion == "autorizar" else "foto_revocada"
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E07_05", 200, tipo, "archivo"),
        firma("E07_05", pedido, archivoId, version),
        lambda conexion: _permitir(conexion, acceso, archivoId, version, pedido),
        lambda conexion, hecho: _leer(conexion, acceso, hecho.recurso_id),
    )
