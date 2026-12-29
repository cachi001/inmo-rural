"""Permiso de difusión de cada revisión e historial editorial de cada oferta (C-08).

Correspondencia: `Definitiva/anexos/modelo.dbml` (`autorizacion` y `publicacion`). Solo agrega.
"""

from alembic import op

revision = "0008"
down_revision = "0007"
branch_labels = None
depends_on = None

# Lo que se publica de una revisión. Si cambia en un borrador, el permiso deja de valer.
CONTENIDO = (
    "titulo, zona, descripcion, precio_tipo, importe, moneda, base, ofrecida_m2, terreno_m2,"
    " cubierta_m2, financiacion, destacados, pendientes, uso_actual, acceso, agua, mejoras"
)

TABLAS = """
CREATE TABLE autorizacion (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  revision_id uuid NOT NULL,
  decision text NOT NULL CHECK (decision IN ('autorizada', 'bloqueada')),
  evidencia text NOT NULL CHECK (length(evidencia) BETWEEN 1 AND 500 AND evidencia ~ '[[:alnum:]]'),
  confirmada_en timestamptz NOT NULL,
  responsable_id uuid NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, revision_id),
  FOREIGN KEY (agencia_id, revision_id) REFERENCES revision (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, responsable_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);

CREATE TABLE publicacion (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  oferta_id uuid NOT NULL,
  revision_id uuid NOT NULL,
  accion text NOT NULL CHECK (accion IN
    ('enviar', 'rechazar', 'publicar', 'ocultar', 'proteger_ubicacion', 'mostrar', 'retirar')),
  actor_id uuid NOT NULL,
  motivo text CHECK (length(motivo) BETWEEN 1 AND 500 AND motivo ~ '[[:alnum:]]'),
  version_resultado bigint NOT NULL CHECK (version_resultado >= 1),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, oferta_id, version_resultado),
  FOREIGN KEY (agencia_id, oferta_id, revision_id) REFERENCES revision (agencia_id, oferta_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT publicacion_rechazo_con_motivo CHECK (accion <> 'rechazar' OR motivo IS NOT NULL)
);
CREATE INDEX publicacion_por_fecha ON publicacion (agencia_id, oferta_id, creado_en);
"""

# Un bloqueo se conserva: solo se corrige con otra revisión.
INVALIDAR = f"""
CREATE FUNCTION invalidar_autorizacion() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  DELETE FROM autorizacion
    WHERE agencia_id = NEW.agencia_id AND revision_id = NEW.id AND decision = 'autorizada';
  RETURN NEW;
END
$$;
CREATE TRIGGER revision_cambia_contenido AFTER UPDATE OF {CONTENIDO} ON revision
  FOR EACH ROW WHEN (OLD.estado = 'borrador'
    AND ROW(OLD.{CONTENIDO.replace(", ", ", OLD.")})
      IS DISTINCT FROM ROW(NEW.{CONTENIDO.replace(", ", ", NEW.")}))
  EXECUTE FUNCTION invalidar_autorizacion();
"""  # noqa: S608

PERMISOS = """
GRANT SELECT, INSERT, UPDATE, DELETE ON autorizacion TO inmorural_api;
GRANT SELECT, INSERT ON publicacion TO inmorural_api;
"""


def upgrade() -> None:
    op.execute(TABLAS)
    for tabla in ("autorizacion", "publicacion"):
        op.execute(f"ALTER TABLE {tabla} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"CREATE POLICY {tabla}_de_agencia ON {tabla}"
            " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
        )
    op.execute(INVALIDAR)
    op.execute(PERMISOS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra esos datos."""
    op.execute("DROP TRIGGER revision_cambia_contenido ON revision")
    op.execute("DROP FUNCTION invalidar_autorizacion()")
    op.execute("DROP TABLE publicacion, autorizacion")
