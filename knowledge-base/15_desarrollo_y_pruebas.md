# Desarrollo y pruebas

## Resultados que siguen vigentes para cada rama

La ejecución del contrato completó 1.618 pruebas y la de la aplicación 1.731. Cada una pasó ocho controles. Ambos resultados dependen del commit y de la base. La integración del contrato exige actualizar la candidata y repetir los controles. Mantener separadas la evidencia de CI, la usabilidad en personas y la operación en servidor.

La versión de catálogo 5468e25 superó los ocho controles en 11 min 17 s. Verificar los filtros, el regreso al mapa, la pantalla sin fotos, la consulta con teclado y el retorno del visor 3D con la versión que se decida integrar. Los resultados corresponden a ejecuciones existentes. Si cambia el código, se debe volver a probar.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

## Convenciones

Las reglas de trabajo vigentes se consultan en [AGENTS.md](../AGENTS.md) y [CHANGES.md](../CHANGES.md). Las recomendaciones de esta guía se contrastan con esos documentos.

- Monorepo: `apps/web`, `apps/api`, `apps/worker`, `packages/`, `infra/`.
- Backend: un módulo por épica (E01–E07, E09, ET), sin microservicios.
- Contrato primero: el cliente web se genera desde `openapi.json`.
- Dependencias con archivo de bloqueo; Ruff y control de tipos en la integración.
- Una rama por cambio, revisión antes de unir y nada directo a `main`.
- Cambios de esquema solo con migraciones de Alembic.
- Nombres de dominio en español, iguales a los del modelo de datos.
- Ningún secreto ni dato real en el repositorio.

## Estrategia de pruebas

Criterios, 43 casos y control de candidata: [10 Pruebas](../Definitiva/10-Pruebas-y-control.md).

| Nivel | Qué cubre | Herramienta propuesta |
|---|---|---|
| Unidad | Reglas, precios, medidas y RN08 (18 casos) | pytest |
| Integración | API contra un PostGIS real, seguridad por fila e idempotencia | pytest |
| Contrato | OpenAPI y [208 casos](../Definitiva/anexos/casos-contrato.json) | [pytest](../apps/api/pruebas/test_contrato.py) |
| Extremo a extremo | Recorrido mínimo en teléfono | Playwright |
| Recuperación y carga | B54, B93, B94 | [Recuperación](../infra/recuperacion/README.md) y [pruebas de carga](../docs/manual/07-plan-de-pruebas.md) |

### Siempre se prueba con dos agencias
Misma referencia en A y B; revocar en A no afecta a B.

### Antes de abrir el piloto
La versión candidata se comprueba sobre los riesgos que causan daño: separación entre inmobiliarias, datos privados, bajas, reservas y precios ([casos y pruebas](../apps/api/pruebas/casos_de_aceptacion.md)). El resto de los 43 casos queda listado allí y no la condiciona (`m1`, 2026-12-30).

## Fallas de la aplicación anterior que no se deben repetir

Repositorio privado `coevoagency-dotcom/coevo-inmobiliarias`, auditado en el commit `21a9866`: TypeScript, Next.js, Supabase y MapLibre. No está publicada.

**Decidido (M5):** se construye de nuevo. Se aprovechan las pantallas y los casos de la auditoría, no el código.

| Hallazgo | Falla | Prueba que la cubre en el diseño nuevo |
|---|---|---|
| H01 | Un cierre quedó multiplicado por cien | RN27, B03 |
| H02 | Precio por hectárea comparado como total | B05, PR11 |
| H05, H06 | Se ofrecía una ficha oculta o cerrada | RN16, B06, B07 |
| H25 | Preparar un video movía el punto publicado | Video fuera del piloto |
| H29, H32 | Rutas y catálogo de muestra en producción | B02 |
| H30 | Ocultar no retiraba las fotos | RN14, B27 |

El informe completo (48 hallazgos) está en [planillas y auditoría](../Definitiva/anexos/planillas-y-auditoria.zip).
