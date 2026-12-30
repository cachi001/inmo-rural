"""El catálogo responde según el tamaño de la página, no de la cartera (C-18b).

Dos índices parciales y la misma función, escrita para que la base los pueda usar: recorre las
ofertas en el orden de la lista y se detiene al completar la página. Devuelve lo mismo que la 0016,
salvo `sin_punto`, que se cuenta solo cuando se pide una ventana.
"""

from alembic import op

from inmorural_api.db.migraciones.versions import v0016_visibilidad as visibilidad

revision = "0017"
down_revision = "0016"
branch_labels = None
depends_on = None

# El espacial lleva solo el punto público: nunca el privado, la entrada ni una exacta.
INDICES = """
CREATE INDEX oferta_catalogo ON oferta (agencia_id, creado_en DESC, id DESC)
  WHERE visibilidad = 'publicada' AND disponibilidad = 'disponible';
CREATE INDEX ubicacion_publica ON ubicacion USING gist (punto_publico)
  WHERE precision <> 'exacta' AND punto_publico IS NOT NULL;
"""

ANTERIOR = visibilidad.ANTES.replace(visibilidad.FILTRO, visibilidad.AHORA)
# Mismos parámetros y columnas que la anterior.
ENCABEZADO = ANTERIOR[: ANTERIOR.index("LANGUAGE sql")]
# La hora fija de la consulta. `clock_timestamp()` cambia fila a fila y obliga a guardar todo antes
# de elegir la página.
SIN_PERMISO = visibilidad._sin_permiso("e").replace("clock_timestamp()", "statement_timestamp()")

# - `NOT MATERIALIZED`: `filtradas` se usa dos veces, y si no la base la arma entera.
# - La agencia va como subconsulta: con una unión se pierde el orden del índice.
# - `force_custom_plan`: casi todas las condiciones dependen de qué filtros vinieron.
# - Sin ventana, `sin_punto` es 0 y no NULL: la API anterior espera un entero.
CUERPO = rf"""LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  SET plan_cache_mode = force_custom_plan
  AS $$
  WITH elegidas AS NOT MATERIALIZED (
    SELECT o.id, o.creado_en, o.agencia_id, o.referencia, o.operacion, i.tipo,
      r.titulo, r.zona, r.descripcion, r.precio_tipo, r.importe, r.moneda, r.base,
      r.ofrecida_m2, r.terreno_m2, r.cubierta_m2, r.financiacion, r.destacados,
      r.uso_actual, r.acceso, r.agua, r.mejoras,
      u.precision, u.punto_publico,
      CASE r.base WHEN 'total' THEN r.importe
        WHEN 'ha' THEN r.importe * r.ofrecida_m2 * 0.0001 END AS total,
      CASE f_medida WHEN 'ofrecida' THEN r.ofrecida_m2 WHEN 'terreno' THEN r.terreno_m2
        WHEN 'cubierta' THEN r.cubierta_m2 END AS medida
    FROM public.oferta o
    JOIN public.inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
      AND i.tipo IN ('campo', 'casa', 'lote')
    JOIN public.revision r ON r.agencia_id = o.agencia_id AND r.oferta_id = o.id
      AND r.id = o.revision_publica_id
    LEFT JOIN public.ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id
      AND u.precision <> 'exacta' AND u.punto_publico IS NOT NULL
    WHERE o.agencia_id = (SELECT x.id FROM public.agencia x
        WHERE x.slug = buscada AND x.estado = 'activa')
      AND o.visibilidad = 'publicada' AND o.disponibilidad = 'disponible'
      AND NOT EXISTS (SELECT FROM public.ubicacion e
        WHERE e.agencia_id = r.agencia_id AND e.revision_id = r.id AND {SIN_PERMISO})
      AND r.titulo IS NOT NULL AND r.zona IS NOT NULL AND r.precio_tipo <> 'pendiente'
      AND NOT (i.tipo = 'casa' AND r.base IS NOT DISTINCT FROM 'ha')
  ), filtradas AS NOT MATERIALIZED (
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
        WHERE c.agencia_id = (SELECT x.id FROM public.agencia x
            WHERE x.slug = buscada AND x.estado = 'activa')
          AND c.referencia = f_despues_de))
    ORDER BY f.creado_en DESC, f.id DESC LIMIT f_cuantas
  )
  SELECT p.referencia, p.operacion, p.tipo, a.nombre, a.contacto, a.whatsapp,
    a.correo, a.slug,
    p.titulo, p.zona, p.descripcion, p.precio_tipo, p.importe, p.moneda, p.base,
    p.ofrecida_m2, p.terreno_m2, p.cubierta_m2, p.financiacion, p.destacados,
    p.uso_actual, p.acceso, p.agua, p.mejoras,
    p.precision, public.ST_X(p.punto_publico), public.ST_Y(p.punto_publico),
    CASE WHEN f_oeste IS NULL THEN 0
      ELSE (SELECT count(*) FROM filtradas WHERE punto_publico IS NULL) END
  FROM public.agencia a LEFT JOIN pagina p ON p.agencia_id = a.id
  WHERE a.slug = buscada AND a.estado = 'activa'
  ORDER BY p.creado_en DESC, p.id DESC $$;
"""  # noqa: S608


def upgrade() -> None:
    op.execute(INDICES)
    visibilidad._cambiar_catalogo(ENCABEZADO + CUERPO)


def downgrade() -> None:
    """Solo para bases de ensayo."""
    visibilidad._cambiar_catalogo(ANTERIOR)
    op.execute("DROP INDEX ubicacion_publica, oferta_catalogo")
