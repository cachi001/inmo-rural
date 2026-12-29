# Tasks

## 0. Antes de programar

- [x] 0.1 Aprobación de la propuesta por `m7`; verificar que quede en `design.md`
- [x] 0.2 C-13 unida a `develop` y rama actualizada; verificar el número de la última migración y si cambió `catalogo_publico`. C-13 se unió en `c28f9c8`, sin cambios sobre lo que se había medido: la migración es la `0017`

## 1. Base

- [x] 1.1 Prueba de equivalencia entre la función anterior y la nueva con todos los filtros, ventanas, cursor, fechas iguales y permisos vigentes, vencidos, revocados, por empezar y faltantes; verificar que falle ante una diferencia puesta a propósito
- [x] 1.2 Migración con los dos índices y la función; verificar subida, bajada, dueño, permisos y que ningún rol gane lecturas
- [x] 1.3 Prueba de planes con una inmobiliaria grande y una chica; verificar que la primera página use el índice de la lista y la ventana, el espacial, también después de más de 5 llamadas en la misma conexión

## 2. API

- [x] 2.1 `sin_punto` opcional: la función da 0 sin ventana y la API la omite; verificar contra el contrato, con una cuenta de 0 con ventana y con el modelo anterior de la API
- [x] 2.2 Bajas en la lista y en la ventana: ocultar, proteger, retirar, vencer y revocar el permiso, y baja entre dos páginas; verificar con dos agencias
- [x] 2.3 101 ofertas, límites de 25 y 100, cursor ajeno y topes; verificar que queden todas las comprobaciones de páginas de C-17, que `sin_punto` falte sin ventana y que dé 51 en un pedido aparte con una ventana que cubra todo

## 3. Ensayo de carga

- [x] 3.1 Script con datos inventados, dos inmobiliarias y 20 usuarios contra la API; verificar que informe p50, p95, p99, filas, errores y 429 por inmobiliaria
- [x] 3.2 Medir antes y después, con las escrituras de publicar y ocultar; verificar p95 de hasta 800 ms en lecturas y 1,5 s en escrituras, y menos del 1 % de errores
- [x] 3.3 Dejar resultados, planes, versión y entorno en `knowledge-base/entrega/C-18b.md`, para completar la ficha D02

## 4. Verificación

- [x] 4.1 `infra/controles.sh` y `infra/pruebas/integral.sh`; verificar que terminen bien
- [x] 4.2 Recorrer lista, filtros, páginas y mapa en el navegador, y navegar dos veces seguidas; verificar que quede la última búsqueda
- [x] 4.3 Tiempo y consumo en `metricas.md` y en la entrega; verificar que cubran todas las fases
