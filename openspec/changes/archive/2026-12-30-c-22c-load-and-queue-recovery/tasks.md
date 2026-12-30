# Tasks

## 0. Antes de programar

- [x] 0.1 Aprobación de `m7`: turnos en la cola, repetir como conciliación y límites de D02; verificar que quede en `design.md`
- [x] 0.2 Rama al día con `develop` y número de migración libre, preguntando a quien lleve C-24a; verificar que no lo use otra rama

## 1. Turnos en la cola

- [x] 1.1 Pruebas de los turnos con dos y tres inmobiliarias, tareas que fallan, agotadas y una inmobiliaria suspendida; verificar que fallen con la función actual
- [x] 1.2 Migración con `proximo_trabajo(ultima)`; verificar subida, bajada, dueño, permisos y que ningún otro usuario la pueda llamar
- [x] 1.3 El trabajador recuerda la última atendida y no se detiene ante una tarea que encontró y no pudo tomar; verificar que pasen las pruebas de 1.1 y las de C-05, C-11a y C-20 sin cambiarlas
- [x] 1.4 Las dos versiones del trabajador a la vez; verificar un solo efecto por tarea
- [x] 1.5 Medir la búsqueda con 10.000 tareas listas; verificar que quede anotada y decidir si hace falta un índice
- [x] 1.6 Explicar los turnos en `infra/README.md`; verificar que coincida con el código

## 2. Respuesta perdida y revocación

- [x] 2.1 Intermediario que entrega el pedido y pierde o retiene la respuesta; verificar con el almacén real que el objeto quedó guardado y que el adaptador informó la falla después de sus tres intentos
- [x] 2.2 Respuesta perdida al guardar la copia y el original; verificar una sola copia registrada, el 503, la repetición con la misma clave y el huérfano
- [x] 2.3 Escritura de un intento vencido después de revocar; verificar que ninguna ruta la sirva y que figure entre los huérfanos

## 3. Ensayo de carga

- [x] 3.1 Límites aprobados en `infra/alertas/ficha-carga-D02.csv` y fecha en la fila D02 de `CHANGES.md`; verificar que canal, responsable, acta y proveedor sigan como pendientes
- [x] 3.2 Script con las cinco etapas y su informe; verificar que falle con un límite imposible y que muestre como pendiente el que falte
- [x] 3.3 Limpieza al terminar y al cortarlo; verificar que no queden base, objetos ni procesos
- [x] 3.4 Correrlo con el orden anterior y con el nuevo; verificar que el anterior no cumpla la espera de las fotos de B y que el nuevo cumpla todos los límites
- [x] 3.5 Resultados, versión y entorno en la ficha D02 y en `knowledge-base/entrega/C-22c.md`; verificar que cada medida tenga su valor o figure como pendiente

## 4. Verificación

- [x] 4.1 `infra/controles.sh` (python y secretos) y los dos grupos de `infra/pruebas/integral.sh`; verificar que terminen bien. Alertas queda para la integración: no se tocó
- [x] 4.2 Tiempo y consumo en `metricas.md` y en la entrega; verificar que cubran todas las fases

## 5. Después de la revisión

- [x] 5.1 El ensayo falla si una etapa no ocurre; verificar con pruebas y corriéndolo
- [x] 5.2 Aviso `TareaDemorada`; verificar con PostgreSQL real y con el control de alertas
