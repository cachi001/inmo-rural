# Auditoría del piloto acelerado de Romero · antecedente R14

**Versión de referencia.** Los 12 hallazgos y las cifras de verificación de esta auditoría pertenecen a R14 antes de S1. Se conservan como antecedente. Para interpretar la nueva edición, consultar [cambios de S1](Cambios.md) y [decisiones pendientes](Supuestos.md).


[Inicio](LEEME.md) · [Calendario revisado](Plan.md) · [Hallazgos en CSV](trazabilidad/Hallazgos.csv) · [API](api/Contratos.md) · [Modelo](datos/Modelo.md)

**Conclusión.** La planificación económica cierra. La versión anterior dejaba riesgos de secuencia, contratos y medición que podían inducir a dar por completo un ensayo insuficiente. La nueva edición es una propuesta para revisión funcional. El piloto todavía requiere evidencia de ejecución, acuerdos y permiso D17.

## Qué se revisó y cómo

- Se contrastaron los diez archivos del paquete Piloto-Romero-R3, incluido el diagrama editable con su representación vectorial, y su referencia funcional Revision-R3. El foco es el recorrido de 14 sprints seleccionado. El calendario de 18 sprints se usó como comparador, sin revisarlo como nuevo plan de ejecución.
- El libro anterior se abrió y ensayó en memoria. Se verificaron los 32 registros de calendario y las 67 líneas de trabajo contra los datos de planificación. Para el plan seleccionado se comprobaron en PDF y Markdown los catorce importes y las secuencias. Se cruzaron dependencias, costo por perfil, 101 trabajos de R3, 11 decisiones, las 50 reglas, 44 historias, [15 criterios de alcance](Criterios.md) y 55 casos.
- Se contrastaron 80 operaciones con el perfil de ensayo, 28 tablas, 301 campos, 81 relaciones y 100 transiciones originales. Se verificó la sintaxis del DBML y de OpenAPI 3.1, se compilaron 84 esquemas y se validaron 354 ejemplos incluidos los de errores y 15 casos positivos y negativos del perfil. Estas cifras no corresponden a peticiones realizadas a un servidor.
- Las pruebas de la hoja utilizaron valores ficticios, en copias temporales. El archivo entregado comienza sin mediciones, evidencias ni aprobaciones. Ningún resultado de ejemplo representa tiempos de Romero.

## Resultados clasificados

Las prioridades son de esta auditoría. **Alta** significa que el punto puede distorsionar una decisión o dejar una función fuera del alcance sin un control claro. **Media** exige un ajuste de trazabilidad, condiciones de aceptación o previsión. Un límite entre R3 y R14 no es un defecto del producto desplegado.

| ID | Prioridad | Área | Estado documental |
| --- | --- | --- | --- |
| F01 | Alta | Secuencia | Corregida en la propuesta |
| F02 | Alta | Alcance | Delimitada, validar D05 y D10 |
| F03 | Alta | Contrato | Perfil corregido, falta AC1 |
| F04 | Alta | Pruebas | Matriz corregida |
| F05 | Alta | Presupuesto | Corregida y reproducida |
| F06 | Alta | Medición | Corregida y reproducida |
| F07 | Media | Decisión comercial | Control adicional verificado |
| F08 | Media | Datos y reglas | Trazabilidad corregida |
| F09 | Media | Modelo | Proyección verificada |
| F10 | Media | Calendario | Riesgo abierto |
| F11 | Media | Aceptación | Control corregido, firmas pendientes |
| F12 | Media | Comparación | Registro añadido, validar D10 |

### F01 · Secuencia

**Alta · Corregida en la propuesta**

La secuencia original es B56, B57, B59, B60b y B61. AC3 incluye el retorno manual. B56 ensaya el inventario pero B60b demuestra la guía con el operador. La regresión podía darse por terminada sin esta última evidencia.

**Tratamiento.** B56 → B60b → B57 → B59 → D17 → B61. B57 ahora requiere B60b. R13 mantiene 72 h de desarrollo, 25 de QA y 19 de producto.

**Fuente.** Calendarios.csv y PDF previo, R13. Trabajos.csv B56, B57, B59 y B60b. Pruebas.csv AC3.

### F02 · Alcance

**Alta · Delimitada, validar D05 y D10**

B37 combina revisión de destinatario y destinatario de prueba. B38 todavía menciona abrir WhatsApp aunque la prueba excluye envíos y contactos reales. El contrato amplio acepta pedido_id y destinatario. Esto permite interpretaciones distintas del ensayo.

**Tratamiento.** Propuesta conservadora para D05 y D10. Sólo copiar o cancelar sin destino. Rechazar claves de pedido, teléfono y acción whatsapp. AC2 cubre ambos sentidos. Si Romero necesita abrir un canal real, revisar alcance y contrato primero.

**Fuente.** Trabajos.csv B37, B38 y B61. R3 Preparar, Salida y Habilitacion.

### F03 · Contrato

**Alta · Perfil corregido, falta AC1**

Usar el OpenAPI completo como especificación del piloto incluiría 31 operaciones fuera del alcance. E07_04 también ofrecía MP4 y Edicion admitía el texto pegado. Es una incompatibilidad documental entre alcances, no evidencia de una API real expuesta.

**Tratamiento.** Separar el perfil con 49 operaciones y 84 esquemas. Excluir MP4, sugerencias, video, CRM, tablero e importación. AC1 debe acreditar que no existen vías alternativas.

**Fuente.** Pruebas.csv AC1 y R3 openapi.json, operaciones E02_07, E06, E07_06–08, E08 y E09.

### F04 · Pruebas

**Alta · Matriz corregida**

Las variantes del piloto describían el resultado pero no reemplazaban el vínculo de API. Al reutilizar el mapeo original, 11 casos remiten a funciones apagadas. Son PR03, PR05, PR07, PR10, PR11, PR24, PR30, PR32, PR35, PR38 y PR45.

**Tratamiento.** Reasignar las 13 variantes y las tres comprobaciones nuevas. PR32 prueba el adaptador en R06 y el recorrido con E02 en R08. PR39 llega a la descarga pública en R09. Conservar los 55 casos separados por cobertura.

**Fuente.** Pruebas.csv del piloto y Pruebas-de-integracion.csv de R3, columna API.

### F05 · Presupuesto

**Alta · Corregida y reproducida**

Al borrar la tarifa de desarrollo en una copia en memoria, H9 todavía mostraba USD 12.798,99. K9 advertía Revisar pero el total parcial se podía copiar como si fuera válido. El valor inicial de USD 46.608,99 sí es correcto.

**Tratamiento.** La nueva hoja bloquea los importes si falta una tarifa o no es válida. Control C10, Calendario y Trabajo devuelven Revisar hasta restaurar las entradas.

**Fuente.** Excel anterior, Tarifas C7 y Comparar H9, K9.

### F06 · Medición

**Alta · Corregida y reproducida**

Con doce pares de 100 y 60 s, cero y dos fallos y 3 y 8 min por método, las diferencias correctas son −60 min y +24 errores. Al sustituir I7:K7 por −1, −4 y −100, el libro informaba −163 min y +19 errores en lugar de rechazar entradas.

**Tratamiento.** En Casos una medición negativa o un recuento de errores fraccionario impide que el par sea válido. Un dato negativo en el registro de minutos o errores también exige revisión. No usar ceros para representar faltantes.

**Fuente.** Excel anterior, Medición I7:K7 y Comparar C24:C25.

### F07 · Decisión comercial

**Media · Control adicional verificado**

Una mejora del 40 % podía mostrar Alcanzada para tiempo aunque aumentaran los errores en 24 y el esfuerzo en 60 min. La etiqueta original se refería sólo al tiempo. Faltaba un control conjunto para evitar interpretarla como aceptación comercial.

**Tratamiento.** Separar tiempo de la revisión B64. Exigir doce pares, menor trabajo total, fallos no crecientes, evidencia y decisión humana. Un incidente crítico detiene el ensayo.

**Fuente.** Excel anterior, Comparar C23:C26 y B64.

### F08 · Datos y reglas

**Media · Trazabilidad corregida**

Retirar módulos completos por ausencia de horas propias dejaría sin especificar la conversión y el cálculo rural, el registro de actividad y el histórico de cierres. Las referencias de RN40 y RN42 eran únicamente a tareas posteriores al recorte.

**Tratamiento.** Conservar cálculo decimal en E02 y E04, historial en E05 y actividad interna junto al comando. RN40 queda vinculada a B31 y RN42 a B29, B30, B31 y B87. No habilitar panel ni CRM.

**Fuente.** R3 Reglas.csv RN30, RN32, RN40 y RN42. Backlog del piloto sin trabajos propios en E06 y E08.

### F09 · Modelo

**Media · Proyección verificada**

El diseño completo aún permite vincular una preparación con pedido, guardar texto de origen y reclamar trabajos ajenos al ensayo. Quitar sólo las tablas de CRM deja una relación de preparacion a pedido sin destino en un esquema mínimo.

**Tratamiento.** Proyectar 19 tablas, 197 campos y 54 relaciones, excluir la FK y ambos campos en la vista de diseño. Encolar sólo preparar_copia. No eliminar objetos existentes.

**Fuente.** R3 Diccionario.csv y Relaciones.csv. Preparación, revisión, trabajo y objetos.

### F10 · Calendario

**Media · Riesgo abierto**

B63 prevé diez días hábiles de observación y B64 debe usar su cierre. En dos semanas no hay margen asegurado para faltantes, feriados o una reunión posterior. El presupuesto no garantiza una fecha.

**Tratamiento.** B64 tiene 18 h ya incluidas, 8 de desarrollo, 4 de QA y 6 de producto. Confirmar capacidad posterior al último caso en D10. Si no cabe, mover el cierre y cotizar sólo el excedente.

**Fuente.** R14, B63 y B64. Hipótesis de diez días y doce pares.

### F11 · Aceptación

**Media · Control corregido, firmas pendientes**

El estado de una prueba no demostraba que su evidencia perteneciera a la versión aceptada. D06 y D12 limitadas al ensayo no habilitan contactos ni modelos RN31 y RN33. Las firmas no están documentadas todavía.

**Tratamiento.** Cruzar versión candidata, estado, responsable y evidencia en la hoja nueva. Conservar D17 como decisión humana sólo para esta muestra. Repetir las pruebas afectadas ante cualquier cambio.

**Fuente.** Decisiones D06, D12 y D17. Pruebas y hojas del libro original.

### F12 · Comparación

**Media · Registro añadido, validar D10**

La instrucción exige anotar repeticiones y exclusiones, pero una fila por caso no permite reconstruir todos los intentos cuando se reemplaza el resultado anterior. No había convención cerrada para la repetición.

**Tratamiento.** Agregar registro Intentos. Propuesta a validar en D10, cronometrar hasta la primera respuesta correcta incluyendo correcciones, conservar fallos, excluir pares incompletos y justificar reemplazos dentro del mismo tipo.

**Fuente.** Medición original, 12 filas, B63 y D10.


## Qué quedó comprobado

| Control | Resultado |
| --- | --- |
| Horas y costos iniciales | 1.514 h, USD 45.865 de equipo y USD 743,99 de infraestructura. El total de USD 46.608,99 es correcto. |
| Secuencia acelerada | Todas las dependencias B retenidas preceden a la tarea consumidora en el orden revisado. B60b antecede a B57. Sin cambios de sprint. |
| Carga | No se superan los topes de 80, 28 y 20 h por perfil. R05 consume las 80 h de desarrollo. R01 y R08 consumen las 20 h de producto. R13 usa 19 h de producto. No hay garantía de disponibilidad diaria. |
| Contrato | 49 operaciones con perfiles consistentes, 3 con RN08. No quedan endpoints de E06, E08 ni E09, ni opcionales de video. Ninguna prueba del ensayo apunta en su columna de API a una de las 31 excluidas. |
| Persistencia | 19 tablas, 197 campos y 54 claves foráneas de la proyección. Los destinos de las claves están presentes. Sin migraciones ni recetas para eliminar tablas. |
| Controles del libro | Tarifa vacía inhibe el total. Reducir QA a 20 h marca exceso. Una fila negativa exige corrección. Con 100 y 60 segundos, dos errores más por caso y mayor esfuerzo, la meta parcial no recomienda continuar. Un incidente detiene. Cambiar de candidata invalida evidencias de la versión anterior. |

## Límites y decisiones pendientes

Antes de ejecutar, Producto y Romero deben ratificar D04, D05, el alcance de D06, el protocolo D10 y RN08 en D12. Operaciones debe acordar D08 y documentar puntos y tiempos de recuperación. Los once acuerdos figuran pendientes en esta entrega. La ausencia de una evidencia no demuestra un fallo del producto. Impide darlo por aprobado. La política de pago, el seguimiento real, los portales, la conmutación productiva y la eficacia comercial de un envío real no fueron demostrados con esta revisión documental.
