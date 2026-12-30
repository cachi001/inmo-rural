"""Turnos entre agencias en la cola: lo que una acumula no demora a otra (C-22c).

Agrega otra forma de `proximo_trabajo`, que recibe la última agencia atendida. La anterior queda:
durante una entrega conviven dos versiones del trabajador. No cambia tablas ni datos.
"""

from alembic import op

revision = "0023"
down_revision = "0022"
branch_labels = None
depends_on = None

# La vuelta sigue el orden de los identificadores y empieza de nuevo al llegar al final. Sin una
# última agencia, todas valen igual y empieza por la primera.
BUSQUEDA = """
CREATE FUNCTION proximo_trabajo(ultima uuid) RETURNS TABLE (agencia uuid, trabajo uuid)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
  SELECT a.id, t.id FROM public.agencia a
  CROSS JOIN LATERAL (
    SELECT t.id FROM public.trabajo t
    WHERE t.agencia_id = a.id AND t.estado IN ('pendiente', 'procesando')
      AND t.disponible_en <= statement_timestamp()
    ORDER BY t.disponible_en, t.id
    LIMIT 1
  ) t
  WHERE a.estado = 'activa'
  ORDER BY a.id <= ultima, a.id
  LIMIT 1
$$;
REVOKE ALL ON FUNCTION proximo_trabajo(uuid) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION proximo_trabajo(uuid) TO inmorural_trabajador;
ALTER FUNCTION proximo_trabajo(uuid) OWNER TO inmorural_funciones;
"""


def upgrade() -> None:
    op.execute(BUSQUEDA)


def downgrade() -> None:
    op.execute("SET ROLE inmorural_funciones")
    op.execute("DROP FUNCTION proximo_trabajo(uuid)")
    op.execute("RESET ROLE")
