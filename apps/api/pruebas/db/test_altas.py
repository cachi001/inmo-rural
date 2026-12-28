"""Solicitudes de alta, accesos temporales y lo que plataforma alcanza a ver (C-14)."""

from pathlib import Path
from uuid import UUID, uuid4

import pytest
from alembic import command
from sqlalchemy import Engine, text
from sqlalchemy.exc import DBAPIError, IntegrityError

import inmorural_api.db
from ensayo import Agencia, CrearBase, DosAgencias, abrir, sembrar
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.migrar import configuracion, migrar
from inmorural_api.db.usuarios import MIGRACIONES
from inmorural_comun.base import Grupo, crear_motor

pytestmark = pytest.mark.integracion

SIN_PERMISO = "42501"
Valores = dict[str, object]

PEDIR = text(
    "INSERT INTO solicitud_alta (id, nombre, slug, provincia_id, localidad_id, whatsapp, correo,"
    " encargado_nombre, encargado_correo) VALUES (:id, 'Campos del Valle', 'campos-del-valle',"
    " '14', '14119060000', '351 555 0110', 'consultas@example.com', 'Diego Sosa', :encargado)"
    " ON CONFLICT DO NOTHING"
)
EMITIR = text(
    "INSERT INTO acceso_temporal (persona_id, agencia_id, emitida_por, vence_en, huella)"
    " VALUES (:p, :a, :por, now() + CAST(:plazo AS interval), 'de-ensayo')"
)
ACCESOS = text("SELECT persona_id FROM acceso_temporal")


def codigo(error: DBAPIError) -> str | None:
    estado: str | None = getattr(error.orig, "sqlstate", None)
    return estado


def pedir(grupos: Grupos, encargado: str) -> tuple[UUID, int]:
    solicitud = uuid4()
    with grupos.escritura.transaccion() as conexion:
        filas = conexion.execute(PEDIR, {"id": solicitud, "encargado": encargado}).rowcount
    return solicitud, filas


def correo() -> str:
    return f"{uuid4().hex}@example.com"


def emitir(grupo: Grupo, agencia: Agencia, persona: UUID, plazo: str = "7 days") -> None:
    with grupo.transaccion(agencia=agencia.id, persona=agencia.persona) as conexion:
        conexion.execute(
            EMITIR, {"p": persona, "a": agencia.id, "por": agencia.persona, "plazo": plazo}
        )


# Solicitudes


def test_la_api_agrega_solicitudes_y_solo_plataforma_las_lee(grupos: Grupos) -> None:
    solicitud, filas = pedir(grupos, correo())
    assert filas == 1
    leer = text("SELECT estado, version FROM solicitud_alta WHERE id = :id")
    with grupos.plataforma.transaccion() as conexion:
        assert tuple(conexion.execute(leer, {"id": solicitud}).one()) == ("pendiente", 1)
    with pytest.raises(DBAPIError) as error, grupos.escritura.transaccion() as conexion:
        conexion.execute(leer, {"id": solicitud})
    assert codigo(error.value) == SIN_PERMISO


def test_un_correo_tiene_una_sola_pendiente(grupos: Grupos, agencias: DosAgencias) -> None:
    encargado = correo()
    solicitud, _ = pedir(grupos, encargado)
    assert pedir(grupos, encargado.upper())[1] == 0
    with grupos.plataforma.transaccion() as conexion:
        conexion.execute(
            text(
                "UPDATE solicitud_alta SET estado = 'rechazada', motivo = 'Sin datos',"
                " resuelta_en = now(), resuelta_por = :p WHERE id = :id"
            ),
            {"p": agencias[0].persona, "id": solicitud},
        )
    # Resuelta la anterior, puede volver a pedir.
    assert pedir(grupos, encargado)[1] == 1


def test_la_api_no_elige_el_estado(grupos: Grupos) -> None:
    with pytest.raises(DBAPIError) as error, grupos.escritura.transaccion() as conexion:
        conexion.execute(
            text("INSERT INTO solicitud_alta (id, estado) VALUES (:id, 'aprobada')"),
            {"id": uuid4()},
        )
    assert codigo(error.value) == SIN_PERMISO


@pytest.mark.parametrize(
    "cambio",
    [
        "estado = 'rechazada', resuelta_en = now(), resuelta_por = :p",
        "estado = 'aprobada', resuelta_en = now(), resuelta_por = :p, encargado_id = :p",
        "estado = 'aprobada', resuelta_en = now(), agencia_id = :a, encargado_id = :p",
        "motivo = 'Sin resolver'",
        "agencia_id = :a",
    ],
)
def test_una_resolucion_incompleta_se_rechaza(
    cambio: str, grupos: Grupos, agencias: DosAgencias
) -> None:
    solicitud, _ = pedir(grupos, correo())
    valores: Valores = {"id": solicitud, "p": agencias[0].persona, "a": agencias[0].id}
    with pytest.raises(IntegrityError) as error, grupos.plataforma.transaccion() as conexion:
        conexion.execute(
            text(f"UPDATE solicitud_alta SET {cambio} WHERE id = :id"),  # noqa: S608
            valores,
        )
    diagnostico = getattr(error.value.orig, "diag", None)
    assert getattr(diagnostico, "constraint_name", None) == "solicitud_alta_resolucion"


def test_se_aprueba_una_rechazada_y_conserva_el_motivo(
    grupos: Grupos, agencias: DosAgencias
) -> None:
    solicitud, _ = pedir(grupos, correo())
    a = agencias[0]
    valores: Valores = {"id": solicitud, "p": a.persona, "a": a.id}
    with grupos.plataforma.transaccion() as conexion:
        for cambio in (
            "estado = 'rechazada', motivo = 'Sin datos', resuelta_en = now(), resuelta_por = :p",
            "estado = 'aprobada', agencia_id = :a, encargado_id = :p, resuelta_en = now()",
        ):
            conexion.execute(
                text(f"UPDATE solicitud_alta SET {cambio} WHERE id = :id"),  # noqa: S608
                valores,
            )
        fila = conexion.execute(
            text("SELECT estado, motivo FROM solicitud_alta WHERE id = :id"), valores
        ).one()
    assert tuple(fila) == ("aprobada", "Sin datos")


# Accesos temporales


def test_cada_agencia_ve_solo_los_accesos_que_emitio(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    emitir(grupos.escritura, a, a.persona)
    emitir(grupos.escritura, b, b.persona)
    for propia in (a, b):
        with grupos.escritura.transaccion(agencia=propia.id) as conexion:
            assert list(conexion.scalars(ACCESOS)) == [propia.persona]
            cambio = text("UPDATE acceso_temporal SET vence_en = now() + interval '7 days'")
            assert conexion.execute(cambio).rowcount == 1
    with grupos.lectura.transaccion() as conexion:
        assert list(conexion.scalars(ACCESOS)) == []


def test_una_agencia_no_emite_para_quien_no_es_de_su_equipo(
    grupos: Grupos, agencias: DosAgencias
) -> None:
    a, b = agencias
    with pytest.raises(DBAPIError) as error:
        emitir(grupos.escritura, a, b.persona)
    assert codigo(error.value) == SIN_PERMISO


def test_no_se_emite_en_nombre_de_otra_agencia(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    valores: Valores = {"p": b.persona, "a": b.id, "por": a.persona, "plazo": "7 days"}
    for grupo in (grupos.escritura, grupos.plataforma):
        with pytest.raises(DBAPIError) as error, grupo.transaccion(agencia=a.id) as conexion:
            conexion.execute(EMITIR, valores)
        assert codigo(error.value) == SIN_PERMISO


def test_cada_persona_quita_solo_el_suyo_aunque_haya_vencido(
    grupos: Grupos, agencias: DosAgencias
) -> None:
    a, b = agencias
    emitir(grupos.escritura, a, a.persona)
    emitir(grupos.escritura, b, b.persona, "-1 second")
    quitar = text("DELETE FROM acceso_temporal")
    # El encargado lo ve, pero no puede darlo por cambiado.
    with grupos.escritura.transaccion(agencia=a.id, persona=b.persona) as conexion:
        assert conexion.execute(quitar).rowcount == 0
    with grupos.escritura.transaccion(persona=b.persona) as conexion:
        assert list(conexion.scalars(ACCESOS)) == [b.persona]
        # Vencida también: la API la quita cuando reconoce la que eligió al recuperarla.
        assert conexion.execute(quitar).rowcount == 1
    with grupos.escritura.transaccion(persona=a.persona) as conexion:
        assert conexion.execute(quitar).rowcount == 1
        assert list(conexion.scalars(ACCESOS)) == []


# Plataforma


def test_plataforma_lista_todas_con_su_contacto(grupos: Grupos, agencias: DosAgencias) -> None:
    listar = text("SELECT id, nombre, slug, whatsapp, correo, estado, motivo_estado FROM agencia")
    with grupos.plataforma.transaccion() as conexion:
        assert {a.id for a in agencias} <= set(conexion.scalars(listar))


def test_plataforma_cambia_solo_la_agencia_fijada(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    with grupos.plataforma.transaccion(agencia=a.id) as conexion:
        cambio = text("UPDATE agencia SET version = version + 1 WHERE id = ANY(:ids)")
        assert conexion.execute(cambio, {"ids": [a.id, b.id]}).rowcount == 1


def test_plataforma_ve_solo_sus_comandos(grupos: Grupos, agencias: DosAgencias) -> None:
    a, b = agencias
    comandos = text("SELECT id FROM comando")
    # `sembrar` dejó un comando de la persona de cada agencia.
    with grupos.plataforma.transaccion(agencia=a.id, persona=b.persona) as conexion:
        assert list(conexion.scalars(comandos)) == []
        propio = uuid4()
        conexion.execute(
            text(
                "INSERT INTO comando (agencia_id, id, persona_id, clave, operacion, firma, estado)"
                " VALUES (:a, :id, :p, :id, 'E01_03', 'firma', 'pendiente')"
            ),
            {"a": a.id, "id": propio, "p": b.persona},
        )
        conexion.execute(text("UPDATE comando SET estado = 'confirmado'"))
        assert list(conexion.scalars(comandos)) == [propio]
    with grupos.lectura.transaccion(agencia=a.id) as conexion:
        ajeno = text("SELECT estado FROM comando WHERE id = :id")
        assert conexion.scalar(ajeno, {"id": a.comando}) == "pendiente"


def test_sabe_si_hay_encargado_sin_ver_el_equipo(
    grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    with administrador.begin() as conexion:
        conexion.execute(
            text("UPDATE membresia SET estado = 'suspendida' WHERE agencia_id = :b"), {"b": b.id}
        )
    preguntar = text("SELECT tiene_encargado_activo(:a)")
    with grupos.plataforma.transaccion() as conexion:
        assert conexion.scalar(preguntar, {"a": a.id}) is True
        assert conexion.scalar(preguntar, {"a": b.id}) is False
        assert conexion.scalar(preguntar, {"a": uuid4()}) is False


def test_nombra_solo_a_quien_administra(
    grupos: Grupos, agencias: DosAgencias, administrador: Engine
) -> None:
    a, b = agencias
    with administrador.begin() as conexion:
        conexion.execute(text("INSERT INTO administrador VALUES (:p)"), {"p": a.persona})
    nombrar = text("SELECT nombre_de_administrador(:p)")
    with grupos.plataforma.transaccion() as conexion:
        assert conexion.scalar(nombrar, {"p": a.persona}) == "Persona"
        assert conexion.scalar(nombrar, {"p": b.persona}) is None


@pytest.mark.parametrize("funcion", ["tiene_encargado_activo", "nombre_de_administrador"])
def test_las_funciones_son_solo_de_plataforma(funcion: str, grupos: Grupos) -> None:
    with pytest.raises(DBAPIError) as error, grupos.lectura.transaccion() as conexion:
        conexion.execute(text(f"SELECT {funcion}(:id)"), {"id": uuid4()})
    assert codigo(error.value) == SIN_PERMISO


def test_el_encargado_guarda_los_datos_nuevos(grupos: Grupos, agencias: DosAgencias) -> None:
    with grupos.escritura.transaccion(agencia=agencias[0].id) as conexion:
        cambio = text(
            "UPDATE agencia SET provincia_id = '14', localidad_id = '14119060000',"
            " whatsapp = '351 555 0110', correo = 'a@example.com', matricula = 'MP 1',"
            " direccion = 'Calle 1'"
        )
        assert conexion.execute(cambio).rowcount == 1


# Migración sobre una base con datos


def test_reparte_el_contacto_y_se_puede_deshacer(
    crear_base: CrearBase, claves: dict[str, str], tmp_path: Path
) -> None:
    base = crear_base()
    propias = Path(inmorural_api.db.__file__).parent / "migraciones/versions"
    for archivo in propias.glob("v000[1-5]_*.py"):
        (tmp_path / archivo.name).write_bytes(archivo.read_bytes())
    anterior = configuracion()
    anterior.set_main_option("version_locations", str(tmp_path))
    administrador = crear_motor(usuario="inmorural", base=base)
    contactos = {
        "canal@ensayo.invalid": ("canal@ensayo.invalid", None),
        "+54 9 351 555-0110": (None, "+54 9 351 555-0110"),
        "Preguntar en la oficina": (None, None),
    }
    ver = text("SELECT correo, whatsapp FROM agencia WHERE contacto = :c")
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        assert migrar(motor, anterior) == "0005"
        with administrador.begin() as conexion:
            for contacto in contactos:
                conexion.execute(
                    text("UPDATE agencia SET contacto = :c WHERE id = :id"),
                    {"c": contacto, "id": sembrar(conexion).id},
                )
        assert migrar(motor) == "0007"
        with administrador.connect() as conexion:
            for contacto, esperado in contactos.items():
                assert tuple(conexion.execute(ver, {"c": contacto}).one()) == esperado
        config = configuracion()
        with motor.connect() as conexion:
            config.attributes["conexion"] = conexion
            command.downgrade(config, "0005")
        # Volver a subir comprueba que la bajada no dejó restos.
        assert migrar(motor) == "0007"
    with administrador.connect() as conexion:
        assert conexion.scalar(text("SELECT count(*) FROM oferta")) == len(contactos)
    administrador.dispose()
