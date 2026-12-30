"""Contorno y fracción de lo que se ofrece (C-15).

Las columnas existen desde la 0011. Solo cambia qué anula el permiso de difusión y la confirmación
de la fracción.
"""

from alembic import op

revision = "0014"
down_revision = "0013"
branch_labels = None
depends_on = None

# Confirmar siempre dice quién. Hasta acá nadie podía hacerlo: no hay filas que corregir.
REGLA = """
ALTER TABLE ubicacion ADD CONSTRAINT ubicacion_fraccion_con_responsable
  CHECK (fraccion_confirmada = (validado_por IS NOT NULL));
"""

ANTES = (
    "precision",
    "punto_privado",
    "punto_publico",
    "entrada",
    "permitir_llegada",
    "entrada_confirmada_en IS NULL",
)
AHORA = (*ANTES, "contorno", "fuente", "fraccion_confirmada")


def _cambia(columnas: tuple[str, ...]) -> str:
    """Como el contenido (0008): otra ubicación necesita otra vez el permiso de difusión."""
    viejas, nuevas = (", ".join(f"{fila}.{c}" for c in columnas) for fila in ("OLD", "NEW"))
    return f"""
DROP TRIGGER ubicacion_cambia ON ubicacion;
CREATE TRIGGER ubicacion_cambia AFTER UPDATE ON ubicacion
  FOR EACH ROW WHEN (ROW({viejas}) IS DISTINCT FROM ROW({nuevas}))
  EXECUTE FUNCTION ubicacion_invalida_autorizacion();
"""


# El encargado confirma una fracción con su superficie: con otra, confirma de nuevo.
SUPERFICIE = """
CREATE FUNCTION superficie_invalida_fraccion() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  UPDATE ubicacion SET fraccion_confirmada = false, validado_por = NULL
    WHERE agencia_id = NEW.agencia_id AND revision_id = NEW.id AND fraccion_confirmada;
  RETURN NULL;
END
$$;
CREATE TRIGGER revision_cambia_superficie AFTER UPDATE OF ofrecida_m2 ON revision
  FOR EACH ROW WHEN (OLD.estado = 'borrador' AND OLD.ofrecida_m2 IS DISTINCT FROM NEW.ofrecida_m2)
  EXECUTE FUNCTION superficie_invalida_fraccion();
"""


def upgrade() -> None:
    op.execute(REGLA)
    op.execute(_cambia(AHORA))
    op.execute(SUPERFICIE)


def downgrade() -> None:
    op.execute("DROP TRIGGER revision_cambia_superficie ON revision")
    op.execute("DROP FUNCTION superficie_invalida_fraccion()")
    op.execute(_cambia(ANTES))
    op.execute("ALTER TABLE ubicacion DROP CONSTRAINT ubicacion_fraccion_con_responsable")
