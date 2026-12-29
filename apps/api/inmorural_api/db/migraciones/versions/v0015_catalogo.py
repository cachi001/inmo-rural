"""Catálogo público de una inmobiliaria (C-17). Solo agrega una función de lectura."""

from alembic import op

revision = "0015"
down_revision = "0014"
branch_labels = None
depends_on = None

# Sin filas: la agencia no existe o no está activa. Una fila con la referencia vacía: no hay
# resultados. Así una sola consulta distingue los dos casos y siempre informa `sin_punto`.
#
# Las columnas son las de `ficha_publica_completa`, con la misma regla: nunca una ubicación exacta
# ni un punto privado. Un filtro en NULL no se aplica. El total se compara exacto; `* 0.0001` no
# redondea, y una división podría hacerlo.
CATALOGO = r"""
GRANT SELECT (creado_en) ON oferta TO inmorural_funciones;
CREATE FUNCTION catalogo_publico(buscada text, f_tipo text, f_operacion text, f_zona text,
  f_medida text, f_min_m2 numeric, f_max_m2 numeric, f_exclusivo boolean,
  f_max_total numeric, f_max_ha numeric, f_moneda text,
  f_oeste double precision, f_sur double precision, f_este double precision,
  f_norte double precision, f_despues_de text, f_cuantas integer) RETURNS TABLE (
  referencia text, operacion text, tipo text,
  agencia_nombre text, agencia_contacto text, agencia_whatsapp text, agencia_correo text,
  agencia_slug text,
  titulo text, zona text, descripcion text, precio_tipo text, importe numeric, moneda text,
  base text, ofrecida_m2 numeric, terreno_m2 numeric, cubierta_m2 numeric, financiacion text,
  destacados jsonb, uso_actual text, acceso text, agua text, mejoras text,
  ubicacion_precision text, ubicacion_x double precision, ubicacion_y double precision,
  sin_punto bigint)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$
  WITH elegidas AS (
    SELECT o.id, o.creado_en, o.agencia_id, o.referencia, o.operacion, i.tipo,
      r.titulo, r.zona, r.descripcion, r.precio_tipo, r.importe, r.moneda, r.base,
      r.ofrecida_m2, r.terreno_m2, r.cubierta_m2, r.financiacion, r.destacados,
      r.uso_actual, r.acceso, r.agua, r.mejoras,
      u.precision, u.punto_publico,
      CASE r.base WHEN 'total' THEN r.importe
        WHEN 'ha' THEN r.importe * r.ofrecida_m2 * 0.0001 END AS total,
      CASE f_medida WHEN 'ofrecida' THEN r.ofrecida_m2 WHEN 'terreno' THEN r.terreno_m2
        WHEN 'cubierta' THEN r.cubierta_m2 END AS medida
    FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id
      AND o.visibilidad = 'publicada' AND o.disponibilidad = 'disponible'
    JOIN public.inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
      AND i.tipo IN ('campo', 'casa', 'lote')
    JOIN public.revision r ON r.agencia_id = o.agencia_id AND r.oferta_id = o.id
      AND r.id = o.revision_publica_id
    LEFT JOIN public.ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id
      AND u.precision <> 'exacta' AND u.punto_publico IS NOT NULL
    WHERE a.slug = buscada AND a.estado = 'activa'
      AND r.titulo IS NOT NULL AND r.zona IS NOT NULL AND r.precio_tipo <> 'pendiente'
      AND NOT (i.tipo = 'casa' AND r.base IS NOT DISTINCT FROM 'ha')
  ), filtradas AS (
    SELECT * FROM elegidas e
    WHERE (e.total IS NULL OR round(e.total, 2) <= 9999999999999999.99)
      AND (f_tipo IS NULL OR e.tipo = f_tipo)
      AND (f_operacion IS NULL OR e.operacion = f_operacion)
      AND (f_zona IS NULL OR strpos(
        lower(regexp_replace(normalize(e.zona, NFD), '[\u0300-\u036f]', '', 'g')),
        lower(regexp_replace(normalize(f_zona, NFD), '[\u0300-\u036f]', '', 'g'))) > 0)
      AND (f_min_m2 IS NULL OR e.medida > f_min_m2
        OR (e.medida = f_min_m2 AND NOT coalesce(f_exclusivo, false)))
      AND (f_max_m2 IS NULL OR e.medida <= f_max_m2)
      AND (f_moneda IS NULL OR e.moneda = f_moneda)
      AND (f_max_total IS NULL OR e.total <= f_max_total)
      AND (f_max_ha IS NULL OR (e.base = 'ha' AND e.importe <= f_max_ha))
  ), pagina AS (
    SELECT * FROM filtradas f
    WHERE (f_oeste IS NULL OR public.ST_Intersects(f.punto_publico,
        public.ST_MakeEnvelope(f_oeste, f_sur, f_este, f_norte, 4326)))
      AND (f_despues_de IS NULL OR (f.creado_en, f.id) < (
        SELECT c.creado_en, c.id FROM public.oferta c
        WHERE c.agencia_id = f.agencia_id AND c.referencia = f_despues_de))
    ORDER BY f.creado_en DESC, f.id DESC LIMIT f_cuantas
  )
  SELECT p.referencia, p.operacion, p.tipo, a.nombre, a.contacto, a.whatsapp,
    a.correo, a.slug,
    p.titulo, p.zona, p.descripcion, p.precio_tipo, p.importe, p.moneda, p.base,
    p.ofrecida_m2, p.terreno_m2, p.cubierta_m2, p.financiacion, p.destacados,
    p.uso_actual, p.acceso, p.agua, p.mejoras,
    p.precision, public.ST_X(p.punto_publico), public.ST_Y(p.punto_publico),
    (SELECT count(*) FROM filtradas WHERE punto_publico IS NULL)
  FROM public.agencia a LEFT JOIN pagina p ON p.agencia_id = a.id
  WHERE a.slug = buscada AND a.estado = 'activa'
  ORDER BY p.creado_en DESC, p.id DESC $$;
"""
FIRMA = (
    "catalogo_publico(text, text, text, text, text, numeric, numeric, boolean, numeric, numeric,"
    " text, double precision, double precision, double precision, double precision, text, integer)"
)


def upgrade() -> None:
    op.execute(CATALOGO)
    # Los permisos se dan antes de cambiar el dueño.
    op.execute(f"REVOKE ALL ON FUNCTION {FIRMA} FROM PUBLIC")
    op.execute(f"GRANT EXECUTE ON FUNCTION {FIRMA} TO inmorural_api")
    op.execute(f"ALTER FUNCTION {FIRMA} OWNER TO inmorural_funciones")


def downgrade() -> None:
    op.execute("SET ROLE inmorural_funciones")
    op.execute(f"DROP FUNCTION {FIRMA}")
    op.execute("RESET ROLE")
    op.execute("REVOKE SELECT (creado_en) ON oferta FROM inmorural_funciones")
