"""El perfil que administra la inmobiliaria se llama encargado, no dueño (M16)."""

from alembic import op

revision = "0005"
down_revision = "0004"
branch_labels = None
depends_on = None


def _renombrar(anterior: str, nuevo: str) -> None:
    for tabla in ("membresia", "invitacion"):
        op.execute(f"ALTER TABLE {tabla} DROP CONSTRAINT {tabla}_perfil_check")
        # Sin esto el dueño de la tabla tampoco ve las filas de ninguna agencia.
        op.execute(f"ALTER TABLE {tabla} NO FORCE ROW LEVEL SECURITY")
        op.execute(f"UPDATE {tabla} SET perfil = '{nuevo}' WHERE perfil = '{anterior}'")  # noqa: S608
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"ALTER TABLE {tabla} ADD CONSTRAINT {tabla}_perfil_check"
            f" CHECK (perfil IN ('{nuevo}', 'vendedor', 'colaborador'))"
        )


def upgrade() -> None:
    _renombrar("dueno", "encargado")


def downgrade() -> None:
    """Solo para bases de ensayo."""
    _renombrar("encargado", "dueno")
