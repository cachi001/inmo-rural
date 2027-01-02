"""Simulación de P12/P15/P20. Lee resultados, no modifica ramas ni tráfico."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, replace
from pathlib import Path

TRABAJOS = (
    "python", "web", "alertas", "secretos", "cambios",
    "plataforma (pruebas)", "plataforma (servicios)", "respaldos",
)


@dataclass(frozen=True)
class Control:
    sha: str
    resultado: str


@dataclass(frozen=True)
class Candidata:
    sha: str
    autor: str
    revisor: str
    aprobado: str
    pruebas: dict[str, Control]
    pendiente: tuple[str, ...] = ()


def impedimentos(c: Candidata) -> list[str]:
    errores = list(c.pendiente)
    if not re.fullmatch("[a-f0-9]{40}", c.sha):
        errores.append("Falta identificar el commit integrado")
    if not c.autor.strip() or not c.revisor.strip() or (
        c.autor.strip().casefold() == c.revisor.strip().casefold()
    ):
        errores.append("Sin revisión independiente")
    if not c.aprobado or c.aprobado != c.sha:
        errores.append("Sin aprobación de esta revisión")
    for trabajo in TRABAJOS:
        if c.pruebas.get(trabajo) != Control(c.sha, "success"):
            errores.append(trabajo)
    return errores


def decidir(*, activa: bool, compatible: bool, salud: bool, ingreso: bool,
            lectura: bool, impedimentos: list[str]) -> str:
    """Después de la migración, nunca servir con una versión incompatible."""
    if not (salud and ingreso and lectura) or impedimentos:
        if not compatible:
            return "mantener cerrado"
        return "volver a la anterior" if activa else "conservar la anterior"
    return "apta para decisión humana"


def ensayo() -> dict[str, int]:
    # Los aciertos fabricados se limitan a esta prueba del evaluador.
    sha, anterior = "a" * 40, "b" * 40
    buenos = {n: Control(sha, "success") for n in TRABAJOS}
    ok = Candidata(sha, "autor-ficticio", "revisor-ficticio", sha, buenos)
    assert not impedimentos(ok)
    rechazos = [
        replace(ok, sha=""), replace(ok, revisor=" AUTOR-FICTICIO "),
        replace(ok, revisor=""), replace(ok, aprobado=anterior),
        replace(ok, pendiente=("bajas sin conciliar",)),
    ]
    for nombre in TRABAJOS:
        rechazos.append(replace(ok, pruebas={k: v for k, v in buenos.items() if k != nombre}))
        for malo in (Control(anterior, "success"), Control(sha, "failure"),
                     Control(sha, "skipped"), Control(sha, "cancelled")):
            rechazos.append(replace(ok, pruebas={**buenos, nombre: malo}))
    assert all(impedimentos(c) for c in rechazos)
    casos = 0
    for activa in (False, True):
        for compatible in (False, True):
            for fallo in ("salud", "ingreso", "lectura", "revisión"):
                esperado = ("volver a la anterior" if activa else "conservar la anterior")
                if not compatible:
                    esperado = "mantener cerrado"
                assert decidir(activa=activa, compatible=compatible, salud=fallo != "salud",
                               ingreso=fallo != "ingreso", lectura=fallo != "lectura",
                               impedimentos=["sin validar"] if fallo == "revisión" else []) == esperado
                casos += 1
    return {"rechazos": len(rechazos), "control_positivo": 1, "decisiones_de_retorno": casos}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Se requieren las aserciones de Python")
    print(json.dumps(ensayo()))
    # Solo contar revisiones y controles remotos del mismo SHA, nunca una repetición local.
    registro = Path(__file__).with_name("corte.json")
    if not registro.is_file():
        print("P20 BLOQUEADA. Falta el registro de la versión.")
        raise SystemExit(2)
    else:
        corte = json.loads(registro.read_text(encoding="utf-8"))
        real = Candidata(corte["commit_integrado"], corte["autor"], corte["revisor"],
                         corte["aprobado"], {k: Control(**v) for k, v in corte["controles_remotos"].items()},
                         tuple(corte["pendientes"]))
        faltan = impedimentos(real)
        if faltan:
            print("P20 BLOQUEADA", " | ".join(faltan))
            raise SystemExit(2)
        print("Controles documentados. Requiere decisión humana.")
