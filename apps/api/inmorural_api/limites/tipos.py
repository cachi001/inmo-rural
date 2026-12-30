"""Los tipos de pedido y su lugar. Es el único sitio donde se definen estos números.

Son por réplica y provisorios hasta medir en el servidor definitivo. Ninguna inmobiliaria ocupa
más de la mitad de un tipo, y ninguna persona más de la mitad de lo que le toca a una inmobiliaria.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Tipo:
    nombre: str
    en_curso: int
    en_espera: int
    # Segundos que un pedido espera su turno.
    plazo: float = 2.0

    @property
    def en_curso_por_agencia(self) -> int:
        # Con un solo lugar no hay mitad: ahí la garantía es alternar los turnos.
        return max(1, self.en_curso // 2)

    @property
    def por_agencia(self) -> int:
        return self.en_curso_por_agencia + self.en_espera // 2

    @property
    def por_persona(self) -> int:
        return (self.por_agencia + 1) // 2


CATALOGO = Tipo("catalogo", en_curso=2, en_espera=40)
# Por inmobiliaria esperan 30: una galería entera (RN14). Casi todo es leer del almacén.
FOTOS = Tipo("fotos", en_curso=4, en_espera=60, plazo=5.0)
# Una persona puede abrir una galería en el panel, así que le tocan más de 30.
LECTURAS = Tipo("lecturas", en_curso=4, en_espera=120, plazo=5.0)
GUARDADOS = Tipo("guardados", en_curso=2, en_espera=20)
BAJAS = Tipo("bajas", en_curso=1, en_espera=20)
# Se cuenta antes de recibir el archivo: acota también la memoria. Nadie espera.
CARGAS = Tipo("cargas", en_curso=10, en_espera=0)
# Decodificar una foto grande ocupa cientos de MB: de a una. Entran todas las cargas en curso.
ANALISIS = Tipo("analisis", en_curso=1, en_espera=10, plazo=10.0)
# Altas y contraseñas esperan a Clerk y van de a una. Aparte: no frenan los guardados.
CUENTAS = Tipo("cuentas", en_curso=1, en_espera=6, plazo=15.0)
PLATAFORMA = Tipo("plataforma", en_curso=1, en_espera=20)

TIPOS = (CATALOGO, FOTOS, LECTURAS, GUARDADOS, BAJAS, CARGAS, ANALISIS, CUENTAS, PLATAFORMA)

# Las bajas sacan algo de lo publicado o lo reservan. Ocultar, proteger, mostrar y retirar
# son una sola operación (E02_13), igual que autorizar y revocar una foto (E07_05): la acción viene
# en el cuerpo.
DE_CADA_OPERACION = {
    "E04_01": CATALOGO,
    "E04_02": CATALOGO,
    "E04_03": FOTOS,
    "E04_07": CATALOGO,
    "E04_08": CATALOGO,
    "E02_13": BAJAS,
    "E05_02": BAJAS,
    "E05_04": BAJAS,
    "E07_05": BAJAS,
    "E09_05": BAJAS,
    "E07_01": CARGAS,
    **dict.fromkeys(("E01_02", "E01_16", "E01_18", "E01_19", "E01_20", "E01_21"), CUENTAS),
    **dict.fromkeys(("E01_03", "E01_15", "E01_17"), PLATAFORMA),
}
SIN_SESION = frozenset({"E01_14", "E04_01", "E04_02", "E04_03", "E04_07", "E04_08"})


def tipo_de(operacion: str | None, metodo: str) -> Tipo:
    """El de la operación. Una nueva cae en lecturas o guardados sin tener que declararla."""
    if operacion in DE_CADA_OPERACION:
        return DE_CADA_OPERACION[operacion]
    return LECTURAS if metodo in ("GET", "HEAD") else GUARDADOS
