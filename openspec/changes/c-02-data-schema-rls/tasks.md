# Tasks

Propuesta aprobada por Alberto (`m1`) el 2026-12-26. Las tareas 3.3 a 3.5 se aprobaron el 2026-12-27, con la búsqueda de una persona por su identidad.

## 1. Usuarios y claves

- [x] 1.1 Generar una clave por usuario en volúmenes separados y verificar que API y trabajador no contienen la del superusuario ni la de migraciones
- [x] 1.2 Crear el paso `usuarios` y verificar que funciona en una base nueva, en un volumen de C-01 y al repetirlo
- [x] 1.3 Pasar API y trabajador a su usuario limitado y verificar que arrancan, y que no pueden crear tablas ni cambiar permisos

## 2. Esquema

- [x] 2.1 Agregar Alembic con el paso `migraciones` y verificar que los servicios esperan su resultado y no arrancan si falla
- [x] 2.2 Crear la migración 001 con las nueve tablas y verificar el cotejo con `modelo.dbml`: 101 campos, 21 relaciones y cinco índices únicos parciales
- [x] 2.3 Verificar con pruebas las relaciones entre agencias, la unicidad comercial, los valores permitidos y el relevo de un borrador
- [x] 2.4 Verificar repetición, corte a la mitad y dos migraciones simultáneas, comparando recuentos

## 3. Aislamiento

- [x] 3.1 Activar y forzar la seguridad por fila en la misma migración, y verificar lectura sin filtro, escritura cruzada y ausencia de agencia
- [x] 3.2 Crear la transacción con agencia y persona en `packages/comun`, y verificar que una conexión reutilizada no conserva nada tras confirmar ni tras un error
- [x] 3.3 Crear las lecturas previas a elegir agencia y verificar vínculo revocado, agencia ya fijada y `slug` suspendido o inexistente
- [x] 3.4 Crear los permisos de plataforma y verificar el alta completa, el cambio de estado y el rechazo al leer la cartera
- [x] 3.5 Crear la política de `persona` y verificar qué ve cada agencia
- [x] 3.6 Dejar `actividad` solo para agregar y verificar que cambiar o borrar falla
- [x] 3.7 Agregar el control que recorre todas las tablas y verificar que falla ante una sin protección

## 4. Datos sintéticos

- [x] 4.1 Crear el juego de dos agencias y su carga, y verificar que repetirla no duplica y que se niega en una base con otra agencia
- [x] 4.2 Verificar que las imágenes de web, API y trabajador no contienen esos datos, y que las dos rutas de muestra dan 404 con y sin base
- [x] 4.3 Documentar la carga en `infra/README.md` y verificar los pasos tal como están escritos

## 5. Capacidad

- [x] 5.1 Separar los grupos de lectura y escritura con espera y cola limitadas, y verificar que agotar la lectura no frena una escritura
- [x] 5.2 Fijar el máximo por usuario y verificar que queda una conexión de administración con todos al máximo
- [x] 5.3 Medir la espera y el pico durante un cambio de versión, y documentar el presupuesto en `infra/README.md`

## 6. Integración

- [x] 6.1 Sumar migración, aislamiento y capacidad a la prueba integral, y verificar que corre en el equipo y en GitHub
- [x] 6.2 Ensayar la vuelta a la versión anterior con una migración posterior aplicada, y verificar una lectura, una escritura y los recuentos
- [x] 6.3 Verificar que una versión defectuosa no recibe tráfico y registrar la vuelta a la última sana
- [x] 6.4 Completar el traspaso en `knowledge-base/entrega/C-02.md` con evidencia, desvíos y pendientes, y verificar cada enlace

## Workflow follow-up

- Unir C-01 y traer `develop` a esta rama antes de abrir el pull request definitivo.
- Archivar después de la fusión, con D02 validada y el consumo registrado.
