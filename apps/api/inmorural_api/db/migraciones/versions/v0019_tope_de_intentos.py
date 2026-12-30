"""Límite de intentos por tarea y lectura del acceso de quien la pidió (C-20).

Correspondencia: `Definitiva/anexos/modelo.dbml`, tabla `trabajo`. Solo agrega.
"""

from alembic import op

revision = "0019"
down_revision = "0018"
branch_labels = None
depends_on = None

# Reintentar amplía el tope: el número de intento nunca vuelve atrás.
TOPE = "ALTER TABLE trabajo ADD COLUMN tope integer NOT NULL DEFAULT 5 CHECK (tope >= 1)"
PERMISOS = """
GRANT UPDATE (tope) ON trabajo TO inmorural_trabajador;
GRANT SELECT (agencia_id, id, persona_id) ON comando TO inmorural_trabajador;
GRANT SELECT (agencia_id, persona_id, estado) ON membresia TO inmorural_trabajador;
"""


def upgrade() -> None:
    op.execute(TOPE)
    op.execute(PERMISOS)


def downgrade() -> None:
    op.execute(
        "REVOKE SELECT (agencia_id, persona_id, estado) ON membresia FROM inmorural_trabajador"
    )
    op.execute("REVOKE SELECT (agencia_id, id, persona_id) ON comando FROM inmorural_trabajador")
    op.execute("ALTER TABLE trabajo DROP COLUMN tope")
