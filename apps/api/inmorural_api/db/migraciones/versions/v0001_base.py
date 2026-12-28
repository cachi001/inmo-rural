"""Nueve tablas base, separadas por agencia.

Correspondencia: `Definitiva/anexos/modelo.dbml`. Las otras once tablas llegan
con la ficha que las usa.
"""

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None

TABLAS = """
CREATE TABLE agencia (
  id uuid PRIMARY KEY,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  slug text NOT NULL UNIQUE
    CHECK (length(slug) <= 40 AND slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  nombre text NOT NULL CHECK (length(nombre) BETWEEN 1 AND 80),
  contacto text NOT NULL CHECK (length(contacto) BETWEEN 1 AND 150),
  estado text NOT NULL CHECK (estado IN ('activa', 'suspendida')),
  motivo_estado text,
  zona_horaria text NOT NULL CHECK (length(zona_horaria) BETWEEN 1 AND 80),
  creado_en timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE persona (
  id uuid PRIMARY KEY,
  emisor text NOT NULL,
  sujeto text NOT NULL,
  nombre text NOT NULL,
  legado_id uuid UNIQUE,
  creado_en timestamptz NOT NULL DEFAULT now(),
  UNIQUE (emisor, sujeto)
);

CREATE TABLE invitacion (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  destino text NOT NULL,
  referencia_prueba text NOT NULL,
  perfil text NOT NULL CHECK (perfil IN ('responsable', 'operador', 'soporte')),
  vence_en timestamptz NOT NULL,
  estado text NOT NULL CHECK (estado IN ('pendiente', 'aceptada', 'vencida', 'cancelada')),
  motivo_cancelacion text,
  aceptada_por uuid REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  emitida_por uuid NOT NULL REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id)
);
CREATE UNIQUE INDEX invitacion_pendiente_unica
  ON invitacion (agencia_id, lower(destino)) WHERE estado = 'pendiente';
CREATE INDEX invitacion_vigencia ON invitacion (agencia_id, estado, vence_en);

CREATE TABLE membresia (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  persona_id uuid NOT NULL REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  perfil text NOT NULL CHECK (perfil IN ('responsable', 'operador', 'soporte')),
  estado text NOT NULL CHECK (estado IN ('pendiente', 'activa', 'suspendida', 'revocada')),
  invitacion_id uuid,
  cambio_en timestamptz NOT NULL DEFAULT now(),
  cambio_por uuid NOT NULL REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  motivo text,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, invitacion_id),
  FOREIGN KEY (agencia_id, invitacion_id) REFERENCES invitacion (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
CREATE UNIQUE INDEX membresia_vigente_unica
  ON membresia (agencia_id, persona_id) WHERE estado <> 'revocada';
CREATE INDEX membresia_por_persona ON membresia (persona_id, estado, agencia_id);

CREATE TABLE inmueble (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  tipo text NOT NULL
    CHECK (tipo IN ('campo', 'lote', 'loteo', 'casa', 'departamento', 'local')),
  codigo text NOT NULL CHECK (length(codigo) BETWEEN 1 AND 80),
  conjunto_id uuid,
  numero_lote text CHECK (length(numero_lote) BETWEEN 1 AND 80),
  fuente text NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, codigo),
  UNIQUE (agencia_id, conjunto_id, numero_lote),
  FOREIGN KEY (agencia_id, conjunto_id) REFERENCES inmueble (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT inmueble_conjunto_y_numero_juntos
    CHECK ((conjunto_id IS NULL) = (numero_lote IS NULL)),
  CONSTRAINT inmueble_solo_un_lote_tiene_conjunto
    CHECK (conjunto_id IS NULL OR (tipo = 'lote' AND conjunto_id <> id))
);

CREATE TABLE oferta (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  inmueble_id uuid NOT NULL,
  referencia text NOT NULL
    CHECK (length(referencia) <= 40 AND referencia ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  operacion text NOT NULL CHECK (operacion IN ('venta', 'alquiler')),
  visibilidad text NOT NULL
    CHECK (visibilidad IN ('borrador', 'publicada', 'oculta', 'retirada')),
  disponibilidad text NOT NULL
    CHECK (disponibilidad IN ('disponible', 'reservada', 'vendida', 'alquilada')),
  revision_publica_id uuid,
  version_comercial bigint NOT NULL DEFAULT 1 CHECK (version_comercial >= 1),
  origen_id uuid,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, referencia),
  UNIQUE (agencia_id, id, inmueble_id),
  FOREIGN KEY (agencia_id, inmueble_id) REFERENCES inmueble (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, origen_id) REFERENCES oferta (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT oferta_cierre_segun_operacion CHECK (
    disponibilidad NOT IN ('vendida', 'alquilada')
    OR (disponibilidad = 'vendida') = (operacion = 'venta')
  )
);
CREATE UNIQUE INDEX oferta_abierta_unica ON oferta (agencia_id, inmueble_id)
  WHERE disponibilidad IN ('disponible', 'reservada') AND visibilidad <> 'retirada';
CREATE INDEX oferta_listado
  ON oferta (agencia_id, visibilidad, disponibilidad, referencia);

CREATE TABLE revision (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  oferta_id uuid NOT NULL,
  numero integer NOT NULL CHECK (numero >= 1),
  estado text NOT NULL CHECK (estado IN
    ('borrador', 'en_revision', 'aprobada', 'rechazada', 'sustituida', 'reemplazada')),
  autor_id uuid NOT NULL,
  titulo text CHECK (length(titulo) BETWEEN 1 AND 80),
  zona text CHECK (length(zona) BETWEEN 1 AND 80),
  descripcion text CHECK (length(descripcion) BETWEEN 1 AND 2000),
  precio_tipo text NOT NULL CHECK (precio_tipo IN ('pendiente', 'consultar', 'informado')),
  importe numeric(18,2) CHECK (importe > 0),
  moneda text CHECK (moneda IN ('USD', 'ARS')),
  base text CHECK (base IN ('total', 'ha')),
  ofrecida_m2 numeric(18,4) CHECK (ofrecida_m2 > 0),
  terreno_m2 numeric(18,4) CHECK (terreno_m2 > 0),
  cubierta_m2 numeric(18,4) CHECK (cubierta_m2 > 0),
  financiacion text CHECK (length(financiacion) BETWEEN 1 AND 200),
  destacados jsonb,
  pendientes jsonb NOT NULL DEFAULT '[]' CHECK (jsonb_typeof(pendientes) = 'array'),
  motivo text,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, oferta_id, numero),
  UNIQUE (agencia_id, oferta_id, id),
  FOREIGN KEY (agencia_id, oferta_id) REFERENCES oferta (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, autor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT revision_precio_completo CHECK (
    CASE WHEN precio_tipo = 'informado' THEN num_nulls(importe, moneda, base) = 0
         ELSE num_nonnulls(importe, moneda, base) = 0 END
  ),
  CONSTRAINT revision_hasta_doce_destacados CHECK (
    CASE WHEN destacados IS NULL THEN true
         WHEN jsonb_typeof(destacados) = 'array' THEN jsonb_array_length(destacados) <= 12
         ELSE false END
  ),
  CONSTRAINT revision_relevo_con_motivo
    CHECK (estado <> 'reemplazada' OR coalesce(motivo, '') ~ '[[:alnum:]]')
);
CREATE UNIQUE INDEX revision_abierta_unica ON revision (agencia_id, oferta_id)
  WHERE estado IN ('borrador', 'en_revision');
CREATE UNIQUE INDEX revision_aprobada_unica ON revision (agencia_id, oferta_id)
  WHERE estado = 'aprobada';
CREATE INDEX revision_busqueda ON revision (agencia_id, zona, moneda, importe);

ALTER TABLE oferta ADD FOREIGN KEY (agencia_id, id, revision_publica_id)
  REFERENCES revision (agencia_id, oferta_id, id) ON DELETE RESTRICT ON UPDATE RESTRICT;

CREATE TABLE comando (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  politicas jsonb,
  persona_id uuid NOT NULL REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  clave uuid NOT NULL,
  operacion text NOT NULL,
  firma text NOT NULL,
  estado text NOT NULL CHECK (estado IN ('pendiente', 'confirmado', 'rechazado')),
  recurso_id uuid,
  codigo integer,
  version_resultado bigint CHECK (version_resultado >= 1),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, persona_id, clave),
  CONSTRAINT comando_confirmado_conciliable CHECK (
    estado <> 'confirmado'
    OR operacion NOT IN ('E02_12', 'E02_13', 'E05_02', 'E04_04')
    OR (
      num_nulls(recurso_id, codigo, version_resultado) = 0
      AND codigo = CASE WHEN operacion = 'E04_04' THEN 201 ELSE 200 END
    )
  )
);
CREATE INDEX comando_por_estado ON comando (agencia_id, estado, creado_en);

CREATE TABLE actividad (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  comando_id uuid NOT NULL,
  secuencia integer NOT NULL CHECK (secuencia >= 0),
  tipo text NOT NULL,
  recurso text NOT NULL,
  recurso_id uuid NOT NULL,
  actor_id uuid,
  ocurrido_en timestamptz NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, comando_id, secuencia),
  FOREIGN KEY (agencia_id, comando_id) REFERENCES comando (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, actor_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
CREATE INDEX actividad_por_fecha ON actividad (agencia_id, ocurrido_en, id);
"""

# Al terminar una transacción el ajuste puede quedar vacío y no nulo: los dos son «sin agencia».
AGENCIA_ACTUAL = """
CREATE FUNCTION agencia_actual() RETURNS uuid LANGUAGE sql STABLE PARALLEL SAFE
  RETURN nullif(current_setting('inmorural.agencia', true), '')::uuid
"""

DE_AGENCIA = (
    "invitacion",
    "membresia",
    "inmueble",
    "oferta",
    "revision",
    "comando",
    "actividad",
)

# `persona` queda sin acceso para la API hasta que se valide su regla (decisión 5 de C-02).
# El usuario de migraciones necesita ver todas las agencias para no cargar ensayos sobre datos
# ajenos. En el resto de las tablas también él tiene que fijar una agencia.
PERMISOS = """
ALTER TABLE agencia ENABLE ROW LEVEL SECURITY;
ALTER TABLE agencia FORCE ROW LEVEL SECURITY;
CREATE POLICY agencia_propia ON agencia
  USING (id = agencia_actual()) WITH CHECK (id = agencia_actual());
CREATE POLICY agencia_migraciones ON agencia FOR SELECT TO inmorural_migraciones USING (true);
GRANT SELECT, UPDATE (version, nombre, contacto, zona_horaria) ON agencia TO inmorural_api;

ALTER TABLE persona ENABLE ROW LEVEL SECURITY;
ALTER TABLE persona FORCE ROW LEVEL SECURITY;
CREATE POLICY persona_migraciones ON persona TO inmorural_migraciones
  USING (true) WITH CHECK (true);

GRANT SELECT, INSERT, UPDATE ON invitacion, membresia, inmueble, oferta, revision, comando
  TO inmorural_api;
GRANT SELECT, INSERT ON actividad TO inmorural_api;
"""


def upgrade() -> None:
    op.execute(TABLAS)
    op.execute(AGENCIA_ACTUAL)
    for tabla in DE_AGENCIA:
        op.execute(f"ALTER TABLE {tabla} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"CREATE POLICY {tabla}_de_agencia ON {tabla}"
            " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
        )
    op.execute(PERMISOS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra todo."""
    op.execute("DROP TABLE actividad, comando, revision, oferta, inmueble CASCADE")
    op.execute("DROP TABLE membresia, invitacion, persona, agencia CASCADE")
    op.execute("DROP FUNCTION agencia_actual()")
