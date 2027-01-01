"""La base migrada coincide con el modelo aprobado y hace cumplir sus reglas."""

import re
from pathlib import Path
from uuid import uuid4

import pytest
from sqlalchemy import Engine, text
from sqlalchemy.exc import IntegrityError

from ensayo import DosAgencias
from inmorural_api.db.grupos import Grupos

pytestmark = pytest.mark.integracion

MODELO = Path(__file__).parents[4] / "Definitiva/anexos/modelo.dbml"
TABLAS = (
    "agencia",
    "persona",
    "invitacion",
    "membresia",
    "inmueble",
    "oferta",
    "revision",
    "comando",
    "actividad",
    "trabajo",
    "solicitud_alta",
    "acceso_temporal",
    "reserva",
    "cierre",
    "importe_cierre",
    "ubicacion",
    "permiso_precision",
    "archivo",
    "foto_revision",
    "canal",
    "baja_canal",
)
TIPOS = {"timestamptz": "timestamp with time zone"}

Campos = set[tuple[str, str, str, bool]]
Claves = set[tuple[str, tuple[str, ...]]]
Relaciones = set[tuple[str, tuple[str, ...], str, tuple[str, ...]]]


def lista(texto: str) -> tuple[str, ...]:
    return tuple(parte.strip() for parte in texto.strip("() ").split(","))


def modelo() -> tuple[Campos, Claves, Relaciones, set[str]]:
    contenido = MODELO.read_text(encoding="utf-8")
    campos: Campos = set()
    claves: Claves = set()
    for tabla in TABLAS:
        bloque = re.search(rf"^Table {tabla} {{\n(.*?)^ ?}}", contenido, re.M | re.S)
        assert bloque, tabla
        cuerpo, _, indices = bloque[1].partition("  indexes {")
        for nombre, tipo, notas in re.findall(r"^  (\w+) (\S+) \[(.*)\]$", cuerpo, re.M):
            obligatorio = notas.startswith("not null")
            campos.add((tabla, nombre, TIPOS.get(tipo, tipo.strip('"')), obligatorio))
        for columnas in re.findall(r"^    (.+?) \[(?:pk|unique)\]", indices, re.M):
            claves.add((tabla, lista(columnas)))
    relaciones: Relaciones = {
        (origen, lista(desde), destino, lista(hacia))
        for origen, desde, destino, hacia in re.findall(
            r"^Ref: (\w+)\.(\([^)]*\)|\w+) > (\w+)\.(\([^)]*\)|\w+) "
            r"\[delete: restrict, update: restrict\]",
            contenido,
            re.M,
        )
        if origen in TABLAS
    }
    parciales = {
        tabla + re.sub(r"[\s()]", "", resto)
        for tabla, resto in re.findall(r"^// (\w+) UNIQUE (.*)$", contenido, re.M)
        if tabla in TABLAS
    }
    return campos, claves, relaciones, parciales


CAMPOS = text("""
SELECT c.relname, a.attname, format_type(a.atttypid, a.atttypmod), a.attnotnull
FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid
WHERE c.relname = ANY(:t) AND c.relkind = 'r' AND a.attnum > 0 AND NOT a.attisdropped
""")
CLAVES = text("""
SELECT c.relname, (SELECT array_agg(a.attname::text ORDER BY k.n)
  FROM unnest(o.conkey) WITH ORDINALITY k(num, n)
  JOIN pg_attribute a ON a.attrelid = o.conrelid AND a.attnum = k.num)
FROM pg_constraint o JOIN pg_class c ON c.oid = o.conrelid
WHERE c.relname = ANY(:t) AND o.contype IN ('p', 'u')
""")
RELACIONES = text("""
SELECT c.relname, (SELECT array_agg(a.attname::text ORDER BY k.n)
    FROM unnest(o.conkey) WITH ORDINALITY k(num, n)
    JOIN pg_attribute a ON a.attrelid = o.conrelid AND a.attnum = k.num),
  d.relname, (SELECT array_agg(a.attname::text ORDER BY k.n)
    FROM unnest(o.confkey) WITH ORDINALITY k(num, n)
    JOIN pg_attribute a ON a.attrelid = o.confrelid AND a.attnum = k.num)
FROM pg_constraint o JOIN pg_class c ON c.oid = o.conrelid JOIN pg_class d ON d.oid = o.confrelid
WHERE c.relname = ANY(:t) AND o.contype = 'f' AND o.confdeltype = 'r' AND o.confupdtype = 'r'
""")


def test_coincide_con_el_modelo(administrador: Engine) -> None:
    campos, claves, relaciones, parciales = modelo()
    # 0024 agrega el pedido de difusión y 0025 el nombre privado y la membresía de origen.
    assert (len(campos), len(relaciones), len(parciales)) == (241, 62, 7)
    assert {
        ("revision", "pedido_difusion_version", "bigint", False),
        ("revision", "pedido_difusion_en", "timestamp with time zone", False),
        ("archivo", "nombre_original", "text", False),
        ("archivo", "subido_por_id", "uuid", False),
    } <= campos
    autor = ("archivo", ("agencia_id", "subido_por_id"), "membresia", ("agencia_id", "id"))
    assert autor in relaciones
    t = {"t": list(TABLAS)}
    with administrador.connect() as conexion:
        assert {tuple(f) for f in conexion.execute(CAMPOS, t)} == campos
        assert {(f[0], tuple(f[1])) for f in conexion.execute(CLAVES, t)} == claves
        obtenidas = {
            (f[0], tuple(f[1]), f[2], tuple(f[3])) for f in conexion.execute(RELACIONES, t)
        }
        assert obtenidas == relaciones
        unicos = conexion.scalar(
            text(
                "SELECT count(*) FROM pg_index i JOIN pg_class c ON c.oid = i.indrelid"
                " WHERE c.relname = ANY(:t) AND i.indisunique AND i.indpred IS NOT NULL"
            ),
            t,
        )
        assert unicos == len(parciales)


OFERTA = (
    "INSERT INTO oferta (agencia_id, id, inmueble_id, referencia, operacion, visibilidad,"
    " disponibilidad) VALUES (:a, :id, :inmueble, :referencia, 'venta', 'borrador', 'disponible')"
)
REVISION = (
    "INSERT INTO revision (agencia_id, id, oferta_id, numero, estado, autor_id, precio_tipo)"
    " VALUES (:a, :id, :oferta, :numero, :estado, :autor, 'pendiente')"
)


@pytest.mark.parametrize(
    ("orden", "codigo", "regla"),
    [
        ("UPDATE revision SET estado = 'inventado'", "23514", "revision_estado_check"),
        ("UPDATE revision SET ofrecida_m2 = 0", "23514", "revision_ofrecida_m2_check"),
        ("UPDATE revision SET importe = -1", "23514", "revision_"),
        ("UPDATE revision SET precio_tipo = 'informado'", "23514", "revision_precio_completo"),
        ("UPDATE revision SET estado = 'reemplazada'", "23514", "revision_relevo_con_motivo"),
        (
            "UPDATE revision SET destacados = (SELECT jsonb_agg(n) FROM generate_series(1, 13) n)",
            "23514",
            "revision_hasta_doce_destacados",
        ),
        ("UPDATE oferta SET disponibilidad = 'alquilada'", "23514", "oferta_cierre"),
        ("UPDATE oferta SET referencia = 'Con Espacios'", "23514", "oferta_referencia_check"),
        ("UPDATE oferta SET version = 0", "23514", "oferta_version_check"),
        ("UPDATE inmueble SET numero_lote = '8'", "23514", "inmueble_conjunto_y_numero"),
        ("UPDATE inmueble SET tipo = 'galpon'", "23514", "inmueble_tipo_check"),
        ("UPDATE membresia SET perfil = 'dueño'", "23514", "membresia_perfil_check"),
        (
            "UPDATE comando SET estado = 'confirmado', operacion = 'E02_13'",
            "23514",
            "comando_confirmado_conciliable",
        ),
    ],
)
def test_rechaza_valores_invalidos(
    orden: str, codigo: str, regla: str, grupos: Grupos, agencias: DosAgencias
) -> None:
    with (
        pytest.raises(IntegrityError) as error,
        grupos.escritura.transaccion(agencia=agencias[0].id) as conexion,
    ):
        conexion.execute(text(orden))
    diagnostico = getattr(error.value.orig, "diag", None)
    assert getattr(error.value.orig, "sqlstate", None) == codigo
    assert str(getattr(diagnostico, "constraint_name", "")).startswith(regla)


def test_unicidad_comercial(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    otro = uuid4()
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        conexion.execute(
            text(
                "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
                " VALUES (:a, :id, 'casa', 'C-2', 'f')"
            ),
            {"a": a.id, "id": otro},
        )
    dos_abiertas = {"inmueble": a.inmueble, "referencia": "campo-2"}
    repetida = {"inmueble": otro, "referencia": "campo-1"}

    def crear(valores: dict[str, object]) -> None:
        with grupos.escritura.transaccion(agencia=a.id) as conexion:
            conexion.execute(text(OFERTA), {"a": a.id, "id": uuid4(), **valores})

    for valores in (dos_abiertas, repetida):
        with pytest.raises(IntegrityError):
            crear(valores)
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        conexion.execute(text("UPDATE oferta SET visibilidad = 'retirada'"))
    # La referencia sigue ocupada tras la baja, pero el inmueble admite otra oferta.
    with pytest.raises(IntegrityError):
        crear(repetida)
    crear(dos_abiertas)


def test_relevo_de_un_borrador(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    nueva = {
        "a": a.id,
        "id": uuid4(),
        "oferta": a.oferta,
        "numero": 2,
        "estado": "borrador",
        "autor": a.membresia,
    }
    with (
        pytest.raises(IntegrityError),
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        conexion.execute(text(REVISION), nueva)
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        conexion.execute(text("UPDATE revision SET estado = 'reemplazada', motivo = 'Error'"))
        conexion.execute(text(REVISION), nueva)
        abiertas = conexion.scalars(text("SELECT numero FROM revision WHERE estado = 'borrador'"))
        assert list(abiertas) == [2]


def test_la_revision_publica_es_de_la_misma_oferta(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    inmueble, oferta = uuid4(), uuid4()
    with grupos.escritura.transaccion(agencia=a.id) as conexion:
        conexion.execute(
            text(
                "INSERT INTO inmueble (agencia_id, id, tipo, codigo, fuente)"
                " VALUES (:a, :id, 'casa', 'C-2', 'f')"
            ),
            {"a": a.id, "id": inmueble},
        )
        conexion.execute(
            text(OFERTA), {"a": a.id, "id": oferta, "inmueble": inmueble, "referencia": "casa-1"}
        )
        señalar = text("UPDATE oferta SET revision_publica_id = :r WHERE id = :o")
        conexion.execute(señalar, {"r": a.revision, "o": a.oferta})
    with (
        pytest.raises(IntegrityError),
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        conexion.execute(señalar, {"r": a.revision, "o": oferta})


def test_una_clave_se_usa_una_sola_vez(grupos: Grupos, agencias: DosAgencias) -> None:
    a = agencias[0]
    with (
        pytest.raises(IntegrityError),
        grupos.escritura.transaccion(agencia=a.id) as conexion,
    ):
        conexion.execute(
            text(
                "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado)"
                " SELECT agencia_id, :id, persona_id, clave, operacion, firma, estado FROM comando"
            ),
            {"id": uuid4()},
        )
