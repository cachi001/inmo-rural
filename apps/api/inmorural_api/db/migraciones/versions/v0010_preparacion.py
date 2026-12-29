"""Preparaciones de respuesta y lectura pública de una ficha (C-09).

Correspondencia: `Definitiva/05-Datos.md` (`preparacion`). Solo agrega.
"""

from alembic import op

revision = "0010"
down_revision = "0009"
branch_labels = None
depends_on = None

# No guarda texto ni destinatario: el texto se arma siempre de la revisión guardada, que no cambia.
TABLA = """
CREATE TABLE preparacion (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  oferta_id uuid NOT NULL,
  revision_id uuid NOT NULL,
  version_oferta bigint NOT NULL CHECK (version_oferta >= 1),
  actor_id uuid NOT NULL,
  vence_en timestamptz NOT NULL,
  estado text NOT NULL
    CHECK (estado IN ('preparada', 'habilitada', 'caducada', 'cancelada')),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  FOREIGN KEY (agencia_id, oferta_id) REFERENCES oferta (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, oferta_id, revision_id) REFERENCES revision (agencia_id, oferta_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
CREATE INDEX preparacion_por_actor ON preparacion (agencia_id, actor_id, vence_en);
ALTER TABLE preparacion ENABLE ROW LEVEL SECURITY;
ALTER TABLE preparacion FORCE ROW LEVEL SECURITY;
CREATE POLICY preparacion_de_agencia ON preparacion
  USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual());
GRANT SELECT, INSERT, UPDATE (estado, version) ON preparacion TO inmorural_api;
"""

# La única lectura sin sesión (E04_02). Devuelve columnas fijas de una oferta de una agencia
# activa: nada de la cartera, el equipo ni los permisos. La API decide qué mostrar según la
# visibilidad y la disponibilidad. Los permisos se dan antes de cambiar el dueño.
FICHA_PUBLICA = """
CREATE FUNCTION ficha_publica(buscada text, ref text) RETURNS TABLE (
  visibilidad text, disponibilidad text, referencia text, operacion text, tipo text,
  agencia_nombre text, agencia_contacto text, agencia_slug text,
  titulo text, zona text, descripcion text, precio_tipo text, importe numeric, moneda text,
  base text, ofrecida_m2 numeric, terreno_m2 numeric, cubierta_m2 numeric, financiacion text,
  destacados jsonb)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT o.visibilidad, o.disponibilidad, o.referencia, o.operacion, i.tipo,
      a.nombre, a.contacto, a.slug,
      r.titulo, r.zona, r.descripcion, r.precio_tipo, r.importe, r.moneda, r.base,
      r.ofrecida_m2, r.terreno_m2, r.cubierta_m2, r.financiacion, r.destacados
    FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    JOIN public.inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
    LEFT JOIN public.revision r ON r.agencia_id = o.agencia_id AND r.oferta_id = o.id
      AND r.id = o.revision_publica_id
    WHERE a.slug = buscada AND a.estado = 'activa' $$;
REVOKE ALL ON FUNCTION ficha_publica(text, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION ficha_publica(text, text) TO inmorural_api;
GRANT SELECT (nombre, contacto) ON agencia TO inmorural_funciones;
GRANT SELECT (agencia_id, id, inmueble_id, referencia, operacion, visibilidad, disponibilidad,
  revision_publica_id) ON oferta TO inmorural_funciones;
GRANT SELECT (agencia_id, id, tipo) ON inmueble TO inmorural_funciones;
GRANT SELECT (agencia_id, id, oferta_id, titulo, zona, descripcion, precio_tipo, importe, moneda,
  base, ofrecida_m2, terreno_m2, cubierta_m2, financiacion, destacados)
  ON revision TO inmorural_funciones;
CREATE POLICY oferta_de_funciones ON oferta FOR SELECT TO inmorural_funciones USING (true);
CREATE POLICY inmueble_de_funciones ON inmueble FOR SELECT TO inmorural_funciones USING (true);
CREATE POLICY revision_de_funciones ON revision FOR SELECT TO inmorural_funciones USING (true);
ALTER FUNCTION ficha_publica(text, text) OWNER TO inmorural_funciones;
"""


def upgrade() -> None:
    op.execute(TABLA)
    op.execute(FICHA_PUBLICA)


def downgrade() -> None:
    """Solo para bases de ensayo: borra las preparaciones."""
    op.execute("""
SET ROLE inmorural_funciones;
DROP FUNCTION ficha_publica(text, text);
RESET ROLE;
DROP POLICY revision_de_funciones ON revision;
DROP POLICY inmueble_de_funciones ON inmueble;
DROP POLICY oferta_de_funciones ON oferta;
REVOKE SELECT (agencia_id, id, oferta_id, titulo, zona, descripcion, precio_tipo, importe, moneda,
  base, ofrecida_m2, terreno_m2, cubierta_m2, financiacion, destacados)
  ON revision FROM inmorural_funciones;
REVOKE SELECT (agencia_id, id, tipo) ON inmueble FROM inmorural_funciones;
REVOKE SELECT (agencia_id, id, inmueble_id, referencia, operacion, visibilidad, disponibilidad,
  revision_publica_id) ON oferta FROM inmorural_funciones;
REVOKE SELECT (nombre, contacto) ON agencia FROM inmorural_funciones;
DROP TABLE preparacion;
""")
