# Ensayo de operación y vuelta a la planilla (C-24b, AC3)

> **Revisión del 02/01/2027.** Las pruebas asistidas y automatizadas de carga no sustituyen la comparación de dos procesos con participantes. Consultá [P22 a P26](../../docs/actualizacion/produccion.md) antes de registrar la transición.

Lo hace una persona siguiendo la [guía](../../docs/operacion/canales.md). Si puede, alguien que no la haya escrito. Todo es inventado.

| Archivo | Para qué |
|---|---|
| [inventario.csv](inventario.csv) | Las once referencias. Diez se ofrecen y `ac3-11` no, porque tiene una duda |
| [cargar.py](cargar.py) | Carga ese inventario en el entorno local |
| [acta.md](acta.md) | Donde se anota cada paso |

Hacen falta las claves de Clerk de desarrollo ([cómo cargarlas](../../infra/README.md)) y un usuario vinculado como `encargado-norte`; para probar al suplente, otro como `vendedor-norte`. Antes, copiá `acta.md` y las dos planillas de `docs/operacion/` fuera del repositorio: ahí se trabaja, y al terminar se trae el acta completa.

## Preparar

Desde la raíz, en PowerShell:

```powershell
docker compose -f infra/compose.yml up --build --wait
```

```powershell
docker compose -f infra/compose.yml run --rm --build datos
```

```powershell
docker compose -f infra/compose.yml run --rm -v "${PWD}/pruebas/transicion:/transicion:ro" datos python /transicion/cargar.py
```

1. Entrá a <https://inmorural.localhost:8443> y cargá en «Canales» dos canales: «Portal de ensayo» y «Redes de ensayo», con titular `Lucía Ferreyra`, suplente `Martín Sosa` y 24 horas.
2. **Conciliá:** compará en «Propiedades» las once referencias con `inventario.csv` (estado y precio). Anotá cada diferencia. `ac3-11` no se ofrece.

Los dos canales son simulados: en el acta, «puesto» o «bajado» dice si el aviso está.

## Ensayar

Anotá en el acta la hora de inicio y de fin de cada paso.

| Paso | Qué hacer |
|---|---|
| 1. Alta | Anunciá `ac3-01` a `ac3-10` en los dos canales y anotalos en la planilla de control |
| 2. Cambio | Cambiá el precio de `ac3-06` en el sistema y corregí sus dos avisos |
| 3. Baja | Reservá `ac3-01` y bajá sus avisos. En «Redes» simulá que no podés comprobarlo: esa baja queda pendiente |
| 4. Cae el sistema | `docker compose -f infra/compose.yml stop api web`. Seguí la guía |
| 5. Sin sistema | Anotá en el registro manual: reserva de `ac3-02`, venta de `ac3-03`, el dueño pide ocultar `ac3-04` y retirar `ac3-05`, y precio nuevo de `ac3-07`. Bajá los avisos, menos el de «Redes» de `ac3-05` |
| 6. Vuelta | `docker compose -f infra/compose.yml start api web`. Seguí la guía: primero las bajas |
| 7. Comparar | Planilla contra sistema, las once. Mirá que el catálogo no muestre nada dado de baja |

Tienen que quedar pendientes solo dos bajas: la de `ac3-01` y la de `ac3-05`, las dos en «Redes».

## Al terminar

Traé el acta a esta carpeta, sin datos personales reales, y corregí en la guía o las planillas lo que no se haya entendido.

La parte que depende del sistema la repite en cada cambio `apps/api/pruebas/db/test_transicion.py`.
