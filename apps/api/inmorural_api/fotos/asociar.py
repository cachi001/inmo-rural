"""Las fotos de cada revisión (`foto_revision`): asociarlas, copiarlas y sacarlas al revocar.

El orden de la lista es el de la ficha y la primera es la portada (RN14). Solo se asocia una foto
autorizada de la misma oferta y agencia, aunque venga de otra revisión de esa oferta. Una revisión
enviada o aprobada no cambia sus fotos; la única excepción es revocar, que alcanza a todas las
revisiones. La base hace cumplir lo mismo con disparadores (migración 0018).
"""

from uuid import UUID

from sqlalchemy import Connection, text

from inmorural_api.errores import ReglaIncumplida

MAXIMO = 30  # RN14

ASOCIABLES = text(
    "SELECT a.id FROM archivo a"
    " JOIN revision r ON r.agencia_id = a.agencia_id AND r.id = a.revision_origen_id"
    " WHERE a.agencia_id = :agencia AND a.id = ANY(:fotos) AND a.estado = 'autorizado'"
    " AND r.oferta_id = :oferta"
)
SELECCION = text(
    "SELECT archivo_id FROM foto_revision WHERE agencia_id = :agencia"
    " AND revision_id = :revision ORDER BY posicion"
)
# El permiso editorial de un borrador rige para su selección y su portada (E02_10).
# Conservar tanto los bloqueos como las decisiones de las revisiones ya cerradas.
INVALIDAR_DIFUSION = text(
    "DELETE FROM autorizacion a USING revision r"
    " WHERE a.agencia_id = :agencia AND a.decision = 'autorizada'"
    " AND r.agencia_id = a.agencia_id AND r.id = a.revision_id"
    " AND r.estado = 'borrador' AND r.id = ANY(:revisiones)"
)
QUITAR = text("DELETE FROM foto_revision WHERE agencia_id = :agencia AND revision_id = :revision")
PONER = text(
    "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
    " SELECT :agencia, gen_random_uuid(), :revision, f.archivo, f.posicion"
    " FROM unnest(CAST(:fotos AS uuid[])) WITH ORDINALITY AS f(archivo, posicion)"
)
# Las de la revisión anterior de la oferta, todavía autorizadas, con su orden.
COPIAR = text(
    "INSERT INTO foto_revision (agencia_id, id, revision_id, archivo_id, posicion)"
    " SELECT f.agencia_id, gen_random_uuid(), n.id, f.archivo_id,"
    " row_number() OVER (ORDER BY f.posicion) FROM revision n"
    " JOIN revision a ON a.agencia_id = n.agencia_id AND a.oferta_id = n.oferta_id"
    " AND a.numero = n.numero - 1"
    " JOIN foto_revision f ON f.agencia_id = a.agencia_id AND f.revision_id = a.id"
    " JOIN archivo x ON x.agencia_id = f.agencia_id AND x.id = f.archivo_id"
    " WHERE n.agencia_id = :agencia AND n.id = :revision AND x.estado = 'autorizado'"
)
SACAR = text(
    "DELETE FROM foto_revision WHERE agencia_id = :agencia AND archivo_id = :archivo"
    " RETURNING revision_id"
)
# Las que quedan suben un lugar: la portada pasa a ser la siguiente.
CORRER = text(
    "UPDATE foto_revision f SET posicion = n.nueva FROM (SELECT id, row_number()"
    " OVER (PARTITION BY revision_id ORDER BY posicion) AS nueva FROM foto_revision"
    " WHERE agencia_id = :agencia AND revision_id = ANY(:revisiones)) n"
    " WHERE f.agencia_id = :agencia AND f.id = n.id AND f.posicion <> n.nueva"
)
# Cambió el contenido de la oferta. Si cambió lo publicado, también caduca lo preparado (C-09).
AVISAR = text(
    "UPDATE oferta SET version = version + 1, version_comercial = version_comercial"
    " + CASE WHEN revision_publica_id = ANY(:revisiones) THEN 1 ELSE 0 END"
    " WHERE agencia_id = :agencia AND id IN (SELECT oferta_id FROM revision"
    " WHERE agencia_id = :agencia AND id = ANY(:revisiones))"
)
OFERTA_DEL_ARCHIVO = text(
    "SELECT o.id FROM archivo a"
    " JOIN revision r ON r.agencia_id = a.agencia_id AND r.id = a.revision_origen_id"
    " JOIN oferta o ON o.agencia_id = r.agencia_id AND o.id = r.oferta_id"
    " WHERE a.agencia_id = :agencia AND a.id = :archivo FOR UPDATE OF o"
)


def validar(conexion: Connection, agencia: UUID, oferta: UUID, fotos: list[UUID]) -> None:
    """422 si son más de 30, o si alguna no está autorizada o no es de la oferta.

    Una de otra agencia no se ve por la seguridad por fila: también da 422.
    """
    if len(fotos) > MAXIMO:
        raise ReglaIncumplida(["fotos"])
    if not fotos:
        return
    validas = set(
        conexion.scalars(ASOCIABLES, {"agencia": agencia, "oferta": oferta, "fotos": fotos})
    )
    if validas != set(fotos):
        raise ReglaIncumplida(["fotos"])


def reemplazar(conexion: Connection, agencia: UUID, revision: UUID, fotos: list[UUID]) -> None:
    """Deja en la revisión exactamente estas fotos, en este orden."""
    datos = {"agencia": agencia, "revision": revision}
    if list(conexion.scalars(SELECCION, datos)) == fotos:
        return
    conexion.execute(QUITAR, datos)
    if fotos:
        conexion.execute(PONER, datos | {"fotos": fotos})
    conexion.execute(INVALIDAR_DIFUSION, {"agencia": agencia, "revisiones": [revision]})


def copiar_de_la_anterior(conexion: Connection, agencia: UUID, revision: UUID) -> None:
    conexion.execute(COPIAR, {"agencia": agencia, "revision": revision})


def tomar_oferta(conexion: Connection, agencia: UUID, archivo: UUID) -> None:
    """Bloquea la oferta del archivo antes que el archivo, en el mismo orden que el borrador.

    Así revocar y guardar fotos a la vez no se traban: uno espera al otro.
    """
    conexion.execute(OFERTA_DEL_ARCHIVO, {"agencia": agencia, "archivo": archivo})


def sacar_revocada(conexion: Connection, agencia: UUID, archivo: UUID) -> None:
    """En la misma transacción que la revocación: ningún enlace la vuelve a servir."""
    revisiones = list(set(conexion.scalars(SACAR, {"agencia": agencia, "archivo": archivo})))
    if not revisiones:
        return
    datos = {"agencia": agencia, "revisiones": revisiones}
    conexion.execute(CORRER, datos)
    conexion.execute(INVALIDAR_DIFUSION, datos)
    conexion.execute(AVISAR, datos)
