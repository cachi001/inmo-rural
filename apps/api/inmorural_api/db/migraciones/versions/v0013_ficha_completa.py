"""La ficha pública con el contacto de la inmobiliaria y los datos del campo (C-16, M21).

Solo agrega. Otra función y no la misma con más columnas, por lo mismo que en la 0011: la API
anterior sigue leyendo `ficha_publica_ubicada` durante la entrega. Tampoco alcanza lo privado.
"""

from alembic import op

revision = "0013"
down_revision = "0012"
branch_labels = None
depends_on = None

FICHA_COMPLETA = """
GRANT SELECT (whatsapp, correo) ON agencia TO inmorural_funciones;
GRANT SELECT (uso_actual, acceso, agua, mejoras) ON revision TO inmorural_funciones;
CREATE FUNCTION ficha_publica_completa(buscada text, ref text) RETURNS TABLE (
  visibilidad text, disponibilidad text, referencia text, operacion text, tipo text,
  agencia_nombre text, agencia_contacto text, agencia_whatsapp text, agencia_correo text,
  agencia_slug text,
  titulo text, zona text, descripcion text, precio_tipo text, importe numeric, moneda text,
  base text, ofrecida_m2 numeric, terreno_m2 numeric, cubierta_m2 numeric, financiacion text,
  destacados jsonb, uso_actual text, acceso text, agua text, mejoras text,
  ubicacion_precision text, ubicacion_x double precision, ubicacion_y double precision)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT o.visibilidad, o.disponibilidad, o.referencia, o.operacion, i.tipo,
      a.nombre, a.contacto, a.whatsapp, a.correo, a.slug,
      r.titulo, r.zona, r.descripcion, r.precio_tipo, r.importe, r.moneda, r.base,
      r.ofrecida_m2, r.terreno_m2, r.cubierta_m2, r.financiacion, r.destacados,
      r.uso_actual, r.acceso, r.agua, r.mejoras,
      u.precision, public.ST_X(u.punto_publico), public.ST_Y(u.punto_publico)
    FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    JOIN public.inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
    LEFT JOIN public.revision r ON r.agencia_id = o.agencia_id AND r.oferta_id = o.id
      AND r.id = o.revision_publica_id
    LEFT JOIN public.ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id
      AND u.precision <> 'exacta' AND u.punto_publico IS NOT NULL
    WHERE a.slug = buscada AND a.estado = 'activa' $$;
REVOKE ALL ON FUNCTION ficha_publica_completa(text, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION ficha_publica_completa(text, text) TO inmorural_api;
ALTER FUNCTION ficha_publica_completa(text, text) OWNER TO inmorural_funciones;
"""


def upgrade() -> None:
    op.execute(FICHA_COMPLETA)


def downgrade() -> None:
    op.execute("""
SET ROLE inmorural_funciones;
DROP FUNCTION ficha_publica_completa(text, text);
RESET ROLE;
REVOKE SELECT (uso_actual, acceso, agua, mejoras) ON revision FROM inmorural_funciones;
REVOKE SELECT (whatsapp, correo) ON agencia FROM inmorural_funciones;
""")
