"""Fotos de cada revisión, en orden, y su lectura pública (C-11b).

Correspondencia: `Definitiva/anexos/modelo.dbml` (`foto_revision`). Solo agrega.
"""

from alembic import op

revision = "0018"
down_revision = "0017"
branch_labels = None
depends_on = None

# La posición única se comprueba al final de cada orden: al revocar una foto, las siguientes
# suben un lugar en una sola orden sin chocar entre sí.
TABLA = """
CREATE TABLE foto_revision (
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  id uuid NOT NULL,
  revision_id uuid NOT NULL,
  archivo_id uuid NOT NULL,
  posicion integer NOT NULL CHECK (posicion BETWEEN 1 AND 30),
  creado_en timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (agencia_id, id),
  UNIQUE (agencia_id, revision_id, archivo_id),
  CONSTRAINT foto_revision_agencia_id_revision_id_posicion_key
    UNIQUE (agencia_id, revision_id, posicion) DEFERRABLE INITIALLY IMMEDIATE,
  FOREIGN KEY (agencia_id, revision_id) REFERENCES revision (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT,
  FOREIGN KEY (agencia_id, archivo_id) REFERENCES archivo (agencia_id, id)
    ON DELETE RESTRICT ON UPDATE RESTRICT
);
"""

# La base también hace cumplir lo que valida la API:
# - Se asocia solo una foto autorizada, de la misma oferta, a un borrador.
# - Una revisión enviada o aprobada no cambia sus fotos, salvo para sacar una revocada.
# Los errores no llevan datos de la fila.
DISPARADORES = """
CREATE FUNCTION foto_revision_asociable() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NOT EXISTS (
    SELECT FROM archivo a
    JOIN revision o ON o.agencia_id = a.agencia_id AND o.id = a.revision_origen_id
    JOIN revision d ON d.agencia_id = a.agencia_id AND d.oferta_id = o.oferta_id
    WHERE a.agencia_id = NEW.agencia_id AND a.id = NEW.archivo_id AND a.estado = 'autorizado'
      AND d.id = NEW.revision_id AND d.estado = 'borrador'
  ) THEN
    RAISE EXCEPTION 'La foto no se puede asociar a esta revisión'
      USING ERRCODE = 'check_violation';
  END IF;
  RETURN NEW;
END
$$;
CREATE TRIGGER foto_revision_asociable BEFORE INSERT ON foto_revision
  FOR EACH ROW EXECUTE FUNCTION foto_revision_asociable();

-- Sobre una revisión enviada solo se corre un lugar hacia arriba, al sacar una revocada. Así el
-- orden aprobado no cambia.
CREATE FUNCTION foto_revision_sin_reordenar() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.posicion <> OLD.posicion - 1 AND NOT EXISTS (
    SELECT FROM revision r WHERE r.agencia_id = OLD.agencia_id AND r.id = OLD.revision_id
      AND r.estado = 'borrador'
  ) THEN
    RAISE EXCEPTION 'Las fotos de una revisión enviada no cambian'
      USING ERRCODE = 'check_violation';
  END IF;
  RETURN NEW;
END
$$;
CREATE TRIGGER foto_revision_sin_reordenar BEFORE UPDATE ON foto_revision
  FOR EACH ROW EXECUTE FUNCTION foto_revision_sin_reordenar();

CREATE FUNCTION foto_revision_congelada() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NOT EXISTS (
    SELECT FROM revision r WHERE r.agencia_id = OLD.agencia_id AND r.id = OLD.revision_id
      AND r.estado = 'borrador'
  ) AND NOT EXISTS (
    SELECT FROM archivo a WHERE a.agencia_id = OLD.agencia_id AND a.id = OLD.archivo_id
      AND a.estado = 'revocado'
  ) THEN
    RAISE EXCEPTION 'Las fotos de una revisión enviada no cambian'
      USING ERRCODE = 'check_violation';
  END IF;
  RETURN OLD;
END
$$;
CREATE TRIGGER foto_revision_congelada BEFORE DELETE ON foto_revision
  FOR EACH ROW EXECUTE FUNCTION foto_revision_congelada();
"""

# La API asocia, reordena y quita. El trabajador no la necesita.
PERMISOS = """
GRANT SELECT, INSERT, DELETE, UPDATE (posicion) ON foto_revision TO inmorural_api;
GRANT SELECT (agencia_id, revision_id, archivo_id, posicion)
  ON foto_revision TO inmorural_funciones;
CREATE POLICY foto_revision_de_funciones ON foto_revision
  FOR SELECT TO inmorural_funciones USING (true);
GRANT SELECT (agencia_id, id, estado, tipo, copia) ON archivo TO inmorural_funciones;
CREATE POLICY archivo_de_funciones ON archivo FOR SELECT TO inmorural_funciones USING (true);
"""

# Las lecturas sin sesión de E04_01, E04_02 y E04_03. Qué oferta se ve lo decide la misma regla que
# la ficha (`situacion_publica`): agencia activa, publicada, disponible y, si es exacta, con permiso
# vigente. Devuelven la clave de la copia, nunca la del original.
PUBLICAS = """
CREATE FUNCTION imagenes_publicas(buscada text, ref text) RETURNS TABLE (archivo_id uuid)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT f.archivo_id FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    JOIN public.foto_revision f ON f.agencia_id = o.agencia_id
      AND f.revision_id = o.revision_publica_id
    JOIN public.archivo x ON x.agencia_id = f.agencia_id AND x.id = f.archivo_id
    WHERE a.slug = buscada AND x.estado = 'autorizado' AND x.copia IS NOT NULL
      AND EXISTS (SELECT FROM public.situacion_publica(buscada, ref) s
        WHERE s.situacion = 'visible')
    ORDER BY f.posicion $$;
CREATE FUNCTION imagen_publica(buscada text, ref text, buscado uuid)
  RETURNS TABLE (tipo text, copia text)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT x.tipo, x.copia FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ref
    JOIN public.foto_revision f ON f.agencia_id = o.agencia_id
      AND f.revision_id = o.revision_publica_id AND f.archivo_id = buscado
    JOIN public.archivo x ON x.agencia_id = f.agencia_id AND x.id = f.archivo_id
    WHERE a.slug = buscada AND x.estado = 'autorizado' AND x.copia IS NOT NULL
      AND EXISTS (SELECT FROM public.situacion_publica(buscada, ref) s
        WHERE s.situacion = 'visible') $$;
-- La portada de cada oferta de una página del catálogo, en una sola consulta.
CREATE FUNCTION portadas_publicas(buscada text, refs text[])
  RETURNS TABLE (referencia text, archivo_id uuid)
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT o.referencia, p.archivo_id FROM public.agencia a
    JOIN public.oferta o ON o.agencia_id = a.id AND o.referencia = ANY (refs)
    CROSS JOIN LATERAL (SELECT f.archivo_id FROM public.foto_revision f
      JOIN public.archivo x ON x.agencia_id = f.agencia_id AND x.id = f.archivo_id
      WHERE f.agencia_id = o.agencia_id AND f.revision_id = o.revision_publica_id
        AND x.estado = 'autorizado' AND x.copia IS NOT NULL
      ORDER BY f.posicion LIMIT 1) p
    WHERE a.slug = buscada AND EXISTS (SELECT FROM
      public.situacion_publica(buscada, o.referencia) s WHERE s.situacion = 'visible') $$;
REVOKE ALL ON FUNCTION imagenes_publicas(text, text) FROM PUBLIC;
REVOKE ALL ON FUNCTION imagen_publica(text, text, uuid) FROM PUBLIC;
REVOKE ALL ON FUNCTION portadas_publicas(text, text[]) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION imagenes_publicas(text, text) TO inmorural_api;
GRANT EXECUTE ON FUNCTION imagen_publica(text, text, uuid) TO inmorural_api;
GRANT EXECUTE ON FUNCTION portadas_publicas(text, text[]) TO inmorural_api;
ALTER FUNCTION imagenes_publicas(text, text) OWNER TO inmorural_funciones;
ALTER FUNCTION imagen_publica(text, text, uuid) OWNER TO inmorural_funciones;
ALTER FUNCTION portadas_publicas(text, text[]) OWNER TO inmorural_funciones;
"""


def upgrade() -> None:
    op.execute(TABLA)
    op.execute("ALTER TABLE foto_revision ENABLE ROW LEVEL SECURITY")
    op.execute("ALTER TABLE foto_revision FORCE ROW LEVEL SECURITY")
    op.execute(
        "CREATE POLICY foto_revision_de_agencia ON foto_revision"
        " USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual())"
    )
    op.execute(DISPARADORES)
    op.execute(PERMISOS)
    op.execute(PUBLICAS)


def downgrade() -> None:
    """Solo para bases de ensayo: borra las asociaciones. Los archivos quedan."""
    op.execute("""
SET ROLE inmorural_funciones;
DROP FUNCTION portadas_publicas(text, text[]);
DROP FUNCTION imagen_publica(text, text, uuid);
DROP FUNCTION imagenes_publicas(text, text);
RESET ROLE;
DROP POLICY archivo_de_funciones ON archivo;
REVOKE SELECT (agencia_id, id, estado, tipo, copia) ON archivo FROM inmorural_funciones;
DROP TABLE foto_revision;
DROP FUNCTION foto_revision_congelada(), foto_revision_sin_reordenar(), foto_revision_asociable();
""")
