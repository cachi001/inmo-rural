# P09 a P20 · Evidencias de ensayo y revisión

[Índice de UX-01](../UX-01.md) · [Fuentes de fotografía y mapas](fuentes.md) · [Cómo repetir los controles](repetir.md) · [Guía de operación](operacion.md)

**Corte del 2 de enero de 2027.** Los resultados describen laboratorios y revisiones de GitHub. La apertura del servicio sigue pendiente. Los entornos de prueba usaron datos ficticios.

## Orden de revisión

1. Revisar primero el contrato del [PR 70](https://github.com/cachi001/inmo-rural/pull/70) (`a50c6bd`). [Controles del contrato](https://github.com/cachi001/inmo-rural/actions/runs/53163923587).
2. Revisar la implementación del [PR 69](https://github.com/cachi001/inmo-rural/pull/69) (`4121e4c`). [Diferencia frente al contrato](https://github.com/cachi001/inmo-rural/compare/a50c6bdad57cef434dd385fdbb31c5b243b9e709...4121e4c1e92efaccc815347e7309e1be7e5fd580) · [Controles de la implementación](https://github.com/cachi001/inmo-rural/actions/runs/53164004155).
3. Tras un cambio en la base, comparar de nuevo el contenido y asociar la aprobación a la versión revisada. Comprobar las ocho tareas de integración del resultado. La aprobación humana y la identificación del entorno instalado son evidencias independientes.

## Verificaciones del panel

| Área | Qué debe poder comprobar el equipo |
|---|---|
| Fotos | Recuperación de la recepción y conservación de la selección al consultar más de una página de archivos. Ver [B04](../UX-05/README.md). |
| Revisión | La solicitud y el permiso pertenecen a la misma versión. Al cambiar la ficha se comprueban nuevamente. |
| Ubicación | Mostrar solo la información pública habilitada. Consultar el [resultado de la revisión](../../../openspec/changes/p09-p20-ensayos-locales/mockups/verify/README.md#ubicación-y-precio). |
| Precio | Mantener el importe unitario, omitir un total inferior a un centavo y explicar el motivo. Abrir la [maqueta de precio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/precio.html). |

## Tiempos y recuperación

En el laboratorio del 1 de enero el grupo de pruebas pasó de 24 min 50 s a 17 min 42 s y el de servicios de 12 min 15 s a 10 min 16 s. En el reensayo se completaron dos cargas. Estos tiempos corresponden al equipo de ensayo y no son una garantía de duración de GitHub Actions.

```mermaid
flowchart LR
  A["Origen con datos ficticios"] -->|pgBackRest y WAL| B["Garage separado con TLS"]
  A -->|rclone cifrado| B
  B --> C["Destino de restauración aislado"]
  C --> D{"¿Integridad y bajas conciliadas?"}
  D -->|Falta evidencia| E["Mantener cerrado y usar planilla"]
  D -->|Verificadas| F["Revisión por agencia y decisión humana"]
```

En el ensayo de recuperación el origen y el destino eran proyectos separados del mismo motor Docker. La conciliación de bajas posteriores se probó aparte con datos reconstruidos. Sigue pendiente el ejercicio independiente fuera del servidor y la aceptación de quienes operarían el servicio.

## Acceso y operación

- **P09 y P10.** Revisar la atribución de fotos y mapas y comparar la ubicación privada con la vista pública.
- **P11 a P15 y P17.** Identificar versión, dependencias y recuperación. La [matriz de alcance](AC1.csv) contiene 31 operaciones opcionales o postergadas y el [cuadro de accesos](Accesos.csv) recoge las respuestas esperadas. El control `db/test_ac1.py` se refiere a la [prueba propuesta en el PR 69](https://github.com/cachi001/inmo-rural/blob/4121e4c1e92efaccc815347e7309e1be7e5fd580/apps/api/pruebas/db/test_ac1.py).
- **P16 y P18.** Usar las [reglas de ensayo y las pautas de atención](operacion.md). Faltan el circuito real de avisos y las personas responsables.
- **P19 y P20.** Contrastar el [seguimiento de DOC-01](https://github.com/cachi001/inmo-rural/blob/58875d265dfb37ec1077db5d3a0e352faac14f0d/docs/actualizacion/Seguimiento-P01-P30.csv) con las decisiones del equipo. Mantener el piloto cerrado hasta completar la aceptación.
