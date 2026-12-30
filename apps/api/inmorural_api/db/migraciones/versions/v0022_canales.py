"""Canales externos, sus bajas con constancia y desde cuándo no se ofrece cada oferta (C-24a, M27).

Correspondencia: `Definitiva/anexos/modelo.dbml` (`canal`, `baja_canal` y la columna de `oferta`).
Solo agrega. Las ofertas que ya no se ofrecían quedan sin fecha: no hay canales de entonces.
"""

from alembic import op

revision = "0022"
down_revision = "0021"
branch_labels = None
depends_on = None

# La base mantiene la fecha: vale para reservar, cerrar, ocultar, proteger y retirar, y también
# para la API anterior mientras dura la entrega. Pasar de reservada a vendida no la cambia.
SIN_OFRECER = """
ALTER TABLE oferta ADD COLUMN no_se_ofrece_desde timestamptz;
CREATE FUNCTION oferta_deja_de_ofrecerse() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.visibilidad = 'publicada' AND NEW.disponibilidad = 'disponible' THEN
    NEW.no_se_ofrece_desde := NULL;
  ELSIF OLD.visibilidad = 'publicada' AND OLD.disponibilidad = 'disponible' THEN
    NEW.no_se_ofrece_desde := now();
  ELSE
    NEW.no_se_ofrece_desde := OLD.no_se_ofrece_desde;
  END IF;
  RETURN NEW;
END
$$;
CREATE TRIGGER oferta_deja_de_ofrecerse BEFORE UPDATE ON oferta
  FOR EACH ROW EXECUTE FUNCTION oferta_deja_de_ofrecerse();
CREATE INDEX oferta_sin_ofrecer ON oferta (agencia_id, no_se_ofrece_desde)
  WHERE no_se_ofrece_desde IS NOT NULL;
"""

TABLAS = """
CREATE TABLE canal (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  numero integer NOT NULL CHECK (numero IN (1, 2)),
  nombre text NOT NULL CHECK (length(nombre) BETWEEN 1 AND 80 AND nombre ~ '[[:alnum:]]'),
  titular_id uuid NOT NULL,
  suplente_id uuid NOT NULL,
  plazo_horas integer NOT NULL CHECK (plazo_horas BETWEEN 1 AND 168),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, numero),
  FOREIGN KEY (agencia_id, titular_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, suplente_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT canal_dos_personas CHECK (titular_id <> suplente_id)
);
CREATE TABLE baja_canal (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  oferta_id uuid NOT NULL,
  canal_id uuid NOT NULL,
  -- Cómo se llamaba al confirmar: la constancia es de ese sitio, aunque el canal cambie de nombre.
  canal text NOT NULL CHECK (length(canal) BETWEEN 1 AND 80),
  desde timestamptz NOT NULL,
  resultado text NOT NULL CHECK (resultado IN ('retirada', 'no_publicada')),
  constancia text NOT NULL
    CHECK (length(constancia) BETWEEN 1 AND 500 AND constancia ~ '[[:alnum:]]'),
  actor_id uuid NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, oferta_id, canal_id, desde),
  FOREIGN KEY (agencia_id, oferta_id) REFERENCES oferta (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, canal_id) REFERENCES canal (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
"""

# Una baja confirmada no se corrige ni se borra.
PERMISOS = """
GRANT SELECT, INSERT, UPDATE (version, nombre, titular_id, suplente_id, plazo_horas)
  ON canal TO inmorural_api;
GRANT SELECT, INSERT ON baja_canal TO inmorural_api;
"""


def upgrade() -> None:
    op.execute(SIN_OFRECER)
    op.execute(TABLAS)
    for tabla in ("canal", "baja_canal"):
        op.execute(f"ALTER TABLE {tabla} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"CREATE POLICY {tabla}_de_agencia ON {tabla}"
            " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
        )
    op.execute(PERMISOS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra los canales y sus constancias."""
    op.execute("DROP TABLE baja_canal, canal")
    op.execute("DROP TRIGGER oferta_deja_de_ofrecerse ON oferta")
    op.execute("DROP FUNCTION oferta_deja_de_ofrecerse()")
    op.execute("ALTER TABLE oferta DROP COLUMN no_se_ofrece_desde")
