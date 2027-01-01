"""El pedido interno vale para una sola versión de la oferta y su borrador."""

from alembic import op

revision = "0024"
down_revision = "0023"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        "ALTER TABLE revision ADD COLUMN pedido_difusion_version bigint,"
        " ADD COLUMN pedido_difusion_en timestamptz,"
        " ADD CONSTRAINT pedido_difusion_completo CHECK ("
        " (pedido_difusion_version IS NULL) = (pedido_difusion_en IS NULL)"
        " AND pedido_difusion_version > 0)"
    )


def downgrade() -> None:
    op.execute(
        "ALTER TABLE revision DROP COLUMN pedido_difusion_version, DROP COLUMN pedido_difusion_en"
    )
