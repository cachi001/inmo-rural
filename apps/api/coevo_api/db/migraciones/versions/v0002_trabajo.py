"""Cola de tareas en segundo plano, separada por agencia.

Correspondencia: `Definitiva/anexos/modelo.dbml`, tabla `trabajo`.
"""

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None

TABLA = """
CREATE TABLE trabajo (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  comando_id uuid NOT NULL,
  tipo text NOT NULL CHECK (tipo IN ('preparar_copia')),
  recurso_id uuid NOT NULL,
  estado text NOT NULL DEFAULT 'pendiente'
    CHECK (estado IN ('pendiente', 'procesando', 'completo', 'revision')),
  intentos integer NOT NULL DEFAULT 0 CHECK (intentos >= 0),
  disponible_en timestamptz NOT NULL DEFAULT now(),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, comando_id, tipo, recurso_id),
  FOREIGN KEY (agencia_id, comando_id) REFERENCES comando (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
CREATE INDEX trabajo_disponible ON trabajo (estado, disponible_en, agencia_id, id);
"""

# La API agrega tareas, siempre en su estado inicial. El trabajador solo cambia su avance.
PERMISOS = """
ALTER TABLE trabajo ENABLE ROW LEVEL SECURITY;
ALTER TABLE trabajo FORCE ROW LEVEL SECURITY;
CREATE POLICY trabajo_de_agencia ON trabajo
  USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual());
GRANT SELECT, INSERT (agencia_id, id, comando_id, tipo, recurso_id) ON trabajo TO coevo_api;
GRANT SELECT, UPDATE (estado, intentos, disponible_en) ON trabajo TO coevo_trabajador;
GRANT SELECT (id, estado) ON agencia TO coevo_trabajador;
"""


def upgrade() -> None:
    op.execute(TABLA)
    op.execute(PERMISOS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra las tareas."""
    op.execute("REVOKE SELECT (id, estado) ON agencia FROM coevo_trabajador")
    op.execute("DROP TABLE trabajo")
