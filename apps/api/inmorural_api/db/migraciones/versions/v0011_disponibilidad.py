"""Reservas, cierres e importes privados de venta (C-12).

Correspondencia: `Definitiva/anexos/modelo.dbml` (`reserva`, `cierre` e `importe_cierre`).
Solo agrega.
"""

from alembic import op

revision = "0011"
# 0009 y 0010 son de otras fichas: cuando estén en develop, esta pasa a seguir a 0010.
down_revision = "0008"
branch_labels = None
depends_on = None

TABLAS = """
CREATE TABLE reserva (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  oferta_id uuid NOT NULL,
  responsable_id uuid NOT NULL,
  estado text NOT NULL CHECK (estado IN ('activa', 'liberada', 'consumida')),
  final_en timestamptz,
  final_por uuid,
  motivo text CHECK (length(motivo) BETWEEN 1 AND 500 AND motivo ~ '[[:alnum:]]'),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, oferta_id, id),
  FOREIGN KEY (agencia_id, oferta_id) REFERENCES oferta (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, responsable_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, final_por) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT reserva_final_completo CHECK (
    CASE WHEN estado = 'activa' THEN num_nonnulls(final_en, final_por, motivo) = 0
         ELSE num_nulls(final_en, final_por) = 0 END
  ),
  CONSTRAINT reserva_liberada_con_motivo CHECK (estado <> 'liberada' OR motivo IS NOT NULL)
);
CREATE UNIQUE INDEX reserva_activa_unica ON reserva (agencia_id, oferta_id)
  WHERE estado = 'activa';
CREATE INDEX reserva_por_fecha ON reserva (agencia_id, oferta_id, creado_en);

CREATE TABLE cierre (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  oferta_id uuid NOT NULL,
  reserva_id uuid,
  tipo text NOT NULL CHECK (tipo IN ('venta', 'alquiler')),
  fecha timestamptz NOT NULL,
  actor_id uuid NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, oferta_id),
  UNIQUE (agencia_id, reserva_id),
  FOREIGN KEY (agencia_id, oferta_id) REFERENCES oferta (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, oferta_id, reserva_id) REFERENCES reserva (agencia_id, oferta_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
CREATE INDEX cierre_por_fecha ON cierre (agencia_id, fecha, tipo);

CREATE TABLE importe_cierre (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  cierre_id uuid NOT NULL,
  numero integer NOT NULL CHECK (numero >= 1),
  importe numeric(18,2) NOT NULL CHECK (importe > 0 AND importe < 1000000000),
  moneda text NOT NULL DEFAULT 'USD' CHECK (moneda = 'USD'),
  actor_id uuid NOT NULL,
  motivo text NOT NULL CHECK (length(motivo) BETWEEN 1 AND 500 AND motivo ~ '[[:alnum:]]'),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, cierre_id, numero),
  FOREIGN KEY (agencia_id, cierre_id) REFERENCES cierre (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
"""

# Un alquiler no lleva importe. La clave foránea ya exige que el cierre exista en la agencia.
SOLO_VENTAS = """
CREATE FUNCTION importe_solo_de_venta() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF EXISTS (SELECT 1 FROM cierre WHERE agencia_id = NEW.agencia_id AND id = NEW.cierre_id
      AND tipo <> 'venta') THEN
    RAISE EXCEPTION 'solo las ventas llevan importe' USING ERRCODE = 'check_violation';
  END IF;
  RETURN NEW;
END
$$;
CREATE TRIGGER importe_de_venta BEFORE INSERT ON importe_cierre
  FOR EACH ROW EXECUTE FUNCTION importe_solo_de_venta();
"""

# Lo mínimo: una reserva solo se termina, un cierre solo cuenta versiones y un importe no se cambia.
PERMISOS = """
GRANT SELECT, INSERT, UPDATE (estado, final_en, final_por, motivo) ON reserva TO inmorural_api;
GRANT SELECT, INSERT, UPDATE (version) ON cierre TO inmorural_api;
GRANT SELECT, INSERT ON importe_cierre TO inmorural_api;
"""


def upgrade() -> None:
    op.execute(TABLAS)
    for tabla in ("reserva", "cierre", "importe_cierre"):
        op.execute(f"ALTER TABLE {tabla} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"CREATE POLICY {tabla}_de_agencia ON {tabla}"
            " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
        )
    op.execute(SOLO_VENTAS)
    op.execute(PERMISOS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra esos datos."""
    op.execute("DROP TABLE importe_cierre, cierre, reserva")
    op.execute("DROP FUNCTION importe_solo_de_venta()")
