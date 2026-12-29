"""El juego de datos. Todo es inventado: nombres, contactos, precios y medidas.
Las localidades existen; las personas, las agencias y las propiedades, no.

Los identificadores salen del nombre de cada fila, así son iguales en todos los equipos.
"""

from dataclasses import dataclass
from uuid import UUID, uuid5

ESPACIO = UUID("6f6b0f0e-52c6-4a53-9d3b-0c5a5e0c0b02")
EMISOR = "https://identidad.ensayo.invalid"

Fila = dict[str, object]


def identificador(*partes: str) -> UUID:
    return uuid5(ESPACIO, "/".join(partes))


@dataclass(frozen=True)
class Agencia:
    id: UUID
    filas: list[tuple[str, Fila]]


PERSONAS: list[Fila] = [
    {"id": identificador("persona", clave), "emisor": EMISOR, "sujeto": clave, "nombre": nombre}
    for clave, nombre in (
        ("encargado-norte", "Lucía Ferreyra"),
        ("vendedor-norte", "Martín Sosa"),
        ("colaborador-norte", "Carolina Ledesma"),
        ("encargado-sur", "Diego Peralta"),
        # Trabaja en las dos agencias, con un perfil distinto en cada una.
        ("persona-compartida", "Sofía Quiroga"),
    )
]

VINCULOS = {
    "norte": {
        "encargado-norte": "encargado",
        "vendedor-norte": "vendedor",
        "colaborador-norte": "colaborador",
        "persona-compartida": "vendedor",
    },
    "sur": {"encargado-sur": "encargado", "persona-compartida": "colaborador"},
}

# tipo, código, referencia, operación, visibilidad
INMUEBLES = {
    "norte": [
        ("campo", "N-001", "campo-1", "venta", "publicada"),
        ("casa", "N-002", "casa-1", "alquiler", "borrador"),
    ],
    # La misma referencia que en Norte, a propósito.
    "sur": [("campo", "S-001", "campo-1", "venta", "publicada")],
}

CONTENIDO: dict[str, Fila] = {
    "campo": {
        "titulo": "Campo agrícola de 50 hectáreas",
        "precio_tipo": "informado",
        "importe": "12500.00",
        "moneda": "USD",
        "base": "ha",
        "ofrecida_m2": "500000.0000",
    },
    "casa": {
        "titulo": "Casa de 3 dormitorios con patio",
        "precio_tipo": "consultar",
        "cubierta_m2": "120.0000",
        "terreno_m2": "400.0000",
    },
}


NOMBRES = {"norte": "Inmobiliaria Los Algarrobos", "sur": "Propiedades Sierra Chica"}


ZONAS = {
    ("norte", "campo-1"): "Pergamino, Buenos Aires",
    ("norte", "casa-1"): "Godoy Cruz, Mendoza",
    ("sur", "campo-1"): "Villa Mercedes, San Luis",
}


WHATSAPP = {"norte": "2477 555 0110", "sur": "2657 555 0187"}


def _agencia(clave: str) -> Agencia:
    agencia = identificador("agencia", clave)

    def propio(*partes: str) -> UUID:
        return identificador(clave, *partes)

    primera = next(iter(VINCULOS[clave]))
    filas: list[tuple[str, Fila]] = [
        (
            "agencia",
            {
                "id": agencia,
                "slug": f"ensayo-{clave}",
                "nombre": NOMBRES[clave],
                "contacto": f"canal-{clave}@ensayo.invalid",
                "correo": f"canal-{clave}@ensayo.invalid",
                "whatsapp": WHATSAPP[clave],
                "estado": "activa",
                "zona_horaria": "America/Argentina/Cordoba",
            },
        )
    ]
    filas += [
        (
            "membresia",
            {
                "agencia_id": agencia,
                "id": propio("membresia", persona),
                "persona_id": identificador("persona", persona),
                "perfil": perfil,
                "estado": "activa",
                "cambio_por": identificador("persona", primera),
            },
        )
        for persona, perfil in VINCULOS[clave].items()
    ]
    for tipo, codigo, referencia, operacion, visibilidad in INMUEBLES[clave]:
        inmueble, oferta = propio("inmueble", codigo), propio("oferta", referencia)
        filas += [
            (
                "inmueble",
                {
                    "agencia_id": agencia,
                    "id": inmueble,
                    "tipo": tipo,
                    "codigo": codigo,
                    "fuente": "Dato inventado",
                },
            ),
            (
                "oferta",
                {
                    "agencia_id": agencia,
                    "id": oferta,
                    "inmueble_id": inmueble,
                    "referencia": referencia,
                    "operacion": operacion,
                    "visibilidad": visibilidad,
                    "disponibilidad": "disponible",
                },
            ),
        ]
        # Lo publicado tiene una revisión aprobada y, aparte, un borrador en curso.
        estados = ["aprobada", "borrador"] if visibilidad == "publicada" else ["borrador"]
        filas += [
            (
                "revision",
                {
                    "agencia_id": agencia,
                    "id": propio("revision", referencia, str(numero)),
                    "oferta_id": oferta,
                    "numero": numero,
                    "estado": estado,
                    "autor_id": propio("membresia", primera),
                    **CONTENIDO[tipo],
                    "zona": ZONAS[clave, referencia],
                },
            )
            for numero, estado in enumerate(estados, start=1)
        ]
    return Agencia(agencia, filas)


AGENCIAS = [_agencia("norte"), _agencia("sur")]
