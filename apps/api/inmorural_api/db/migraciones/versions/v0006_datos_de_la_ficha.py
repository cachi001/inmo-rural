"""Uso actual, acceso, agua y mejoras de una revisión (M19)."""

from alembic import op

revision = "0006"
down_revision = "0005"
branch_labels = None
depends_on = None

COLUMNAS = ("uso_actual", "acceso", "agua", "mejoras")


def upgrade() -> None:
    for columna in COLUMNAS:
        op.execute(
            f"ALTER TABLE revision ADD COLUMN {columna} text"
            f" CHECK (length({columna}) BETWEEN 1 AND 200)"
        )


def downgrade() -> None:
    """Solo para bases de ensayo: borra esos datos."""
    for columna in COLUMNAS:
        op.execute(f"ALTER TABLE revision DROP COLUMN {columna}")
