# Proposal

## Why

No está comprobado qué sigue andando cuando se cae una parte, ni cuánto se tarda en pasar a manual. Además, dos nombres de inmobiliaria inventados, pedidos desde un solo origen, pueden llenar el catálogo de todas (pendiente de C-18c). Cubre B55 (PR35) de la ficha C-22b.

## What Changes

- Ensayo en `pruebas/fallas/` que corta, de a una: el mapa, el ingreso, la API, la respuesta de una escritura y el recolector de telemetría. Con dos inmobiliarias y PostgreSQL real.
- Cronometraje desde cada corte hasta el aviso y hasta el paso a manual, contra los 30 minutos propuestos.
- Guía corta de qué hacer en cada corte. Los pasos de la planilla son los de la guía de C-24a.
- Comprobación de la respuesta preparada con los cupos agotados (viene de C-19b) y medición del cupo del catálogo general.
- Límite por origen en la entrada para los pedidos de catálogos, fichas y fotos públicas.
- Alerta nueva de pedidos rechazados por cupo. Los demás umbrales siguen provisorios hasta D08.

Fuera de alcance: decidir D08, ZEN (no está en el piloto), cambiar pantallas, elegir el canal real de avisos, recuperación integral (C-23) y carga (C-22c).

## Capabilities

### New Capabilities
- `fallas-parciales`: qué tiene que seguir funcionando ante cada corte, cómo se concilia un resultado incierto y cómo se pasa a manual.
- `limite-por-origen`: que un solo origen no llene la capacidad pública de todas las inmobiliarias.

### Modified Capabilities
- `alertas-operativas`: suma el aviso de rechazos por cupo.

## Impact

| Carpeta | Cambio |
|---|---|
| `pruebas/fallas/` (zona) | Ensayo, pruebas, guía y resultados |
| `infra/entrada/` (**fuera de zona**) | Límite por origen |
| `infra/alertas/` (**fuera de zona**) | Alerta, umbral, prueba y procedimiento |
| `infra/pruebas/` (**fuera de zona**) | La integral y el control de alertas cubren lo nuevo |

Sin migraciones, sin cambios de contrato, de API ni de web, y sin dependencias nuevas en la aplicación. El ensayo del mapa usa el Chrome ya instalado, solo para la prueba.
