"""Carteras grandes e inventadas, para medir el catálogo y comparar sus dos versiones."""

from sqlalchemy import Connection, Engine, text

from ensayo import Agencia, sembrar

# La mitad queda publicada. El resto del reparto sale de la semilla: siempre es el mismo.
_BASE = """
CREATE TEMP TABLE inventada ON COMMIT DROP AS
  SELECT n, md5(CAST(:a AS text) || n)::uuid AS id, 'i-' || n AS ref, n % 2 = 0 AS visible,
    random() AS q, random() AS p, random() AS x, random() AS y, random() AS dia
  FROM generate_series(1, :cuantas) n
"""
_FILAS = (
    "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
    " SELECT :a, id, CASE WHEN q < 0.6 THEN 'campo' WHEN q < 0.8 THEN 'lote' ELSE 'casa' END,"
    " ref, 'inventada' FROM inventada",
    # Varias comparten la fecha: el orden también depende del identificador.
    "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
    " disponibilidad, revision_publica_id, creado_en)"
    " SELECT :a, id, id, ref, CASE WHEN p < 0.8 THEN 'venta' ELSE 'alquiler' END,"
    " CASE WHEN visible THEN 'publicada' WHEN n % 4 = 1 THEN 'retirada' ELSE 'oculta' END,"
    " 'disponible', id, date_trunc('day', now()) - floor(dia * 300) * interval '1 day'"
    " FROM inventada",
    "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id, titulo, zona,"
    " descripcion, precio_tipo, importe, moneda, base, ofrecida_m2, terreno_m2, cubierta_m2,"
    " destacados, uso_actual, acceso, agua)"
    " SELECT :a, id, id, 1, 'aprobada', :autor, 'Propiedad inventada ' || n,"
    " (ARRAY['Pergamino', 'Tandil', 'Sierras de Córdoba', 'Azul', 'Olavarría', 'Junín',"
    " 'Balcarce', 'Rauch'])[1 + (n / 2) % 8], repeat('Texto inventado de la propiedad. ', 20),"
    " CASE WHEN p < 0.1 THEN 'consultar' ELSE 'informado' END,"
    " CASE WHEN p >= 0.1 THEN CASE WHEN n % 100 = 0 THEN 9999999999999999.99"
    " ELSE round((1000 + dia * 9000)::numeric, 2) END END,"
    " CASE WHEN p >= 0.1 THEN CASE WHEN p < 0.9 THEN 'USD' ELSE 'ARS' END END,"
    " CASE WHEN p >= 0.1 THEN CASE WHEN q < 0.6 THEN 'ha' ELSE 'total' END END,"
    # Algunas miden justo 50 ha, para el límite de «más de».
    " CASE WHEN n % 14 = 0 THEN 500000 ELSE round((q * 5000000 + 100)::numeric, 4) END,"
    " CASE WHEN q >= 0.6 THEN 450 END, CASE WHEN q >= 0.8 THEN 120 END,"
    " '[\"Uno\", \"Dos\"]', 'Agrícola', 'Camino rural', 'Molino' FROM inventada",
    "INSERT INTO ubicacion (agencia_id, id, revision_id, precision, punto_publico, entrada,"
    " entrada_confirmada_por, entrada_confirmada_en)"
    " SELECT :a, id, id, CASE WHEN p < 0.05 THEN 'exacta' ELSE 'zona' END,"
    " CASE WHEN p < 0.95 THEN ST_SetSRID(ST_MakePoint(-65 + x * 8, -39 + y * 8), 4326) END,"
    " ST_SetSRID(ST_MakePoint(-65 + x * 8, -39 + y * 8), 4326), :autor, now() FROM inventada",
    # De las exactas: una parte sin permiso y el resto vigente, vencido, por empezar o revocado.
    "INSERT INTO permiso_precision (agencia_id, revision_id, entrada, evidencia, responsable_id,"
    " desde, hasta, revocada_en, revocada_por, motivo_revocacion)"
    " SELECT :a, id, ST_SetSRID(ST_MakePoint(-65 + x * 8, -39 + y * 8), 4326), 'Inventado', :autor,"
    " now() + CASE WHEN caso = 2 THEN interval '1 day' ELSE interval '-9 days' END,"
    " now() + CASE WHEN caso = 1 THEN interval '-1 day' ELSE interval '30 days' END,"
    " CASE WHEN caso = 3 THEN now() END, CASE WHEN caso = 3 THEN CAST(:autor AS uuid) END,"
    " CASE WHEN caso = 3 THEN 'Inventado' END"
    " FROM (SELECT *, (n / 2) % 5 AS caso FROM inventada WHERE p < 0.05) e WHERE caso <> 4",
)


def cargar(conexion: Connection, cuantas: int) -> Agencia:
    """Una agencia nueva con `cuantas` propiedades, sin pasar por disparadores ni claves ajenas."""
    agencia = sembrar(conexion)
    valores = {"a": agencia.id, "autor": agencia.membresia}
    conexion.execute(text("SELECT setseed(0.5)"))
    conexion.execute(text(_BASE), {**valores, "cuantas": cuantas})
    conexion.execute(text("SET LOCAL session_replication_role = replica"))
    for orden in _FILAS:
        conexion.execute(text(orden), valores)
    conexion.execute(text("SET LOCAL session_replication_role = origin"))
    conexion.execute(text("DROP TABLE inventada"))
    return agencia


def analizar(administrador: Engine) -> None:
    """Las estadísticas que en producción mantiene la limpieza automática."""
    with administrador.execution_options(isolation_level="AUTOCOMMIT").connect() as conexion:
        conexion.execute(text("SET statement_timeout = 0"))
        conexion.execute(text("VACUUM ANALYZE"))


def slug_de(agencia: Agencia) -> str:
    return f"ensayo-{agencia.id.hex[:12]}"
