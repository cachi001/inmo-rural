## 1. Ensayos y documentación verificables localmente

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

- [x] 1.1 P09. Inventariar recursos, permisos de ubicación y comportamiento de la lista.
- [x] 1.2 P13. Probar perfiles y pérdida de acceso. Distinguir sesión ficticia y proveedor real.
- [x] 1.3 P14. Contrastar AC1 y aislamiento por agencia con conexiones reutilizadas.
- [x] 1.4 P10. Verificar ciclo de la fotografía, fallos, revocación y acceso anterior.
- [x] 1.5 P11. Probar copias de base y archivos en recursos descartables separados.
- [x] 1.6 P12. Ensayar el retorno y detallar cómo proceder si no es compatible.
- [x] 1.7 P15. Probar rechazo de versión sin revisión y valorar controles del repositorio.
- [x] 1.8 P16. Ensayar fallas y registrar rutas para soporte.
- [x] 1.9 P17. Comprobar restauración y bloqueo por bajas no reconciliadas.
- [x] 1.10 P18. Probar reintentos y permisos de procesamiento y documentar riesgos residuales.
- [x] 1.11 P19. Actualizar guías y soporte, sin atribuir turnos ni aprobaciones.
- [x] 1.12 P20. Identificar la versión local y contrastar los ocho controles y cinco riesgos.
- [x] 1.13 P09. Revisar las [vistas de créditos](mockups/README.md) en ambos tamaños y aplicar la revisión 1 aprobada tras revisar las [capturas de propuesta](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/resumen.png) y comprobar el [resultado](mockups/verify/README.md).

## 1 bis. Reensayo técnico local

- [x] 1.14 Reproducir fallos del control de carga y verificar el código de salida, el conteo inicial y la repetición sin duplicados.
- [x] 1.15 Ejecutar el grupo de servicios, incluida la recuperación del almacén y de la telemetría. Probar la revalidación en el entorno ficticio.
- [x] 1.16 Ejecutar el grupo de pruebas, incluida la suite PostGIS completa, bajas y cambio reversible.
- [x] 1.16a Cotejar los cambios 0024 y 0025 del modelo con la base migrada y repetir la prueba completa.
- [x] 1.17 Verificar la limpieza e identificar el árbol ensayado, los límites y las condiciones de P20.

## 1 ter. Tiempo y continuidad en P12 y P20

- [x] 1.18 Reducir la duración de los dos grupos sin quitar casos ni ampliar los 20 minutos por grupo.
- [x] 1.19 Mantener la entrada equivalente, verificar las candidatas antes de usarlas y recuperar los destinos normales después del reemplazo.
- [x] 1.20 Medir la API y la portada en ambos sentidos. Comprobar rechazos, reversión, conservación de datos y limpieza en los dos ensayos completos.

[Tiempos medidos y límites del ensayo](../../../knowledge-base/entrega/P09-P20/README.md#tiempos-y-recuperación)

## 1 quater. Validación en GitHub

- [x] 1.21 Preparar en una rama independiente solo la candidata autorizada, cotejar los 579 archivos del ensayo y abrir el [PR 69 en borrador](https://github.com/cachi001/inmo-rural/pull/69) hacia develop.
- [x] 1.22 P20. Verificar los ocho controles de la revisión del PR y documentar resultados y límites, sin fusionar ni desplegar. [Acta de GitHub](https://github.com/cachi001/inmo-rural/actions/runs/53151269862) y [ejecución de referencia en develop](https://github.com/cachi001/inmo-rural/actions/runs/52867631636).

- [x] 1.23 Revisar el cambio del PR 69 contra develop, reproducir los fallos de recepción, paginación y relevo, corregirlos y repetir las pruebas locales. Commit [dd92653](https://github.com/cachi001/inmo-rural/commit/dd9265382982f168e6572baaa7808ce70c96bbb0).
- [x] 1.24 Cotejar el árbol probado con la candidata corregida y verificar los ocho trabajos de la [nueva ejecución](https://github.com/cachi001/inmo-rural/actions/runs/53154747858).

- [x] 1.25 Comprobar la primera corrección de [ubicación exacta y precio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/ubicacion-precio.html) en [móvil](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/ubicacion-precio-390.png) y [escritorio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/ubicacion-precio-1440.png). [Resultados de la comprobación](mockups/verify/README.md#ubicación-y-precio). Ver el aviso adicional de precio en 1.28.

- [x] 1.26 Verificar en PostGIS y en Chrome las correcciones de la selección de fotos, el pedido y el permiso de difusión en [1d266b7](https://github.com/cachi001/inmo-rural/commit/1d266b74c4001ed77a55bb57d38057e4d6610264). Los bloqueos y las revisiones publicadas se conservan.
- [x] 1.27 Verificar [los ocho trabajos de 81cfd11](https://github.com/cachi001/inmo-rural/actions/runs/53158515500) y el [alcance de la revisión técnica](../../../knowledge-base/entrega/P09-P20/README.md#verificaciones-del-panel).

- [x] 1.28 Comprobar la [revisión 2 del precio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/precio.html) en [móvil](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/precio-390.png) y [escritorio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/precio-1440.png). [Resultados de la comprobación](mockups/verify/README.md#aviso-de-precio). Con precio y superficie válidos no aparece un falso pendiente.
- [x] 1.29 Verificar [los ocho trabajos de 874686c](https://github.com/cachi001/inmo-rural/actions/runs/53160578973) y el [alcance de la revisión técnica](../../../knowledge-base/entrega/P09-P20/README.md#verificaciones-del-panel).

- [x] 1.30 Preparar el [PR 69](https://github.com/cachi001/inmo-rural/pull/69) para revisión formal de otro integrante sin cambiar la rama ni fusionar. [Guía de revisión](../../../knowledge-base/entrega/P09-P20/README.md#orden-de-revisión).

- [x] 1.31 Publicar por separado el contrato y el cliente generado en el [PR 70](https://github.com/cachi001/inmo-rural/pull/70), actualizar la rama del [PR 69](https://github.com/cachi001/inmo-rural/pull/69) sin cambiar su árbol y verificar los [103 archivos de implementación](https://github.com/cachi001/inmo-rural/compare/a50c6bdad57cef434dd385fdbb31c5b243b9e709...4121e4c1e92efaccc815347e7309e1be7e5fd580).
- [x] 1.32 Comprobar sin pasos omitidos los [ocho trabajos del contrato](https://github.com/cachi001/inmo-rural/actions/runs/53163923587) y [los ocho de la implementación](https://github.com/cachi001/inmo-rural/actions/runs/53164004155) sobre develop en 947162c. [Contrato e implementación](../../../knowledge-base/entrega/P09-P20/README.md#orden-de-revisión).

## 2. Decisiones externas

- [ ] 2.1 Acreditar recursos y proveedor, cuenta de ensayo, guardia, validaciones y réplica equivalente.
- [ ] 2.2 Confirmar evidencias del servidor y de la versión revisada antes de congelar P20.
- [ ] 2.3 Obtener revisión y aprobación formal de un integrante distinto del autor del PR 69 sobre el contenido que se vaya a integrar.
- [ ] 2.4 Obtener revisión independiente del [PR 70](https://github.com/cachi001/inmo-rural/pull/70), integrar primero el contrato en develop, actualizar el 69 y verificar la diferencia, los ocho controles y el dictamen humano de la versión resultante.

[Acta y diagrama de recuperación](../../../knowledge-base/entrega/P09-P20/README.md) · [Plan de producción de DOC-01](https://github.com/cachi001/inmo-rural/blob/58875d265dfb37ec1077db5d3a0e352faac14f0d/docs/actualizacion/Seguimiento-P01-P30.csv)

Los puntos marcados documentan ensayos locales o ejecuciones aisladas de GitHub. El [reensayo registrado](../../../knowledge-base/entrega/P09-P20/README.md#tiempos-y-recuperación) superó la segunda carga de datos. La validación en el servidor y el cierre de P20 siguen pendientes.
