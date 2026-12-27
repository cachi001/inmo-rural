# Tasks

Propuesta aprobada por Alberto (`m1`) el 2026-12-26, con las recomendaciones de las decisiones 4 y 6 de `design.md`.

## 1. Privacidad y registros

- [x] 1.1 Crear el módulo común con la lista cerrada y verificar con datos señuelo que descarta lo no previsto
- [x] 1.2 Pasar la API y el trabajador a structlog y verificar los campos obligatorios y que un error no muestra su texto
- [x] 1.3 Pasar el servidor web a pino con la misma lista y verificar los mismos casos
- [x] 1.4 Rechazar mensajes armados con variables y verificar que el control falla ante un ejemplo

## 2. Identificador y trazas

- [x] 2.1 Crear el identificador en NGINX y verificar que ignora el del visitante
- [x] 2.2 Usarlo en los errores de la API y la entrada, y verificar el formato del contrato
- [x] 2.3 Trazar pedidos y transacciones, y verificar que se distinguen la espera y la consulta, sin SQL
- [x] 2.4 Trazar los pedidos que recibe el servidor web y verificar que usan el mismo identificador

## 3. Recolección

- [x] 3.1 Agregar Collector, Jaeger y Loki en redes internas y verificar que no publican puertos ni llegan a la base
- [x] 3.2 Repetir el filtro en el Collector y verificarlo con un envío directo
- [x] 3.3 Verificar que un mismo identificador encuentra la traza y los registros
- [x] 3.4 Fijar 7 y 14 días, y verificarlos en la configuración activa
- [x] 3.5 Limitar la memoria y documentar el consumo medido

## 4. Fallas

- [x] 4.1 Verificar operación, arranque y apagado con el Collector caído
- [x] 4.2 Verificar que la cola respeta su máximo y que el envío se reanuda solo

## 5. Integración

- [ ] 5.1 Sumar señuelos, búsqueda y caída a la prueba integral, y verificar que corre en el equipo y en GitHub. Correcta en el equipo; falta GitHub
- [x] 5.2 Ampliar `infra/entregar.sh` y verificar la entrega y la vuelta atrás con telemetría
- [x] 5.3 Documentar en `infra/README.md` cómo registrar, buscar y agregar un dato permitido
- [x] 5.4 Completar el traspaso en `knowledge-base/entrega/C-03.md` y verificar cada enlace

## Workflow follow-up

- Unir C-01 y C-02, y traer `develop` a esta rama antes de abrir el pull request definitivo.
- C-05 guarda el identificador con cada trabajo para seguirlo en segundo plano.
- Archivar después de la fusión, con D02 validada y el consumo registrado.
