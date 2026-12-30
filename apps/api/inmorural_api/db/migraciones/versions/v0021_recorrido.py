"""El recorrido 3D de una oferta y los lotes de su loteo: E04_08 (C-19b).

Cambia RN11: el contorno de la revisión publicada sale solo si es exacta y tiene permiso vigente,
con la misma regla de la ficha (0016). Nunca el punto privado ni la entrada. Solo agrega una
función y sus permisos de lectura.
"""

from alembic import op

from inmorural_api.db.migraciones.versions import v0016_visibilidad as visibilidad

revision = "0021"
down_revision = "0020"
branch_labels = None
depends_on = None

PERMISOS = """
GRANT SELECT (contorno) ON ubicacion TO inmorural_funciones;
GRANT SELECT (conjunto_id, numero_lote) ON inmueble TO inmorural_funciones;
"""

FIRMA = "recorrido_publico(text, text)"

# - `pedida` es la única puerta: publicada, disponible, de una agencia activa y con punto público.
# - De cada inmueble del loteo vale una sola oferta publicada; recién después se mira el permiso,
#   para que una oferta vieja no reemplace a la vigente.
# - Otro lote entra solo si es exacto y tiene permiso. Si la pedida es aproximada, ningún dibujo
#   ni punto ajeno sale: los vecinos dirían dónde está.
# - De lo que no está disponible no sale ningún dato comercial.
FUNCION = f"""
CREATE FUNCTION recorrido_publico(buscada text, ref text) RETURNS TABLE (
  referencia text, numero text, es_pedida boolean, estado text, agencia_nombre text,
  tipo text, titulo text, zona text, precio_tipo text, importe numeric, moneda text, base text,
  ofrecida_m2 numeric, cubierta_m2 numeric, lugar_precision text, lugar_x double precision,
  lugar_y double precision, contorno text)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$
  WITH pedida AS (
    SELECT a.id AS agencia_id, a.nombre, o.id AS oferta_id, o.inmueble_id, i.conjunto_id,
      u.precision
    FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    JOIN public.inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
    JOIN public.ubicacion u ON u.agencia_id = o.agencia_id
      AND u.revision_id = o.revision_publica_id AND u.punto_publico IS NOT NULL
    WHERE a.slug = buscada AND a.estado = 'activa' AND o.visibilidad = 'publicada'
      AND o.disponibilidad = 'disponible' AND NOT ({visibilidad._sin_permiso("u")})
  ), vigentes AS (
    SELECT DISTINCT ON (o.inmueble_id) o.agencia_id, o.id, o.referencia, o.disponibilidad,
      o.revision_publica_id, i.numero_lote, i.tipo
    FROM pedida p
    JOIN public.inmueble i ON i.agencia_id = p.agencia_id
      AND (i.id = p.inmueble_id OR i.conjunto_id = p.conjunto_id)
    JOIN public.oferta o ON o.agencia_id = i.agencia_id AND o.inmueble_id = i.id
      AND o.visibilidad = 'publicada'
    ORDER BY o.inmueble_id, (o.id = p.oferta_id) DESC, (o.disponibilidad = 'disponible') DESC,
      (o.disponibilidad = 'reservada') DESC, o.creado_en DESC, o.id DESC
  )
  SELECT v.referencia, v.numero_lote, v.id = p.oferta_id, v.disponibilidad, p.nombre, v.tipo,
    c.titulo, c.zona, c.precio_tipo, c.importe, c.moneda, c.base, c.ofrecida_m2, c.cubierta_m2,
    u.precision,
    CASE WHEN v.id = p.oferta_id OR p.precision = 'exacta'
      THEN public.ST_X(u.punto_publico) END,
    CASE WHEN v.id = p.oferta_id OR p.precision = 'exacta'
      THEN public.ST_Y(u.punto_publico) END,
    CASE WHEN u.precision = 'exacta' AND p.precision = 'exacta'
      THEN public.ST_AsGeoJSON(u.contorno, 7, 0) END
  FROM pedida p
  CROSS JOIN vigentes v
  JOIN public.revision r ON r.agencia_id = v.agencia_id AND r.id = v.revision_publica_id
    AND r.oferta_id = v.id AND r.titulo IS NOT NULL AND r.zona IS NOT NULL
    AND r.precio_tipo <> 'pendiente'
  JOIN public.ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id
    AND (v.id = p.oferta_id
      OR (u.precision = 'exacta' AND NOT ({visibilidad._sin_permiso("u")})))
  LEFT JOIN LATERAL (SELECT r.titulo, r.zona, r.precio_tipo, r.importe, r.moneda, r.base,
    r.ofrecida_m2, r.cubierta_m2) c ON v.disponibilidad = 'disponible' $$;
"""  # noqa: S608


def upgrade() -> None:
    op.execute(PERMISOS)
    op.execute(FUNCION)
    op.execute(f"REVOKE ALL ON FUNCTION {FIRMA} FROM PUBLIC")
    op.execute(f"GRANT EXECUTE ON FUNCTION {FIRMA} TO inmorural_api")
    op.execute(f"ALTER FUNCTION {FIRMA} OWNER TO inmorural_funciones")


def downgrade() -> None:
    """Solo para bases de ensayo."""
    op.execute("SET ROLE inmorural_funciones")
    op.execute(f"DROP FUNCTION {FIRMA}")
    op.execute("RESET ROLE")
    op.execute("REVOKE SELECT (contorno) ON ubicacion FROM inmorural_funciones")
    op.execute("REVOKE SELECT (conjunto_id, numero_lote) ON inmueble FROM inmorural_funciones")
