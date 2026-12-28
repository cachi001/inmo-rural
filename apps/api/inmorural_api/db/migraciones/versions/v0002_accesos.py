"""Accesos que cruzan el límite de una agencia: lecturas previas, plataforma y personas.

Son las decisiones 3 a 5 y 12 del diseño de C-02. Los roles los crea `usuarios.py`.
"""

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

PERSONA_ACTUAL = """
CREATE FUNCTION persona_actual() RETURNS uuid LANGUAGE sql STABLE PARALLEL SAFE
  RETURN nullif(current_setting('inmorural.persona', true), '')::uuid
"""

# Las políticas se suman: sin «no hay agencia», una consulta en A mostraría vínculos de B.
VINCULOS_PROPIOS = """
CREATE POLICY membresia_propia ON membresia FOR SELECT TO inmorural_api
  USING (agencia_actual() IS NULL AND persona_id = persona_actual() AND estado = 'activa');
CREATE POLICY agencia_de_mis_vinculos ON agencia FOR SELECT TO inmorural_api
  USING (agencia_actual() IS NULL AND estado = 'activa' AND EXISTS (
    SELECT FROM membresia m WHERE m.agencia_id = agencia.id
      AND m.persona_id = persona_actual() AND m.estado = 'activa'));
"""

# Devuelve solo el identificador. Los permisos se dan antes de cambiar el dueño.
AGENCIA_POR_SLUG = """
CREATE FUNCTION agencia_por_slug(buscado text) RETURNS uuid
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT id FROM public.agencia WHERE slug = buscado AND estado = 'activa' $$;
REVOKE ALL ON FUNCTION agencia_por_slug(text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION agencia_por_slug(text) TO inmorural_api;
ALTER FUNCTION agencia_por_slug(text) OWNER TO inmorural_funciones;
GRANT SELECT (id, slug, estado) ON agencia TO inmorural_funciones;
CREATE POLICY agencia_de_funciones ON agencia FOR SELECT TO inmorural_funciones USING (true);
"""

# Para saber quién inició sesión, o reutilizar a alguien ya registrado. Devuelve solo el
# identificador: ni la API ni plataforma pueden recorrer las personas con esto.
PERSONA_POR_IDENTIDAD = """
CREATE FUNCTION persona_por_identidad(emisor_buscado text, sujeto_buscado text) RETURNS uuid
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT id FROM public.persona
    WHERE emisor = emisor_buscado AND sujeto = sujeto_buscado $$;
REVOKE ALL ON FUNCTION persona_por_identidad(text, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION persona_por_identidad(text, text) TO inmorural_api, inmorural_plataforma;
ALTER FUNCTION persona_por_identidad(text, text) OWNER TO inmorural_funciones;
GRANT SELECT (id, emisor, sujeto) ON persona TO inmorural_funciones;
CREATE POLICY persona_de_funciones ON persona FOR SELECT TO inmorural_funciones USING (true);
"""

# Plataforma trabaja siempre con una agencia fijada: valen las políticas de agencia.
PLATAFORMA = """
GRANT SELECT (id, estado, version),
  INSERT (id, slug, nombre, contacto, estado, zona_horaria),
  UPDATE (estado, motivo_estado, version)
  ON agencia TO inmorural_plataforma;
GRANT INSERT (id, emisor, sujeto, nombre) ON persona TO inmorural_plataforma;
GRANT INSERT ON membresia, comando TO inmorural_plataforma;
CREATE POLICY persona_alta_de_plataforma ON persona FOR INSERT TO inmorural_plataforma
  WITH CHECK (true);
"""

# Cada persona ve su registro; con una agencia fijada, quienes tienen o tuvieron vínculo.
PERSONAS_VISIBLES = """
GRANT SELECT ON persona TO inmorural_api;
CREATE POLICY persona_visible ON persona FOR SELECT TO inmorural_api
  USING (id = persona_actual() OR EXISTS (
    SELECT FROM membresia m
    WHERE m.agencia_id = agencia_actual() AND m.persona_id = persona.id));
"""


def upgrade() -> None:
    for orden in (
        PERSONA_ACTUAL,
        VINCULOS_PROPIOS,
        AGENCIA_POR_SLUG,
        PERSONA_POR_IDENTIDAD,
        PLATAFORMA,
        PERSONAS_VISIBLES,
    ):
        op.execute(orden)


def downgrade() -> None:
    """Solo para bases de ensayo."""
    op.execute("""
DROP POLICY persona_visible ON persona;
DROP POLICY persona_alta_de_plataforma ON persona;
DROP POLICY agencia_de_funciones ON agencia;
DROP POLICY persona_de_funciones ON persona;
DROP POLICY agencia_de_mis_vinculos ON agencia;
DROP POLICY membresia_propia ON membresia;
REVOKE SELECT ON persona FROM inmorural_api;
REVOKE ALL ON agencia, persona, membresia, comando FROM inmorural_plataforma;
REVOKE ALL ON agencia, persona FROM inmorural_funciones;
SET ROLE inmorural_funciones;
DROP FUNCTION agencia_por_slug(text);
DROP FUNCTION persona_por_identidad(text, text);
RESET ROLE;
DROP FUNCTION persona_actual();
""")
