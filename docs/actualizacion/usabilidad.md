# Carga guiada y usabilidad

**Corte del 02/01/2027.** El estado «implementado» se refiere al código de la candidata en revisión. La auditoría de diciembre sirve para reproducir el punto de partida. Se mantienen los identificadores del plan para poder comparar los resultados con los ensayos UX-01 a UX-05.

Para explicar el alcance al equipo, usá el [índice de maquetas](https://cortezalberto.github.io/inmorural-maquetas/). En una prueba con participantes, reservá el recorrido de ejemplo para después de las tareas. Registrá el dispositivo y la versión ensayada. Las simulaciones y los recorridos asistidos se informan por separado.

## Cómo interpretar A04 y B04

En A04 una persona inició la primera tarea y el asistente continuó el recorrido. En B04 se automatizó la ejecución. En ambos casos se conservó la referencia, el precio y la selección de dos fotos. La versión mejorada identificó el archivo rechazado y verificó el guardado antes de pasar a Revisión. Los cambios posteriores añaden actualización de permisos, persistencia del nombre para quien subió la foto y mensajes de estado.

El acceso de un Samsung no aportó una sesión medida. Los recorridos simulados de Android e iPhone sirven para validar controles y tamaños. No permiten concluir que un usuario nuevo termine sin ayuda ni estimar su tiempo.

## Cómo organizar las dos rondas

1. Convocar seis personas nuevas para la referencia y otras seis para la candidata. Usar la misma consigna y datos ficticios comparables. Evitar anticipar la secuencia.
2. Pedir que creen una propiedad, la interrumpan y la retomen. Incluir una foto rechazada, elegir portada y tramitar la revisión.
3. Registrar por paso dispositivo, versión, tiempos, errores, ayudas, abandonos y estado recuperado. Probar teclado, lector y red intermitente. Identificar a los participantes con códigos.
4. Comparar las tareas equivalentes. Separar la espera por el encargado del tiempo activo y los fallos del producto de los de conectividad. Registrar lo no medido como pendiente.

[Registro vacío para las sesiones](registro-usabilidad.csv) · [Planilla de las 24 tareas](Seguimiento-T01-T24.csv) · [Guía para comprobar el resultado](carga.md)

## Estado del plan

| ID | Tarea | Estado | Comprobación o evidencia que falta |
| --- | --- | --- | --- |
| T01 | Medir la carga actual | Medición pendiente | A04 fue asistida. Faltan seis participantes nuevos para la línea de base. |
| T02 | Acordar la matriz de campos | Definido en la candidata | Identificar referencia, tipo y operación. Verificar los requisitos de loteo e importe. |
| T03 | Definir el alcance de cada permiso | Implementado en la candidata | Separar permiso de la imagen, autorización de difusión y confirmación de llegada. |
| T04 | Validar las pantallas | Revisado | Conservar las revisiones visuales aprobadas y validar su comprensión con usuarios nuevos. |
| T05 | Crear el borrador mínimo | Implementado | Crear y reabrir el alta mínima por referencia. |
| T06 | Preservar las unidades | Implementado | Cambiar unidades y comprobar que se conserva la medida. |
| T07 | Hacer recuperable el alta | Implementado | Reintentar un alta incierta sin duplicar la propiedad. |
| T08 | Separar las constancias | Implementado | Cargar dos fotos y comprobar que cada constancia corresponde a su archivo. |
| T09 | Completar los datos comerciales | Implementado | Distinguir requisitos de envío y detalles opcionales. |
| T10 | Proteger la navegación | Implementado | Salir con cambios pendientes y elegir la acción de guardado. |
| T11 | Recuperar la revisión correcta | Implementado | Contrastar la versión vigente y el orden local al tomar otro borrador. |
| T12 | Explicar la ubicación | Implementado | Comprobar zona, punto privado y llegada con autorización. |
| T13 | Restringir el listado | Implementado | Filtrar las imágenes de la oferta y recorrer la galería completa. |
| T14 | Mostrar progreso por archivo | Implementado | Distinguir recepción incierta, rechazo, procesamiento y permiso. |
| T15 | Elegir portada y orden | Implementado | Elegir portada, cambiar el orden, guardar y volver a entrar. |
| T16 | Integrar y probar la galería | Ensayo técnico | Se comprobaron recuperación y selección. Queda repetir con proveedor y teléfono reales. |
| T17 | Coordinar pedidos y permisos | Implementado | Solicitar permiso y verificar que una modificación invalide el permiso anterior cuando corresponda. |
| T18 | Corregir desde la revisión | Implementado | Volver al dato señalado y regresar a la revisión. |
| T19 | Diferenciar perfiles y estados | Implementado | Contrastar lo que ve y puede hacer cada perfil. |
| T20 | Verificar el ciclo de revisión | Ensayo técnico | Se probó el flujo hasta revisión y la decisión en entorno aislado. |
| T21 | Validar la versión candidata | Parcial | La galería permite una prueba orientativa. Faltan equipos físicos, lector real y recorrido completo con teclado y red intermitente. |
| T22 | Repetir con personas nuevas | Pendiente | Medir la versión mejorada con otras seis personas y contrastar con T01. |
| T23 | Corregir y repetir | Parcial | Se resolvieron fallos técnicos. Falta reensayo de hallazgos con participantes. |
| T24 | Autorizar o aplazar | Piloto aplazado | Faltan guardia, autorización de salida y reversión selectiva por agencia. |

[Volver al índice](../README.md)
