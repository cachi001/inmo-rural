"""Qué ve el público de cada oferta, en una sola regla, y la ubicación exacta autorizada (C-13).

La base decide si una oferta se ve, deja un antecedente o está retirada, y comprueba el permiso de
la exacta en la misma lectura: si venció o se dio de baja, no devuelve nada. El catálogo (0015)
pasa a excluir esas exactas con la misma condición, sin cambiar sus columnas. Las funciones
anteriores se conservan para la API que está en marcha durante la entrega.
"""

from alembic import op

from inmorural_api.db.migraciones.versions import v0015_catalogo as catalogo

revision = "0016"
down_revision = "0015"
branch_labels = None
depends_on = None

# La entrada sale solo como llegada autorizada. El punto privado, la constancia y el motivo de la
# baja siguen fuera del alcance de la función.
PERMISOS = """
GRANT SELECT (entrada, permitir_llegada) ON ubicacion TO inmorural_funciones;
GRANT SELECT (agencia_id, revision_id, entrada, desde, hasta, revocada_en)
  ON permiso_precision TO inmorural_funciones;
CREATE POLICY permiso_precision_de_funciones ON permiso_precision
  FOR SELECT TO inmorural_funciones USING (true);
"""


def _sin_permiso(ubicacion: str) -> str:
    """La ubicación es exacta y no tiene un permiso vigente para esa misma entrada."""
    return f"""{ubicacion}.precision = 'exacta' AND NOT EXISTS (
        SELECT FROM public.permiso_precision p
        WHERE p.agencia_id = {ubicacion}.agencia_id AND p.revision_id = {ubicacion}.revision_id
          AND p.entrada OPERATOR(public.=) {ubicacion}.entrada AND p.revocada_en IS NULL
          AND p.desde <= clock_timestamp() AND clock_timestamp() < p.hasta)"""


# Sin fila: borrador, oculta, inexistente, de una agencia inactiva o exacta sin permiso vigente.
SITUACION = f"""
CREATE FUNCTION situacion_publica(buscada text, ref text) RETURNS TABLE (
  situacion text, lugar_precision text, lugar_x double precision, lugar_y double precision,
  llegada_x double precision, llegada_y double precision)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT s.situacion, l.precision, l.x, l.y, l.llegada_x, l.llegada_y
    FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    LEFT JOIN public.ubicacion u ON u.agencia_id = o.agencia_id
      AND u.revision_id = o.revision_publica_id
    CROSS JOIN LATERAL (SELECT CASE
      WHEN o.visibilidad = 'retirada' THEN 'retirada'
      WHEN o.visibilidad <> 'publicada' THEN NULL
      WHEN {_sin_permiso("u")} THEN NULL
      WHEN o.disponibilidad = 'disponible' THEN 'visible'
      ELSE 'antecedente' END AS situacion) s
    LEFT JOIN LATERAL (SELECT u.precision,
      public.ST_X(u.punto_publico) AS x, public.ST_Y(u.punto_publico) AS y,
      CASE WHEN u.precision = 'exacta' AND u.permitir_llegada
        THEN public.ST_X(u.entrada) END AS llegada_x,
      CASE WHEN u.precision = 'exacta' AND u.permitir_llegada
        THEN public.ST_Y(u.entrada) END AS llegada_y) l ON s.situacion = 'visible'
    WHERE a.slug = buscada AND a.estado = 'activa' AND s.situacion IS NOT NULL $$;
REVOKE ALL ON FUNCTION situacion_publica(text, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION situacion_publica(text, text) TO inmorural_api;
ALTER FUNCTION situacion_publica(text, text) OWNER TO inmorural_funciones;
"""  # noqa: S608

# La misma función de la 0015, con una condición más.
ANTES = catalogo.CATALOGO[catalogo.CATALOGO.index("CREATE FUNCTION") :]
FILTRO = "WHERE a.slug = buscada AND a.estado = 'activa'\n      AND r.titulo"
AHORA = f"""WHERE a.slug = buscada AND a.estado = 'activa'
      AND NOT EXISTS (SELECT FROM public.ubicacion e
        WHERE e.agencia_id = r.agencia_id AND e.revision_id = r.id AND {_sin_permiso("e")})
      AND r.titulo"""


def _cambiar_catalogo(funcion: str) -> None:
    """La borra su dueño, que no puede crear. Va todo en una transacción: nadie la ve faltar."""
    op.execute("SET ROLE inmorural_funciones")
    op.execute(f"DROP FUNCTION {catalogo.FIRMA}")
    op.execute("RESET ROLE")
    op.execute(funcion)
    op.execute(f"REVOKE ALL ON FUNCTION {catalogo.FIRMA} FROM PUBLIC")
    op.execute(f"GRANT EXECUTE ON FUNCTION {catalogo.FIRMA} TO inmorural_api")
    op.execute(f"ALTER FUNCTION {catalogo.FIRMA} OWNER TO inmorural_funciones")


def upgrade() -> None:
    op.execute(PERMISOS)
    op.execute(SITUACION)
    _cambiar_catalogo(ANTES.replace(FILTRO, AHORA))


def downgrade() -> None:
    """Solo para bases de ensayo."""
    _cambiar_catalogo(ANTES)
    op.execute("SET ROLE inmorural_funciones")
    op.execute("DROP FUNCTION situacion_publica(text, text)")
    op.execute("RESET ROLE")
    op.execute("DROP POLICY permiso_precision_de_funciones ON permiso_precision")
    op.execute(
        "REVOKE SELECT (agencia_id, revision_id, entrada, desde, hasta, revocada_en)"
        " ON permiso_precision FROM inmorural_funciones"
    )
    op.execute("REVOKE SELECT (entrada, permitir_llegada) ON ubicacion FROM inmorural_funciones")
