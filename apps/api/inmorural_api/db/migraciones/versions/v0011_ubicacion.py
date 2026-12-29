"""Ubicación de cada revisión y permiso del propietario para mostrarla exacta (C-10).

Correspondencia: `Definitiva/anexos/modelo.dbml` (`ubicacion` y `permiso_precision`). Solo agrega.
PostGIS lo instala el paso de usuarios: hace falta el superusuario.
"""

from alembic import op

revision = "0011"
down_revision = "0010"
branch_labels = None
depends_on = None

TABLAS = """
CREATE TABLE ubicacion (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  revision_id uuid NOT NULL,
  precision text NOT NULL
    CHECK (precision IN ('exacta', 'cercania', 'paraje', 'zona', 'partido')),
  punto_privado geometry(Point, 4326),
  punto_publico geometry(Point, 4326),
  entrada geometry(Point, 4326),
  entrada_confirmada_por uuid,
  entrada_confirmada_en timestamptz,
  permitir_llegada boolean NOT NULL DEFAULT false,
  contorno geometry(MultiPolygon, 4326),
  fuente text CHECK (fuente IN ('manual', 'arba')),
  validado_por uuid,
  area_calculada_m2 numeric(18,4) CHECK (area_calculada_m2 > 0),
  fraccion_confirmada boolean NOT NULL DEFAULT false,
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, revision_id),
  FOREIGN KEY (agencia_id, revision_id) REFERENCES revision (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, entrada_confirmada_por) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, validado_por) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT ubicacion_confirmacion_completa CHECK (
    num_nonnulls(entrada_confirmada_por, entrada_confirmada_en) = 0
    OR num_nulls(entrada, entrada_confirmada_por, entrada_confirmada_en) = 0
  ),
  CONSTRAINT ubicacion_exacta_con_entrada
    CHECK (precision <> 'exacta' OR entrada_confirmada_en IS NOT NULL),
  CONSTRAINT ubicacion_llegada_solo_exacta CHECK (NOT permitir_llegada OR precision = 'exacta'),
  CONSTRAINT ubicacion_contorno_con_fuente CHECK (num_nulls(contorno, fuente) <> 1)
);

CREATE TABLE permiso_precision (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  revision_id uuid NOT NULL,
  entrada geometry(Point, 4326) NOT NULL,
  evidencia text NOT NULL CHECK (length(evidencia) BETWEEN 1 AND 500 AND evidencia ~ '[[:alnum:]]'),
  responsable_id uuid NOT NULL,
  registrada_en timestamptz NOT NULL DEFAULT now(),
  desde timestamptz NOT NULL,
  hasta timestamptz NOT NULL,
  revocada_en timestamptz,
  revocada_por uuid,
  motivo_revocacion text
    CHECK (length(motivo_revocacion) BETWEEN 1 AND 500 AND motivo_revocacion ~ '[[:alnum:]]'),
  PRIMARY KEY (agencia_id, revision_id),
  FOREIGN KEY (agencia_id, revision_id) REFERENCES revision (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, responsable_id) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, revocada_por) REFERENCES membresia (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT permiso_precision_intervalo CHECK (desde < hasta),
  CONSTRAINT permiso_precision_baja_completa
    CHECK (num_nulls(revocada_en, revocada_por, motivo_revocacion) IN (0, 3))
);
"""

# Los errores no llevan datos de la fila.
DISPARADORES = """
CREATE FUNCTION ubicacion_solo_en_borrador() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NOT EXISTS (SELECT FROM revision WHERE agencia_id = NEW.agencia_id AND id = NEW.revision_id
      AND estado = 'borrador') THEN
    RAISE EXCEPTION 'La ubicación solo cambia en un borrador' USING ERRCODE = 'check_violation';
  END IF;
  RETURN NEW;
END
$$;
CREATE TRIGGER ubicacion_solo_en_borrador BEFORE INSERT OR UPDATE ON ubicacion
  FOR EACH ROW EXECUTE FUNCTION ubicacion_solo_en_borrador();

-- Como el contenido (0008): otra ubicación necesita otra vez el permiso de difusión.
CREATE FUNCTION ubicacion_invalida_autorizacion() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  DELETE FROM autorizacion WHERE agencia_id = NEW.agencia_id AND revision_id = NEW.revision_id
    AND decision = 'autorizada';
  RETURN NULL;
END
$$;
CREATE TRIGGER ubicacion_nueva AFTER INSERT ON ubicacion
  FOR EACH ROW EXECUTE FUNCTION ubicacion_invalida_autorizacion();
CREATE TRIGGER ubicacion_cambia AFTER UPDATE ON ubicacion
  FOR EACH ROW WHEN (
    ROW(OLD.precision, OLD.punto_privado, OLD.punto_publico, OLD.entrada, OLD.permitir_llegada,
      OLD.entrada_confirmada_en IS NULL)
    IS DISTINCT FROM
    ROW(NEW.precision, NEW.punto_privado, NEW.punto_publico, NEW.entrada, NEW.permitir_llegada,
      NEW.entrada_confirmada_en IS NULL))
  EXECUTE FUNCTION ubicacion_invalida_autorizacion();

CREATE FUNCTION permiso_precision_revocado() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'La baja de un permiso es definitiva' USING ERRCODE = 'check_violation';
END
$$;
CREATE TRIGGER permiso_precision_revocado BEFORE UPDATE ON permiso_precision
  FOR EACH ROW WHEN (OLD.revocada_en IS NOT NULL)
  EXECUTE FUNCTION permiso_precision_revocado();
"""

# La función pública solo alcanza la precisión y la zona: la base le niega lo privado.
PERMISOS = """
GRANT SELECT, INSERT, UPDATE ON ubicacion TO inmorural_api;
GRANT SELECT, INSERT, UPDATE (revocada_en, revocada_por, motivo_revocacion)
  ON permiso_precision TO inmorural_api;
GRANT SELECT (agencia_id, revision_id, precision, punto_publico)
  ON ubicacion TO inmorural_funciones;
CREATE POLICY ubicacion_de_funciones ON ubicacion FOR SELECT TO inmorural_funciones USING (true);
"""

# Otra función y no la misma con más columnas: la versión anterior de la API sigue leyendo
# `ficha_publica` durante la entrega, y PostgreSQL rechaza una consulta ya preparada si cambia lo
# que devuelve. La anterior se quita en una entrega posterior.
# Una exacta no sale hasta que exista cómo protegerla de inmediato (E02_13, C-13).
FICHA_UBICADA = """
CREATE FUNCTION ficha_publica_ubicada(buscada text, ref text) RETURNS TABLE (
  visibilidad text, disponibilidad text, referencia text, operacion text, tipo text,
  agencia_nombre text, agencia_contacto text, agencia_slug text,
  titulo text, zona text, descripcion text, precio_tipo text, importe numeric, moneda text,
  base text, ofrecida_m2 numeric, terreno_m2 numeric, cubierta_m2 numeric, financiacion text,
  destacados jsonb, ubicacion_precision text, ubicacion_x double precision,
  ubicacion_y double precision)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT o.visibilidad, o.disponibilidad, o.referencia, o.operacion, i.tipo,
      a.nombre, a.contacto, a.slug,
      r.titulo, r.zona, r.descripcion, r.precio_tipo, r.importe, r.moneda, r.base,
      r.ofrecida_m2, r.terreno_m2, r.cubierta_m2, r.financiacion, r.destacados,
      u.precision, public.ST_X(u.punto_publico), public.ST_Y(u.punto_publico)
    FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    JOIN public.inmueble i ON i.agencia_id = o.agencia_id AND i.id = o.inmueble_id
    LEFT JOIN public.revision r ON r.agencia_id = o.agencia_id AND r.oferta_id = o.id
      AND r.id = o.revision_publica_id
    LEFT JOIN public.ubicacion u ON u.agencia_id = r.agencia_id AND u.revision_id = r.id
      AND u.precision <> 'exacta' AND u.punto_publico IS NOT NULL
    WHERE a.slug = buscada AND a.estado = 'activa' $$;
REVOKE ALL ON FUNCTION ficha_publica_ubicada(text, text) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION ficha_publica_ubicada(text, text) TO inmorural_api;
ALTER FUNCTION ficha_publica_ubicada(text, text) OWNER TO inmorural_funciones;
"""


def upgrade() -> None:
    op.execute(TABLAS)
    for tabla in ("ubicacion", "permiso_precision"):
        op.execute(f"ALTER TABLE {tabla} ENABLE ROW LEVEL SECURITY")
        op.execute(f"ALTER TABLE {tabla} FORCE ROW LEVEL SECURITY")
        op.execute(
            f"CREATE POLICY {tabla}_de_agencia ON {tabla}"
            " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
        )
    op.execute(DISPARADORES)
    op.execute(PERMISOS)
    op.execute(FICHA_UBICADA)


def downgrade() -> None:
    """Solo para bases de ensayo: borra las ubicaciones y sus permisos."""
    op.execute("SET ROLE inmorural_funciones")
    op.execute("DROP FUNCTION ficha_publica_ubicada(text, text)")
    op.execute("RESET ROLE")
    op.execute("DROP TABLE permiso_precision, ubicacion")
    op.execute("DROP FUNCTION permiso_precision_revocado(), ubicacion_invalida_autorizacion()")
    op.execute("DROP FUNCTION ubicacion_solo_en_borrador()")
