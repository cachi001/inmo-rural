"""Solicitudes de alta, contraseña temporal y datos de contacto de cada inmobiliaria (C-14).

Correspondencia: `Definitiva/anexos/modelo.dbml`. Solo agrega: la versión anterior sigue
funcionando. `agencia.contacto` se conserva hasta una entrega posterior.
"""

from alembic import op

revision = "0007"
down_revision = "0006"
branch_labels = None
depends_on = None

CORREO = r"'^[^@[:space:]]+@[^@[:space:]]+$'"
TELEFONO = r"'^[+(]?[0-9][0-9 ()-]*$'"

# Opcionales: las agencias anteriores no tienen estos datos hasta que se editan.
DATOS_DE_AGENCIA = f"""
ALTER TABLE agencia
  ADD COLUMN provincia_id text CHECK (provincia_id ~ '^[0-9]{{2}}$'),
  ADD COLUMN localidad_id text CHECK (localidad_id ~ '^[0-9]{{8,11}}$'),
  ADD COLUMN whatsapp text CHECK (length(whatsapp) BETWEEN 6 AND 30 AND whatsapp ~ {TELEFONO}),
  ADD COLUMN correo text CHECK (length(correo) <= 254 AND correo ~ {CORREO}),
  ADD COLUMN matricula text CHECK (length(matricula) BETWEEN 1 AND 40),
  ADD COLUMN direccion text CHECK (length(direccion) BETWEEN 1 AND 150);
"""

# Sin quitar FORCE, el dueño de la tabla tampoco puede cambiar las filas.
REPARTIR_CONTACTO = f"""
ALTER TABLE agencia NO FORCE ROW LEVEL SECURITY;
UPDATE agencia SET correo = contacto WHERE contacto ~ {CORREO};
UPDATE agencia SET whatsapp = contacto
  WHERE length(contacto) BETWEEN 6 AND 30 AND contacto ~ {TELEFONO};
ALTER TABLE agencia FORCE ROW LEVEL SECURITY;
"""  # noqa: S608

SOLICITUD = f"""
CREATE TABLE solicitud_alta (
  id uuid PRIMARY KEY,
  version bigint NOT NULL DEFAULT 1 CHECK (version >= 1),
  estado text NOT NULL DEFAULT 'pendiente'
    CHECK (estado IN ('pendiente', 'aprobada', 'rechazada')),
  nombre text NOT NULL CHECK (length(nombre) BETWEEN 1 AND 80),
  slug text NOT NULL CHECK (length(slug) <= 40 AND slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  provincia_id text NOT NULL CHECK (provincia_id ~ '^[0-9]{{2}}$'),
  localidad_id text NOT NULL CHECK (localidad_id ~ '^[0-9]{{8,11}}$'),
  whatsapp text NOT NULL CHECK (length(whatsapp) BETWEEN 6 AND 30 AND whatsapp ~ {TELEFONO}),
  correo text NOT NULL CHECK (length(correo) <= 254 AND correo ~ {CORREO}),
  matricula text CHECK (length(matricula) BETWEEN 1 AND 40),
  encargado_nombre text NOT NULL CHECK (length(encargado_nombre) BETWEEN 1 AND 80),
  encargado_correo text NOT NULL
    CHECK (length(encargado_correo) <= 254 AND encargado_correo ~ {CORREO}),
  creado_en timestamptz NOT NULL DEFAULT now(),
  resuelta_en timestamptz,
  resuelta_por uuid REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  motivo text,
  agencia_id uuid UNIQUE REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  encargado_id uuid REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  -- Una aprobada puede conservar el motivo de un rechazo anterior.
  CONSTRAINT solicitud_alta_resolucion CHECK (CASE estado
    WHEN 'pendiente'
      THEN num_nonnulls(resuelta_en, resuelta_por, motivo, agencia_id, encargado_id) = 0
    WHEN 'rechazada'
      THEN num_nulls(resuelta_en, resuelta_por, motivo) = 0
        AND num_nonnulls(agencia_id, encargado_id) = 0
    ELSE num_nulls(resuelta_en, resuelta_por, agencia_id, encargado_id) = 0
  END)
);
CREATE UNIQUE INDEX solicitud_alta_pendiente_unica
  ON solicitud_alta (lower(encargado_correo)) WHERE estado = 'pendiente';
CREATE INDEX solicitud_alta_por_estado ON solicitud_alta (estado, creado_en, id);
"""

# La fila existe mientras la persona no cambie la contraseña. La contraseña no se guarda.
ACCESO = """
CREATE TABLE acceso_temporal (
  persona_id uuid PRIMARY KEY REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  agencia_id uuid NOT NULL REFERENCES agencia ON DELETE RESTRICT ON UPDATE RESTRICT,
  emitida_por uuid NOT NULL REFERENCES persona ON DELETE RESTRICT ON UPDATE RESTRICT,
  vence_en timestamptz NOT NULL,
  huella text NOT NULL,
  creado_en timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX acceso_temporal_por_agencia ON acceso_temporal (agencia_id);
"""

# La API agrega solicitudes y no puede leerlas: el estado inicial lo pone la base.
PERMISOS_DE_SOLICITUD = """
ALTER TABLE solicitud_alta ENABLE ROW LEVEL SECURITY;
ALTER TABLE solicitud_alta FORCE ROW LEVEL SECURITY;
CREATE POLICY solicitud_publica ON solicitud_alta FOR INSERT TO inmorural_api
  WITH CHECK (estado = 'pendiente');
CREATE POLICY solicitud_de_plataforma ON solicitud_alta TO inmorural_plataforma
  USING (true) WITH CHECK (true);
GRANT INSERT (id, nombre, slug, provincia_id, localidad_id, whatsapp, correo, matricula,
  encargado_nombre, encargado_correo) ON solicitud_alta TO inmorural_api;
GRANT SELECT, INSERT, UPDATE (version, estado, slug, resuelta_en, resuelta_por, motivo,
  agencia_id, encargado_id) ON solicitud_alta TO inmorural_plataforma;
"""

# Cada persona ve la suya y la quita al cambiar la contraseña, si no venció. Una agencia ve y
# reemplaza solo las que emitió, y emite solo para quien tiene vínculo con ella.
PERMISOS_DE_ACCESO = """
ALTER TABLE acceso_temporal ENABLE ROW LEVEL SECURITY;
ALTER TABLE acceso_temporal FORCE ROW LEVEL SECURITY;
CREATE POLICY acceso_propio ON acceso_temporal FOR SELECT TO inmorural_api
  USING (persona_id = persona_actual());
CREATE POLICY acceso_propio_cambiado ON acceso_temporal FOR DELETE TO inmorural_api
  USING (persona_id = persona_actual());
CREATE POLICY acceso_de_agencia ON acceso_temporal FOR SELECT TO inmorural_api
  USING (agencia_id = agencia_actual());
CREATE POLICY acceso_emitido ON acceso_temporal FOR INSERT TO inmorural_api
  WITH CHECK (agencia_id = agencia_actual() AND EXISTS (
    SELECT FROM membresia m WHERE m.agencia_id = acceso_temporal.agencia_id
      AND m.persona_id = acceso_temporal.persona_id AND m.estado <> 'revocada'));
CREATE POLICY acceso_reemplazado ON acceso_temporal FOR UPDATE TO inmorural_api
  USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual());
CREATE POLICY acceso_visto_por_plataforma ON acceso_temporal FOR SELECT TO inmorural_plataforma
  USING (true);
CREATE POLICY acceso_emitido_por_plataforma ON acceso_temporal FOR INSERT TO inmorural_plataforma
  WITH CHECK (agencia_id = agencia_actual());
CREATE POLICY acceso_reemplazado_por_plataforma ON acceso_temporal
  FOR UPDATE TO inmorural_plataforma
  USING (agencia_id = agencia_actual()) WITH CHECK (agencia_id = agencia_actual());
GRANT SELECT, INSERT (persona_id, agencia_id, emitida_por, vence_en, huella),
  UPDATE (emitida_por, vence_en, huella), DELETE ON acceso_temporal TO inmorural_api;
GRANT SELECT (persona_id, agencia_id, vence_en),
  INSERT (persona_id, agencia_id, emitida_por, vence_en, huella),
  UPDATE (emitida_por, vence_en, huella) ON acceso_temporal TO inmorural_plataforma;
"""

# Las invitaciones dejaron de existir en el contrato. La tabla queda porque `membresia` la señala.
PERMISOS_DE_API = """
GRANT UPDATE (provincia_id, localidad_id, whatsapp, correo, matricula, direccion)
  ON agencia TO inmorural_api;
GRANT INSERT (id, emisor, sujeto, nombre) ON persona TO inmorural_api;
CREATE POLICY persona_alta_de_api ON persona FOR INSERT TO inmorural_api WITH CHECK (true);
REVOKE ALL ON invitacion FROM inmorural_api;
"""

# Plataforma lista las agencias con su contacto, sin equipo ni cartera. De los comandos ve solo
# los de quien administra: los demás cuentan qué hace cada inmobiliaria.
PERMISOS_DE_PLATAFORMA = """
GRANT SELECT (slug, nombre, provincia_id, localidad_id, whatsapp, correo, motivo_estado, creado_en),
  INSERT (provincia_id, localidad_id, whatsapp, correo, matricula, direccion)
  ON agencia TO inmorural_plataforma;
CREATE POLICY agencia_de_plataforma ON agencia FOR SELECT TO inmorural_plataforma USING (true);
GRANT SELECT, UPDATE (estado, recurso_id, codigo, version_resultado)
  ON comando TO inmorural_plataforma;
CREATE POLICY comando_propio_de_plataforma ON comando AS RESTRICTIVE TO inmorural_plataforma
  USING (persona_id = persona_actual()) WITH CHECK (persona_id = persona_actual());
GRANT INSERT ON actividad TO inmorural_plataforma;
"""

# Responden lo justo para reactivar y para mostrar quién resolvió, sin abrir las tablas.
FUNCIONES = """
CREATE FUNCTION tiene_encargado_activo(buscada uuid) RETURNS boolean
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT EXISTS (SELECT 1 FROM public.membresia m WHERE m.agencia_id = buscada
    AND m.perfil = 'encargado' AND m.estado = 'activa') $$;
CREATE FUNCTION nombre_de_administrador(buscado uuid) RETURNS text
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT p.nombre FROM public.persona p
    JOIN public.administrador a ON a.persona_id = p.id WHERE p.id = buscado $$;
REVOKE ALL ON FUNCTION tiene_encargado_activo(uuid), nombre_de_administrador(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION tiene_encargado_activo(uuid), nombre_de_administrador(uuid)
  TO inmorural_plataforma;
ALTER FUNCTION tiene_encargado_activo(uuid) OWNER TO inmorural_funciones;
ALTER FUNCTION nombre_de_administrador(uuid) OWNER TO inmorural_funciones;
GRANT SELECT (agencia_id, perfil, estado) ON membresia TO inmorural_funciones;
GRANT SELECT (nombre) ON persona TO inmorural_funciones;
CREATE POLICY membresia_de_funciones ON membresia
  FOR SELECT TO inmorural_funciones USING (true);
"""

# Para reemplazar la contraseña hace falta la cuenta de Clerk, que plataforma no puede leer. Solo
# la del encargado inicial, y mientras no cambie la que emitió esa misma inmobiliaria.
SUJETO_DEL_ENCARGADO = """
CREATE FUNCTION sujeto_del_encargado_inicial(buscada uuid) RETURNS text
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT p.sujeto FROM public.solicitud_alta s
    JOIN public.acceso_temporal t ON t.persona_id = s.encargado_id AND t.agencia_id = s.agencia_id
    JOIN public.persona p ON p.id = s.encargado_id WHERE s.agencia_id = buscada $$;
REVOKE ALL ON FUNCTION sujeto_del_encargado_inicial(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION sujeto_del_encargado_inicial(uuid) TO inmorural_plataforma;
ALTER FUNCTION sujeto_del_encargado_inicial(uuid) OWNER TO inmorural_funciones;
GRANT SELECT (agencia_id, encargado_id) ON solicitud_alta TO inmorural_funciones;
GRANT SELECT (persona_id, agencia_id) ON acceso_temporal TO inmorural_funciones;
CREATE POLICY solicitud_de_funciones ON solicitud_alta
  FOR SELECT TO inmorural_funciones USING (true);
CREATE POLICY acceso_de_funciones ON acceso_temporal
  FOR SELECT TO inmorural_funciones USING (true);
"""

# Antes de sumar a alguien que ya tiene cuenta. «ocupado»: no terminó su primer ingreso, y quien
# lo sumó conoce su contraseña; vincularlo a otra inmobiliaria le daría también ese acceso.
# «libre»: tampoco lo terminó, pero ya no está en ninguna, así que se le puede emitir otra.
# Quien administra la plataforma nunca está libre.
SITUACION_DE_ACCESO = """
CREATE FUNCTION situacion_de_acceso(buscada uuid) RETURNS text
  LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ SELECT CASE WHEN EXISTS (SELECT 1 FROM public.membresia m
        WHERE m.persona_id = t.persona_id AND m.estado <> 'revocada')
      OR EXISTS (SELECT 1 FROM public.administrador a WHERE a.persona_id = t.persona_id)
      THEN 'ocupado' ELSE 'libre' END
    FROM public.acceso_temporal t WHERE t.persona_id = buscada $$;
CREATE FUNCTION liberar_acceso(buscada uuid) RETURNS boolean
  LANGUAGE sql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, pg_temp
  AS $$ WITH quitado AS (DELETE FROM public.acceso_temporal t WHERE t.persona_id = buscada
      AND NOT EXISTS (SELECT 1 FROM public.membresia m
        WHERE m.persona_id = t.persona_id AND m.estado <> 'revocada')
      AND NOT EXISTS (SELECT 1 FROM public.administrador a WHERE a.persona_id = t.persona_id)
      RETURNING 1)
    SELECT EXISTS (SELECT 1 FROM quitado) $$;
REVOKE ALL ON FUNCTION situacion_de_acceso(uuid), liberar_acceso(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION situacion_de_acceso(uuid), liberar_acceso(uuid)
  TO inmorural_api, inmorural_plataforma;
ALTER FUNCTION situacion_de_acceso(uuid) OWNER TO inmorural_funciones;
ALTER FUNCTION liberar_acceso(uuid) OWNER TO inmorural_funciones;
GRANT SELECT (persona_id) ON membresia TO inmorural_funciones;
GRANT DELETE ON acceso_temporal TO inmorural_funciones;
CREATE POLICY acceso_liberado_por_funciones ON acceso_temporal
  FOR DELETE TO inmorural_funciones USING (true);
"""


def upgrade() -> None:
    for orden in (
        DATOS_DE_AGENCIA,
        REPARTIR_CONTACTO,
        SOLICITUD,
        ACCESO,
        PERMISOS_DE_SOLICITUD,
        PERMISOS_DE_ACCESO,
        PERMISOS_DE_API,
        PERMISOS_DE_PLATAFORMA,
        FUNCIONES,
        SUJETO_DEL_ENCARGADO,
        SITUACION_DE_ACCESO,
    ):
        op.execute(orden)


def downgrade() -> None:
    """Solo para bases de ensayo: borra las solicitudes y los accesos temporales."""
    op.execute("""
SET ROLE inmorural_funciones;
DROP FUNCTION tiene_encargado_activo(uuid);
DROP FUNCTION nombre_de_administrador(uuid);
DROP FUNCTION sujeto_del_encargado_inicial(uuid);
DROP FUNCTION situacion_de_acceso(uuid);
DROP FUNCTION liberar_acceso(uuid);
RESET ROLE;
DROP POLICY membresia_de_funciones ON membresia;
REVOKE SELECT (agencia_id, persona_id, perfil, estado) ON membresia FROM inmorural_funciones;
REVOKE SELECT (nombre) ON persona FROM inmorural_funciones;
REVOKE INSERT ON actividad FROM inmorural_plataforma;
DROP POLICY comando_propio_de_plataforma ON comando;
REVOKE SELECT, UPDATE (estado, recurso_id, codigo, version_resultado)
  ON comando FROM inmorural_plataforma;
DROP POLICY agencia_de_plataforma ON agencia;
REVOKE SELECT (slug, nombre, motivo_estado, creado_en) ON agencia FROM inmorural_plataforma;
GRANT SELECT, INSERT, UPDATE ON invitacion TO inmorural_api;
DROP POLICY persona_alta_de_api ON persona;
REVOKE INSERT (id, emisor, sujeto, nombre) ON persona FROM inmorural_api;
DROP TABLE acceso_temporal, solicitud_alta;
ALTER TABLE agencia DROP COLUMN provincia_id, DROP COLUMN localidad_id, DROP COLUMN whatsapp,
  DROP COLUMN correo, DROP COLUMN matricula, DROP COLUMN direccion;
""")
