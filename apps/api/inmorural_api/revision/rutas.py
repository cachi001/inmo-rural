"""E02_10, E02_11, E02_12 y E02_14: permiso, vista previa, revisión e historial editorial.

Solo el encargado aprueba, devuelve, releva o da el permiso. Editar un borrador no cambia lo
publicado: la oferta sigue mostrando su revisión aprobada hasta que se apruebe otra (RN15).
"""

import os
from datetime import UTC, datetime, timedelta
from decimal import Decimal
from typing import Annotated, Any
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, Header, HTTPException, Query, Response
from sqlalchemy import Connection, Row, text

from inmorural_api.auth.dependencias import Acceso, exigir
from inmorural_api.db.grupos import Escritura, Lectura
from inmorural_api.errores import Conflicto, ReglaIncumplida
from inmorural_api.fotos import asociar
from inmorural_api.ofertas import consultas
from inmorural_api.ofertas.comandos import Hecho, Intencion, ejecutar, firma
from inmorural_api.ofertas.modelos import (
    VERSION_MAXIMA,
    Monto,
    Oferta,
    PermisoDifusion,
    Revision,
)
from inmorural_api.revision import faltantes
from inmorural_api.revision.modelos import (
    DecidirRevision,
    EventoEditorial,
    Ficha,
    PaginaEventoEditorial,
    ReciboRelevo,
    VistaPrevia,
)
from inmorural_api.ubicacion.consultas import publica, sin_permiso
from inmorural_api.visibilidad import barrera


def _sin_cache(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(prefix="/agencias/{agenciaId}", tags=["E02"], dependencies=[Depends(_sin_cache)])

ClaveDeIntento = Annotated[UUID, Header(alias="Idempotency-Key")]
VersionEsperada = Annotated[int, Header(alias="X-Version-Esperada", ge=1, le=VERSION_MAXIMA)]
# El historial se pagina por versión de la oferta, de la más nueva a la más vieja.
Cursor = Annotated[str | None, Query(min_length=1, max_length=16, pattern=r"^[1-9][0-9]*$")]
Limite = Annotated[int, Query(ge=1, le=100)]

# Un reloj adelantado unos minutos no invalida el permiso; una fecha futura, sí.
TOLERANCIA_DEL_RELOJ = timedelta(minutes=5)
SIN_PERMISO_VIGENTE = "Venció el permiso de la ubicación exacta."

CONTENIDO = (
    "titulo, zona, descripcion, precio_tipo, importe, moneda, base, ofrecida_m2, terreno_m2,"
    " cubierta_m2, financiacion, destacados, pendientes, uso_actual, acceso, agua, mejoras"
)

OFERTA = text(
    "SELECT version, visibilidad, disponibilidad, revision_publica_id FROM oferta"
    " WHERE agencia_id = :agencia AND id = :oferta FOR UPDATE"
)
REVISION = text(
    "SELECT r.id, r.numero, r.estado, r.titulo, r.zona, r.precio_tipo, r.importe, r.base,"  # noqa: S608
    " r.pedido_difusion_version,"
    " r.ofrecida_m2, r.cubierta_m2, r.pendientes, i.tipo, u.precision AS ubicacion_precision,"
    " u.fraccion_confirmada,"
    f" {sin_permiso('r.agencia_id', 'r.id')} AS sin_permiso_exacto FROM revision r"
    " LEFT JOIN ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " JOIN inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id"
    " WHERE r.agencia_id = :agencia AND r.oferta_id = :oferta AND r.id = :revision"
    " FOR UPDATE OF r"
)
PREVIA = text(
    "SELECT r.*, i.tipo, o.version AS version_oferta, o.referencia, o.operacion,"  # noqa: S608
    " o.disponibilidad, a.nombre AS agencia_nombre, a.slug AS agencia_slug,"
    " a.contacto AS agencia_contacto, a.whatsapp AS agencia_whatsapp, a.correo AS agencia_correo,"
    " u.precision AS ubicacion_precision, u.fraccion_confirmada,"
    " ST_X(u.punto_publico) AS ubicacion_x, ST_Y(u.punto_publico) AS ubicacion_y,"
    " CASE WHEN u.permitir_llegada THEN ST_X(u.entrada) END AS llegada_x,"
    " CASE WHEN u.permitir_llegada THEN ST_Y(u.entrada) END AS llegada_y,"
    f" {sin_permiso('r.agencia_id', 'r.id')} AS sin_permiso_exacto FROM revision r"
    " LEFT JOIN ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " JOIN inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id"
    " JOIN agencia a ON a.id = r.agencia_id"
    " WHERE r.agencia_id = :agencia AND r.oferta_id = :oferta AND r.id = :revision"
)
EVENTO = text(
    "INSERT INTO publicacion (agencia_id, id, oferta_id, revision_id, accion, actor_id, motivo,"
    " version_resultado) VALUES (:agencia, :id, :oferta, :revision, :accion, :actor, :motivo,"
    " :version)"
)

# Las fotos de la revisión que todavía se pueden mostrar, con la portada primero.
FOTOS_DE_LA_PREVIA = text(
    "SELECT f.archivo_id FROM foto_revision f"
    " JOIN archivo a ON a.agencia_id = f.agencia_id AND a.id = f.archivo_id"
    " WHERE f.agencia_id = :agencia AND f.revision_id = :revision AND a.estado = 'autorizado'"
    " ORDER BY f.posicion"
)
# Antes de aprobar: todas autorizadas y en lugares consecutivos desde la portada.
FOTOS_EN_ORDEN = text(
    "SELECT count(*) = coalesce(max(f.posicion), 0) AND coalesce(bool_and(a.estado = 'autorizado'),"
    " true) FROM foto_revision f JOIN archivo a ON a.agencia_id = f.agencia_id"
    " AND a.id = f.archivo_id WHERE f.agencia_id = :agencia AND f.revision_id = :revision"
)

RELEVO = text(
    "SELECT r.id AS reemplazada, s.id AS sucesora FROM comando c"
    " JOIN actividad a ON a.agencia_id = c.agencia_id AND a.comando_id = c.id"
    " JOIN revision r ON r.agencia_id = a.agencia_id AND r.id = a.recurso_id"
    " AND r.oferta_id = c.recurso_id"
    " JOIN revision s ON s.agencia_id = r.agencia_id AND s.oferta_id = r.oferta_id"
    " AND s.numero = r.numero + 1"
    " WHERE c.agencia_id = :agencia AND c.persona_id = :persona AND c.clave = :clave"
)


def sitio() -> str:
    """Dirección pública de las fichas. La ruta de cada ficha la publica C-16."""
    base = os.environ.get("INMORURAL_SITIO", "https://inmorural.localhost").rstrip("/")
    if not base.startswith("https://"):
        raise ValueError("INMORURAL_SITIO tiene que empezar con https://")
    return base


def imagen_publica(slug: str, referencia: str, archivo: UUID) -> str:
    """La dirección de E04_03. En la vista previa es la que tendrá al publicarse."""
    return f"{sitio()}/api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivo}"


def _datos(fila: Row[Any]) -> faltantes.Datos:
    return faltantes.Datos(
        tipo=fila.tipo,
        precio_tipo=fila.precio_tipo,
        importe=fila.importe,
        base=fila.base,
        ofrecida_m2=fila.ofrecida_m2,
        cubierta_m2=fila.cubierta_m2,
        titulo=fila.titulo,
        zona=fila.zona,
        pendientes=list(fila.pendientes or []),
        # La lectura pública y la respuesta copiable no traen estas dos: la primera la comprueban
        # aparte y la segunda ya se confirmó al aprobar.
        sin_permiso_exacto=getattr(fila, "sin_permiso_exacto", False),
        fraccion_confirmada=bool(getattr(fila, "fraccion_confirmada", False)),
    )


def _tomar(conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int) -> Row[Any]:
    """Bloquea la oferta y comprueba la versión: dos decisiones a la vez no se pisan."""
    actual = conexion.execute(OFERTA, {"agencia": acceso.agencia, "oferta": oferta}).one_or_none()
    if actual is None:
        raise HTTPException(404)
    if actual.version != esperada:
        raise Conflicto(actual.version)
    return actual


def _revision(conexion: Connection, acceso: Acceso, oferta: UUID, revision: UUID) -> Row[Any]:
    fila = conexion.execute(
        REVISION, {"agencia": acceso.agencia, "oferta": oferta, "revision": revision}
    ).one_or_none()
    if fila is None:
        raise HTTPException(404)
    return fila


def _decimal(valor: Decimal | None, decimales: int) -> str | None:
    return None if valor is None else f"{valor:.{decimales}f}"


# E02_10 ---------------------------------------------------------------------------------


def _autorizar(
    conexion: Connection,
    acceso: Acceso,
    oferta: UUID,
    revision: UUID,
    esperada: int,
    permiso: PermisoDifusion,
) -> Hecho:
    _tomar(conexion, acceso, oferta, esperada)
    if _revision(conexion, acceso, oferta, revision).estado != "borrador":
        raise ReglaIncumplida(["revision_no_editable"])
    if permiso.confirmada_en > datetime.now(UTC) + TOLERANCIA_DEL_RELOJ:
        raise ReglaIncumplida(["confirmada_en"])
    de_revision = {"agencia": acceso.agencia, "revision": revision}
    anterior = conexion.scalar(
        text(
            "SELECT decision FROM autorizacion"
            " WHERE agencia_id = :agencia AND revision_id = :revision"
        ),
        de_revision,
    )
    # Un bloqueo se corrige con otra revisión, no cambiando el permiso de esta.
    if anterior == "bloqueada":
        raise ReglaIncumplida(["difusion_bloqueada"])
    conexion.execute(
        text(
            "INSERT INTO autorizacion (agencia_id, id, revision_id, decision, evidencia,"
            " confirmada_en, responsable_id) VALUES (:agencia, :id, :revision, :decision,"
            " :evidencia, :confirmada_en, :responsable)"
            " ON CONFLICT (agencia_id, revision_id) DO UPDATE SET decision = EXCLUDED.decision,"
            " evidencia = EXCLUDED.evidencia, confirmada_en = EXCLUDED.confirmada_en,"
            " responsable_id = EXCLUDED.responsable_id, creado_en = now()"
        ),
        {
            **de_revision,
            "id": uuid4(),
            "responsable": acceso.membresia,
            **permiso.model_dump(),
        },
    )
    conexion.execute(
        text("UPDATE oferta SET version = version + 1 WHERE agencia_id = :agencia AND id = :id"),
        {"agencia": acceso.agencia, "id": oferta},
    )
    return Hecho(revision, esperada + 1)


@router.put(
    "/ofertas/{ofertaId}/revisiones/{revisionId}/difusion",
    operation_id="E02_10",
    response_model_exclude_none=True,
)
def confirmar_difusion(
    ofertaId: UUID,
    revisionId: UUID,
    permiso: PermisoDifusion,
    acceso: Annotated[Acceso, Depends(exigir("E02_10"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Revision:
    def responder(conexion: Connection, hecho: Hecho) -> Revision:
        leida = consultas.leer_revision(conexion, acceso.agencia, ofertaId, hecho.recurso_id)
        if leida.version_oferta != hecho.version:
            raise Conflicto(leida.version_oferta)
        return leida

    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E02_10", 200, "difusion_confirmada", "revision"),
        firma("E02_10", permiso, ofertaId, revisionId, version),
        lambda conexion: _autorizar(conexion, acceso, ofertaId, revisionId, version, permiso),
        responder,
    )


# E02_11 ---------------------------------------------------------------------------------


def _ficha(fila: Row[Any], imagenes: list[str]) -> Ficha:
    precio = consultas._precio(fila._mapping)
    calculado = faltantes.total(_datos(fila)) if isinstance(precio, Monto) else None
    return Ficha(
        referencia=fila.referencia,
        agencia=fila.agencia_nombre,
        contacto=fila.agencia_contacto,
        whatsapp=fila.agencia_whatsapp,
        correo=fila.agencia_correo,
        url=f"{sitio()}/{fila.agencia_slug}/{fila.referencia}",
        operacion=fila.operacion,
        tipo=fila.tipo,
        titulo=fila.titulo,
        zona=fila.zona,
        precio=precio,
        total=_decimal(calculado, 2),
        ofrecida_m2=_decimal(fila.ofrecida_m2, 4),
        terreno_m2=_decimal(fila.terreno_m2, 4),
        cubierta_m2=_decimal(fila.cubierta_m2, 4),
        financiacion=fila.financiacion,
        descripcion=fila.descripcion,
        destacados=fila.destacados,
        uso_actual=fila.uso_actual,
        acceso=fila.acceso,
        agua=fila.agua,
        mejoras=fila.mejoras,
        imagenes=imagenes,
        ubicacion=publica(fila),
        estado="disponible",
    )


@router.get(
    "/ofertas/{ofertaId}/revisiones/{revisionId}/previa",
    operation_id="E02_11",
    response_model_exclude_none=True,
)
def vista_previa(
    ofertaId: UUID,
    revisionId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E02_11"))],
    lectura: Lectura,
) -> VistaPrevia:
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        fila = conexion.execute(
            PREVIA, {"agencia": acceso.agencia, "oferta": ofertaId, "revision": revisionId}
        ).one_or_none()
        fotos = conexion.scalars(
            FOTOS_DE_LA_PREVIA, {"agencia": acceso.agencia, "revision": revisionId}
        ).all()
    if fila is None:
        raise HTTPException(404)
    imagenes = [imagen_publica(fila.agencia_slug, fila.referencia, f) for f in fotos]
    lista = faltantes.faltantes(_datos(fila))
    # La ficha muestra una oferta que se puede ofrecer: reservada o cerrada no se proyecta.
    if fila.disponibilidad != "disponible":
        lista.append("no_disponible")
    return VistaPrevia(
        revision_id=revisionId,
        version_oferta=fila.version_oferta,
        faltantes=lista,
        ficha=None if lista else _ficha(fila, imagenes),
    )


# E02_12 ---------------------------------------------------------------------------------


def _anotar(
    conexion: Connection,
    acceso: Acceso,
    oferta: UUID,
    revision: UUID,
    accion: str,
    version: int,
    motivo: str | None = None,
) -> None:
    conexion.execute(
        EVENTO,
        {
            "agencia": acceso.agencia,
            "id": uuid4(),
            "oferta": oferta,
            "revision": revision,
            "accion": accion,
            "actor": acceso.membresia,
            "motivo": motivo,
            "version": version,
        },
    )


def _estado(
    conexion: Connection, acceso: Acceso, revision: UUID, estado: str, motivo: str | None
) -> None:
    conexion.execute(
        text(
            "UPDATE revision SET estado = :estado, motivo = coalesce(:motivo, motivo)"
            " WHERE agencia_id = :agencia AND id = :id"
        ),
        {"agencia": acceso.agencia, "id": revision, "estado": estado, "motivo": motivo},
    )


def _comprobar_contenido(fila: Row[Any]) -> None:
    lista = faltantes.faltantes(_datos(fila))
    if lista:
        raise ReglaIncumplida(lista)


def _decision(conexion: Connection, acceso: Acceso, revision: UUID) -> str | None:
    decision: str | None = conexion.scalar(
        text(
            "SELECT decision FROM autorizacion"
            " WHERE agencia_id = :agencia AND revision_id = :revision"
        ),
        {"agencia": acceso.agencia, "revision": revision},
    )
    return decision


def _comprobar_difusion(conexion: Connection, acceso: Acceso, revision: UUID) -> None:
    if _decision(conexion, acceso, revision) != "autorizada":
        raise ReglaIncumplida(["permiso_difusion"])


def _comprobar_ficha(conexion: Connection, acceso: Acceso, fila: Row[Any]) -> None:
    _comprobar_contenido(fila)
    _comprobar_difusion(conexion, acceso, fila.id)
    en_orden = conexion.scalar(FOTOS_EN_ORDEN, {"agencia": acceso.agencia, "revision": fila.id})
    if not en_orden:
        raise ReglaIncumplida(["fotos"])


def _respetar_barrera(
    conexion: Connection, acceso: Acceso, oferta: UUID, actual: Row[Any], fila: Row[Any], nueva: int
) -> int:
    """Antes de aprobar. Bajo la barrera solo se aprueba una aproximada, que sigue oculta.

    Si lo publicado perdió el permiso y nadie lo protegió, lo protege ahora, con su propio evento
    y versión. Devuelve la versión con la que queda la aprobación.
    """
    protegida = barrera.protegida(conexion, acceso.agencia, oferta)
    vencida = barrera.perdio_el_permiso(conexion, acceso.agencia, actual.revision_publica_id)
    if (protegida is not None or vencida) and fila.ubicacion_precision == "exacta":
        raise ReglaIncumplida(["ubicacion_protegida"])
    if not vencida or protegida == actual.revision_publica_id:
        return nueva
    publicada: UUID = actual.revision_publica_id
    barrera.proteger(conexion, acceso, oferta, publicada, nueva, SIN_PERMISO_VIGENTE)
    return nueva + 1


def _decidir(
    conexion: Connection, acceso: Acceso, oferta: UUID, esperada: int, pedido: DecidirRevision
) -> Hecho:
    actual = _tomar(conexion, acceso, oferta, esperada)
    if actual.visibilidad == "retirada" or actual.disponibilidad in ("vendida", "alquilada"):
        raise ReglaIncumplida(["oferta_cerrada"])
    fila = _revision(conexion, acceso, oferta, pedido.revision_id)
    nueva = esperada + 1
    de_oferta: dict[str, Any] = {"agencia": acceso.agencia, "id": oferta, "version": nueva}
    accion = pedido.accion

    if accion == "pedir_difusion":
        if fila.estado != "borrador":
            raise ReglaIncumplida(["revision_no_editable"])
        _comprobar_contenido(fila)
        if fila.pedido_difusion_version == esperada or _decision(conexion, acceso, fila.id):
            raise ReglaIncumplida(["difusion_resuelta_o_solicitada"])
        # El bloqueo de oferta serializa también pedidos con claves de intento distintas.
        conexion.execute(
            text(
                "UPDATE revision SET pedido_difusion_version = :version, pedido_difusion_en = now()"
                " WHERE agencia_id = :agencia AND oferta_id = :id AND id = :revision"
            ),
            {**de_oferta, "revision": fila.id},
        )
    elif accion == "enviar":
        if fila.estado != "borrador":
            raise ReglaIncumplida(["revision_no_editable"])
        _comprobar_ficha(conexion, acceso, fila)
        _estado(conexion, acceso, fila.id, "en_revision", None)
        _anotar(conexion, acceso, oferta, fila.id, "enviar", nueva)
    elif accion == "aprobar":
        if fila.estado != "en_revision":
            raise ReglaIncumplida(["revision_no_enviada"])
        _comprobar_ficha(conexion, acceso, fila)
        nueva = _respetar_barrera(conexion, acceso, oferta, actual, fila, nueva)
        de_oferta["version"] = nueva
        # La aprobada anterior queda como antecedente; la nueva la sucede.
        conexion.execute(
            text(
                "UPDATE revision SET estado = 'sustituida' WHERE agencia_id = :agencia"
                " AND oferta_id = :oferta AND estado = 'aprobada'"
            ),
            {"agencia": acceso.agencia, "oferta": oferta},
        )
        _estado(conexion, acceso, fila.id, "aprobada", None)
        # Aprobar publica un borrador, pero no muestra lo que el encargado ocultó.
        conexion.execute(
            text(
                "UPDATE oferta SET revision_publica_id = :revision, version_comercial ="
                " version_comercial + 1, visibilidad = CASE WHEN visibilidad = 'borrador'"
                " THEN 'publicada' ELSE visibilidad END"
                " WHERE agencia_id = :agencia AND id = :id"
            ),
            {**de_oferta, "revision": fila.id},
        )
        _anotar(conexion, acceso, oferta, fila.id, "publicar", nueva)
    elif accion == "rechazar":
        if fila.estado != "en_revision":
            raise ReglaIncumplida(["revision_no_enviada"])
        _estado(conexion, acceso, fila.id, "rechazada", pedido.motivo)
        _anotar(conexion, acceso, oferta, fila.id, "rechazar", nueva, pedido.motivo)
    else:
        if fila.estado != "borrador":
            raise ReglaIncumplida(["revision_no_editable"])
        _estado(conexion, acceso, fila.id, "reemplazada", pedido.motivo)
        sucesora = uuid4()
        # Solo el contenido editorial: el permiso de difusión no pasa a la sucesora.
        conexion.execute(
            text(
                f"INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id,"  # noqa: S608
                f" {CONTENIDO}) SELECT agencia_id, :sucesora, oferta_id, numero + 1, 'borrador',"
                f" :autor, {CONTENIDO} FROM revision WHERE agencia_id = :agencia AND id = :id"
            ),
            {
                "agencia": acceso.agencia,
                "id": fila.id,
                "sucesora": sucesora,
                "autor": acceso.membresia,
            },
        )
        # Las fotos también son contenido: la sucesora sigue con las mismas.
        asociar.copiar_de_la_anterior(conexion, acceso.agencia, sucesora)
        conexion.execute(
            text("UPDATE oferta SET version = :version WHERE agencia_id = :agencia AND id = :id"),
            de_oferta,
        )
        return Hecho(oferta, nueva, actividad_sobre=fila.id)

    conexion.execute(
        text("UPDATE oferta SET version = :version WHERE agencia_id = :agencia AND id = :id"),
        de_oferta,
    )
    return Hecho(oferta, nueva)


TIPOS_DE_ACTIVIDAD = {
    "pedir_difusion": ("difusion_solicitada", "oferta"),
    "enviar": ("revision_enviada", "oferta"),
    "aprobar": ("revision_aprobada", "oferta"),
    "rechazar": ("revision_rechazada", "oferta"),
    "reemplazar_borrador": ("revision_reemplazada", "revision"),
}


@router.post(
    "/ofertas/{ofertaId}/revision", operation_id="E02_12", response_model_exclude_none=True
)
def decidir_revision(
    ofertaId: UUID,
    pedido: DecidirRevision,
    acceso: Annotated[Acceso, Depends(exigir("E02_12"))],
    escritura: Escritura,
    clave: ClaveDeIntento,
    version: VersionEsperada,
) -> Oferta | ReciboRelevo:
    # El vendedor solicita la difusión o envía. Las decisiones son del encargado.
    if pedido.accion not in ("pedir_difusion", "enviar") and acceso.perfil != "encargado":
        raise HTTPException(403)

    def responder(conexion: Connection, hecho: Hecho) -> Oferta | ReciboRelevo:
        if pedido.accion == "reemplazar_borrador":
            # El comando guarda la oferta y su actividad la revisión reemplazada. La sucesora es
            # la siguiente a esa, aunque después haya otras.
            relevos = conexion.execute(
                RELEVO, {"agencia": acceso.agencia, "persona": acceso.persona, "clave": clave}
            ).all()
            if len(relevos) != 1 or hecho.version is None:
                raise HTTPException(503)
            return ReciboRelevo(
                accion="reemplazar_borrador",
                oferta_id=ofertaId,
                revision_reemplazada_id=relevos[0].reemplazada,
                revision_trabajo_id=relevos[0].sucesora,
                version_resultado=hecho.version,
            )
        leida = consultas.leer_oferta(conexion, acceso.agencia, ofertaId)
        if leida.version != hecho.version:
            raise Conflicto(leida.version)
        return leida

    tipo, recurso = TIPOS_DE_ACTIVIDAD[pedido.accion]
    return ejecutar(
        escritura,
        acceso,
        clave,
        Intencion("E02_12", 200, tipo, recurso),
        firma("E02_12", pedido, ofertaId, version),
        lambda conexion: _decidir(conexion, acceso, ofertaId, version, pedido),
        responder,
    )


# E02_14 ---------------------------------------------------------------------------------


@router.get(
    "/ofertas/{ofertaId}/publicaciones", operation_id="E02_14", response_model_exclude_none=True
)
def historial(
    ofertaId: UUID,
    acceso: Annotated[Acceso, Depends(exigir("E02_14"))],
    lectura: Lectura,
    cursor: Cursor = None,
    limite: Limite = 25,
) -> PaginaEventoEditorial:
    valores: dict[str, Any] = {"agencia": acceso.agencia, "oferta": ofertaId, "cuantas": limite + 1}
    consulta = (
        "SELECT revision_id, accion, actor_id, creado_en AS fecha, motivo, version_resultado"
        " FROM publicacion WHERE agencia_id = :agencia AND oferta_id = :oferta"
    )
    if cursor is not None:
        consulta += " AND version_resultado < :cursor"
        valores["cursor"] = int(cursor)
    consulta += " ORDER BY version_resultado DESC LIMIT :cuantas"
    with lectura.transaccion(agencia=acceso.agencia, persona=acceso.persona) as conexion:
        existe = conexion.scalar(
            text("SELECT 1 FROM oferta WHERE agencia_id = :agencia AND id = :oferta"), valores
        )
        if existe is None:
            raise HTTPException(404)
        filas = [
            EventoEditorial.model_validate(dict(f))
            for f in conexion.execute(text(consulta), valores).mappings()
        ]
    siguiente = None
    if len(filas) > limite:
        filas = filas[:limite]
        siguiente = str(filas[-1].version_resultado)
    return PaginaEventoEditorial(items=filas, siguiente=siguiente)
