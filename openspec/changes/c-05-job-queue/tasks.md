# Tasks

Propuesta aprobada por Alberto (`m1`) el 2026-12-26. La tarea 2.1 espera al responsable técnico; las que dependen de ella lo indican.

## 1. Guardar tareas

- [x] 1.1 Crear la migración de `trabajo` y verificar que coincide con el modelo y que se actualiza y vuelve atrás
- [x] 1.2 Agregar su política por agencia y los permisos mínimos de la API y del trabajador, y verificarlos con dos agencias
- [x] 1.3 Crear `encolar` y verificar que se deshace con el cambio y que no duplica

## 2. Tomar y confirmar

- [ ] 2.1 Crear el usuario `coevo_funciones` y la función que busca en todas las agencias, y verificar que devuelve solo dos identificadores y que nadie más la usa · espera la decisión 2
- [x] 2.2 Tomar con número de intento y plazo, y verificar el doble reclamo con dos conexiones reales
- [x] 2.3 Confirmar junto al efecto, y verificar el intento vencido, con y sin reemplazo, y la agencia suspendida

## 3. Fallas

- [x] 3.1 Reintentar con espera y límite, y verificar el paso a `revision` por fallas, caídas y resultado incierto
- [x] 3.2 Registrar los errores sin su texto, y verificar con un dato señuelo, también cuando termina el proceso

## 4. Trabajador

- [ ] 4.1 Conectar la cola al ciclo del trabajador, y verificar que sin tipos registrados no toma tareas y que conserva su control de estado · espera 2.1
- [ ] 4.2 Verificar la detención con una tarea en curso y la base caída · espera 2.1

## 5. Integración

- [x] 5.1 Buscar por comando y verificar que aparecen el pedido y los intentos
- [ ] 5.2 Correr la numeración de las migraciones simuladas y sumar un corte del trabajador a la prueba integral · numeración lista; el corte espera 2.1
- [x] 5.3 Documentar en `infra/README.md` cómo agregar una tarea y qué hacer con una en `revision`
- [x] 5.4 Completar el traspaso en `knowledge-base/entrega/C-05.md` y verificar cada enlace

## Workflow follow-up

- Unir C-01, C-02 y C-03, y traer `develop` antes del pull request definitivo.
- Archivar después de la fusión, con D02 validada y el consumo registrado.
