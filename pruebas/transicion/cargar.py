"""Carga las once referencias de `inventario.csv` en la inmobiliaria de ensayo del Norte.

Solo para el entorno local, con los datos sintéticos ya cargados. Se puede repetir: agrega lo
que falte y no modifica lo existente. Ver `README.md`.
"""

import csv
import sys
from pathlib import Path

from sqlalchemy import text

from datos_sinteticos.cargar import _agregar
from datos_sinteticos.juego import identificador
from inmorural_comun.base import Grupo, crear_motor

MEDIDAS = {
    "campo": {"ofrecida_m2": "500000.0000"},
    "casa": {"cubierta_m2": "120.0000", "terreno_m2": "400.0000"},
}


def filas(dato: dict[str, str]) -> list[tuple[str, dict[str, object]]]:
    agencia, referencia = identificador("agencia", "norte"), dato["Referencia"]
    inmueble = identificador("transicion", "inmueble", referencia)
    oferta = identificador("transicion", "oferta", referencia)
    publicada = dato["Estado en el sistema"] == "publicada"
    return [
        (
            "inmueble",
            {
                "agencia_id": agencia,
                "id": inmueble,
                "tipo": dato["Tipo"],
                "codigo": referencia.upper(),
                "fuente": dato["Fuente"],
            },
        ),
        (
            "oferta",
            {
                "agencia_id": agencia,
                "id": oferta,
                "inmueble_id": inmueble,
                "referencia": referencia,
                "operacion": dato["Operación"],
                "visibilidad": dato["Estado en el sistema"],
                "disponibilidad": "disponible",
            },
        ),
        (
            "revision",
            {
                "agencia_id": agencia,
                "id": identificador("transicion", "revision", referencia),
                "oferta_id": oferta,
                "numero": 1,
                "estado": "aprobada" if publicada else "borrador",
                "autor_id": identificador("norte", "membresia", "encargado-norte"),
                "titulo": dato["Título"],
                "zona": "Pergamino, Buenos Aires",
                "precio_tipo": "informado",
                "importe": dato["Precio en USD"],
                "moneda": "USD",
                "base": "total",
                **MEDIDAS[dato["Tipo"]],
            },
        ),
    ]


def main() -> int:
    with Path(__file__).with_name("inventario.csv").open(encoding="utf-8-sig", newline="") as f:
        inventario = list(csv.DictReader(f, delimiter=";"))
    agencia = identificador("agencia", "norte")
    motor = crear_motor()
    try:
        grupo = Grupo(motor, conexiones=1, cola=0, solo_lectura=False)
        with grupo.transaccion(agencia=agencia) as conexion:
            if not conexion.scalar(text("SELECT 1 FROM agencia WHERE id = :a"), {"a": agencia}):
                print("Primero cargá los datos sintéticos. No se cargó nada.", file=sys.stderr)
                return 1
            creadas = 0
            for dato in inventario:
                creadas += sum(_agregar(conexion, tabla, fila) for tabla, fila in filas(dato))
            conexion.execute(
                text(
                    "UPDATE oferta o SET revision_publica_id = r.id FROM revision r"
                    " WHERE r.agencia_id = o.agencia_id AND r.oferta_id = o.id"
                    " AND r.estado = 'aprobada' AND o.revision_publica_id IS NULL"
                )
            )
    finally:
        motor.dispose()
    print(f"Inventario de ensayo listo: {len(inventario)} referencias, {creadas} filas nuevas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
