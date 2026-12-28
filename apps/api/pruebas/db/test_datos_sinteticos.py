import pytest
from sqlalchemy import text

from datos_sinteticos.cargar import BaseConOtrosDatos, cargar
from datos_sinteticos.juego import AGENCIAS, PERSONAS, identificador
from datos_sinteticos.vincular import VinculoRechazado, vincular
from ensayo import CrearBase, abrir, sembrar
from inmorural_api.db.grupos import Grupos
from inmorural_api.db.migrar import migrar
from inmorural_api.db.usuarios import API, MIGRACIONES
from inmorural_comun.base import crear_motor

pytestmark = pytest.mark.integracion


def test_carga_repetible_y_separada(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()
    esperadas = len(PERSONAS) + sum(len(a.filas) for a in AGENCIAS)
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        migrar(motor)
        assert cargar(motor) == esperadas
        assert cargar(motor) == 0
    grupos = Grupos.abrir(usuario=API, clave=claves[API], base=base)
    publicas = set()
    for agencia, vinculos in zip(AGENCIAS, (4, 2), strict=True):
        with grupos.lectura.transaccion(agencia=agencia.id) as conexion:
            assert conexion.scalar(text("SELECT count(*) FROM membresia")) == vinculos
            publicas.add(
                conexion.scalar(
                    text("SELECT revision_publica_id FROM oferta WHERE referencia = 'campo-1'")
                )
            )
    grupos.cerrar()
    assert len(publicas) == 2
    assert None not in publicas


def test_no_carga_sobre_otra_agencia(crear_base: CrearBase, claves: dict[str, str]) -> None:
    base = crear_base()
    administrador = crear_motor(usuario="inmorural", base=base)
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        migrar(motor)
        with administrador.begin() as conexion:
            sembrar(conexion)
        with pytest.raises(BaseConOtrosDatos):
            cargar(motor)
    with administrador.connect() as conexion:
        assert conexion.scalar(text("SELECT count(*) FROM agencia")) == 1
        assert conexion.scalar(text("SELECT count(*) FROM persona")) == 1
    administrador.dispose()


def test_vincula_un_usuario_de_clerk_con_una_persona_inventada(
    crear_base: CrearBase, claves: dict[str, str]
) -> None:
    base, emisor = crear_base(), "https://clerk.ensayo.invalid"
    buscar = text("SELECT persona_por_identidad(:emisor, 'user_abc123')")
    operador, responsable = (
        identificador("persona", clave) for clave in ("operador-norte", "responsable-sur")
    )
    with abrir(MIGRACIONES, claves[MIGRACIONES], base) as motor:
        migrar(motor)
        with pytest.raises(VinculoRechazado, match="cargá antes"):
            vincular(motor, emisor=emisor, usuario="user_abc123", persona="operador-norte")
        cargar(motor)
        grupos = Grupos.abrir(usuario=API, clave=claves[API], base=base)
        for persona, esperada in (("operador-norte", operador), ("responsable-sur", responsable)):
            vincular(motor, emisor=emisor, usuario="user_abc123", persona=persona)
            with grupos.lectura.transaccion() as conexion:
                assert conexion.scalar(buscar, {"emisor": emisor}) == esperada
        grupos.cerrar()
        with pytest.raises(VinculoRechazado, match="user_"):
            vincular(motor, emisor=emisor, usuario="ana@ejemplo.invalid", persona="operador-norte")
        assert cargar(motor) == 0
