"""Perfiles de dueño, vendedor y colaborador; y administración de la plataforma.

Cambio M13 de `knowledge-base/11_cambios_sobre_r14s6.md`.
"""

from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None

CON_PERFIL = ("membresia", "invitacion")


def _cambiar_perfiles(anteriores: tuple[str, ...], nuevos: tuple[str, ...]) -> None:
    casos = " ".join(f"WHEN '{a}' THEN '{n}'" for a, n in zip(anteriores, nuevos, strict=True))
    admitidos = ", ".join(f"'{n}'" for n in nuevos)
    for tabla in CON_PERFIL:
        op.execute(f"ALTER TABLE {tabla} DROP CONSTRAINT {tabla}_perfil_check")
        # Sin esto el dueño de la tabla tampoco ve las filas de ninguna agencia.
        op.execute(f"ALTER TABLE {tabla} NO FORCE ROW LEVEL SECURITY")
        op.execute(f"UPDATE {tabla} SET perfil = CASE perfil {casos} END")  # noqa: S608
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"ALTER TABLE {tabla} ADD CONSTRAINT {tabla}_perfil_check"
            f" CHECK (perfil IN ({admitidos}))"
        )


ANTERIORES = ("responsable", "operador", "soporte")
NUEVOS = ("dueno", "vendedor", "colaborador")

# La API no puede leer ni cambiar esta tabla: solo pregunta por una persona.
ADMINISTRADOR = """
CREATE TABLE administrador (
  persona_id uuid PRIMARY KEY REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  creado_en timestamptz NOT NULL DEFAULT now()
);
ALTER TABLE administrador ENABLE ROW LEVEL SECURITY;
ALTER TABLE administrador FORCE ROW LEVEL SECURITY;
CREATE POLICY administrador_migraciones ON administrador TO inmorural_migraciones
  USING (true) WITH CHECK (true);
CREATE FUNCTION es_administrador(persona uuid) RETURNS boolean
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT EXISTS (SELECT 1 FROM public.administrador a WHERE a.persona_id = persona) $$;
REVOKE ALL ON FUNCTION es_administrador(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION es_administrador(uuid) TO inmorural_api;
ALTER FUNCTION es_administrador(uuid) OWNER TO inmorural_funciones;
GRANT SELECT ON administrador TO inmorural_funciones;
CREATE POLICY administrador_de_funciones ON administrador
  FOR SELECT TO inmorural_funciones USING (true);
"""


def upgrade() -> None:
    _cambiar_perfiles(ANTERIORES, NUEVOS)
    op.execute(ADMINISTRADOR)


def downgrade() -> None:
    """Solo para bases de ensayo: borra y administración."""
    op.execute("SET ROLE inmorural_funciones")
    op.execute("DROP FUNCTION es_administrador(uuid)")
    op.execute("RESET ROLE")
    op.execute("DROP TABLE administrador")
    _cambiar_perfiles(NUEVOS, ANTERIORES)
