"""Nombre privado de la imagen, asociado a la membresía que la subió."""

from alembic import op

revision = "0025"
down_revision = "0024"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # actor_id cambia con el permiso. Nunca deducir el autor de una imagen anterior.
    op.execute(
        """
        ALTER TABLE archivo
          ADD COLUMN nombre_original text,
          ADD COLUMN subido_por_id uuid,
          ADD CONSTRAINT archivo_nombre_privado CHECK (
            (nombre_original IS NULL) = (subido_por_id IS NULL)
            AND length(nombre_original) BETWEEN 1 AND 255
            AND nombre_original NOT IN ('.', '..')
            AND strpos(nombre_original, '/') = 0 AND strpos(nombre_original, chr(92)) = 0
            AND nombre_original !~ '[[:cntrl:]]'
          ),
          ADD CONSTRAINT archivo_autor_subida FOREIGN KEY (agencia_id, subido_por_id)
            REFERENCES membresia (agencia_id, id) ON DELETE RESTRICT ON UPDATE RESTRICT
        """
    )
    # La API no puede modificar el nombre ni su autor después del alta.
    op.execute("GRANT INSERT (nombre_original, subido_por_id) ON archivo TO inmorural_api")


def downgrade() -> None:
    """Solo para ensayo. La aplicación anterior puede seguir usando la tabla ampliada."""
    op.execute("ALTER TABLE archivo DROP COLUMN nombre_original, DROP COLUMN subido_por_id")
