# Tasks

## 1. Intentos y base

- [x] 1.1 Agregar la migración con `trabajo.tope` y los permisos de lectura, y verificar que sube y baja sobre una base con datos y que el trabajador no lee otras columnas
- [x] 1.2 Usar el tope de cada tarea y calcular la espera por los intentos que quedan, y verificar que las pruebas actuales de la cola siguen pasando
- [x] 1.3 Sumar `tope` a la comparación con el modelo aprobado y a la base de conocimiento, y verificar `test_modelo.py`

## 2. Recuperación

- [x] 2.1 Listar y reintentar tareas en `revision`, y verificar los casos de otra agencia, otro estado y dos reintentos a la vez
- [x] 2.2 Verificar que un intento trabado no confirma después de un reintento, y que la prueba falla si el contador vuelve a cero
- [x] 2.3 Listar fotos `fallido` y objetos huérfanos, y verificar que no cambia nada y que un almacén caído se informa
- [x] 2.4 Documentar el comando en `infra/README.md` y verificar que cada ejemplo corre como está escrito

## 3. Revalidación

- [x] 3.1 Comprobar el acceso al confirmar, en los modos `sombra` y `activa`, y verificar los casos de la especificación
- [x] 3.2 Verificar que una comprobación rota no frena tareas en sombra, y que la prueba falla sin el punto de guardado
- [x] 3.3 Rechazar un modo desconocido al arrancar y verificar que nombra la variable

## 4. Cortes y latido

- [x] 4.1 Probar cortes del trabajador antes y después de guardar la copia, y verificar una sola copia registrada
- [x] 4.2 Sumar a la integral un corte real del almacén, y verificar que la foto queda lista sola al volver
- [x] 4.3 Registrar el latido desde la cola y verificar que se corta con una tarea trabada

## 5. Medidas, después de unir el PR 44

- [x] 5.1 Escribir la especificación de la alerta y las medidas, y verificarla con `openspec validate --strict`
- [x] 5.2 Contar el latido y agregar `TrabajadorDetenido` con su procedimiento, y verificar el control `alertas`
- [x] 5.3 Sumar el latido y lo frenado en sombra al tablero de tareas, y verificar que toda métrica citada existe

## 6. Cierre

- [x] 6.1 Correr los controles, las pruebas con PostgreSQL real y los dos grupos de la integral, y anotar los resultados en `knowledge-base/entrega/C-20.md`

## Workflow follow-up

- Pull request contra `develop`, con autorización de `m6`.
- Avisar al equipo que la pantalla y la comparación de RN08 quedan afuera.
- Archivar después de la unión.
