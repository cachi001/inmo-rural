"""Fotos privadas: el original, su copia depurada y el permiso para usarla (C-11a).

Correspondencia: `Definitiva/anexos/modelo.dbml` (`archivo`). Solo agrega. `foto_revision`
llega con C-11b.
"""

from alembic import op

revision = "0012"
down_revision = "0011"
branch_labels = None
depends_on = None

TABLA = """
CREATE TABLE archivo (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  revision_origen_id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  clave text NOT NULL CHECK (length(clave) BETWEEN 1 AND 1024),
  tipo text NOT NULL CHECK (tipo IN ('image/jpeg', 'image/png')),
  bytes bigint NOT NULL CHECK (bytes > 0),
  estado text NOT NULL DEFAULT 'pendiente'
    CHECK (estado IN ('pendiente', 'listo', 'autorizado', 'revocado', 'fallido')),
  copia text CHECK (length(copia) BETWEEN 1 AND 1024),
  derecho text CHECK (length(derecho) BETWEEN 1 AND 500 AND derecho ~ '[[:alnum:]]'),
  actor_id uuid NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, clave),
  FOREIGN KEY (agencia_id, revision_origen_id) REFERENCES revision (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  -- Listo y autorizado tienen copia depurada; autorizado, además, la evidencia del derecho.
  CONSTRAINT archivo_listo_con_copia
    CHECK (estado NOT IN ('listo', 'autorizado') OR copia IS NOT NULL),
  CONSTRAINT archivo_autorizado_con_derecho CHECK (estado <> 'autorizado' OR derecho IS NOT NULL)
);
CREATE INDEX archivo_por_estado ON archivo (agencia_id, estado);
"""

# Revocado es terminal: ni la API ni un intento tardío del trabajador lo cambian. Los errores no
# llevan datos de la fila.
DISPARADORES = """
CREATE FUNCTION archivo_revocado() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'Un archivo revocado no cambia' USING ERRCODE = 'check_violation';
END
$$;
CREATE TRIGGER archivo_revocado BEFORE UPDATE ON archivo
  FOR EACH ROW WHEN (OLD.estado = 'revocado') EXECUTE FUNCTION archivo_revocado();
"""

# La API recibe, consulta, autoriza y revoca. El trabajador solo lee lo que necesita para la copia
# y anota su resultado. El origen, la clave del original, el tipo y el tamaño no cambian.
PERMISOS = """
GRANT SELECT,
  INSERT (agencia_id, id, revision_origen_id, clave, tipo, bytes, actor_id),
  UPDATE (estado, version, derecho, actor_id)
  ON archivo TO inmorural_api;
GRANT SELECT (agencia_id, id, revision_origen_id, version, clave, estado, copia),
  UPDATE (estado, version, copia)
  ON archivo TO inmorural_trabajador;
"""


def upgrade() -> None:
    op.execute(TABLA)
    op.execute("ALTER TABLE archivo ENABLE ROW LEVEL SECURITY")
    op.execute("ALTER TABLE archivo FORCE ROW LEVEL SECURITY")
    op.execute(
        "CREATE POLICY archivo_de_agencia ON archivo"
        " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
    )
    op.execute(DISPARADORES)
    op.execute(PERMISOS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra los registros de archivos. Los objetos quedan huérfanos."""
    op.execute("DROP TABLE archivo")
    op.execute("DROP FUNCTION archivo_revocado()")
