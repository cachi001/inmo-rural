# Tasks

## 1. Base de datos

- [x] 1.1 Escribir la migración `0011` (`reserva`, `cierre`, `importe_cierre`, seguridad por fila, permisos) y ajustar las pruebas que fijan `0008`; verificar subida y bajada en `test_migraciones.py`
- [x] 1.2 Probar contra PostgreSQL con dos inmobiliarias la reserva activa única, el cierre único y que el historial de importes no se puede modificar

## 2. API de disponibilidad

- [x] 2.1 Implementar E05_02 y E05_03 en `apps/api/inmorural_api/disponibilidad/`; verificar permisos, estados, versión, repetición y conciliación
- [x] 2.2 Implementar E05_04, E05_05 y E05_01; verificar cada fila de la tabla de estados, tipo, fecha y ausencia de importes
- [x] 2.3 Implementar E05_06 y E05_07; verificar correcciones, 409, rechazo en alquiler y que el importe no sale en registros
- [x] 2.4 Implementar E05_08; verificar referencia usada, origen, precio pendiente y permisos no heredados
- [x] 2.5 Verificar que todas las respuestas cumplen el contrato y que `controles.sh python` y `secretos` pasan

## 3. Maqueta

- [x] 3.1 Crear en `mockups/` las pantallas de reservar, liberar, cerrar, importe y reofertar a 390×844 y 1440×900, y obtener la aprobación

## 4. Web

- [x] 4.1 Construir `apps/web/disponibilidad/` y sumar las acciones y el historial al detalle según perfil; verificar con pruebas de la web
- [x] 4.2 Dar a vendida y alquilada su propio color (hoy comparten el naranja de reservada) en `apps/web/cartera/` y sumarlo al sistema de diseño con su nueva revisión; verificar con prueba de la web
- [x] 4.3 Permitir enviar y aprobar una reservada desde la revisión; verificar con prueba de la web
- [x] 4.4 Comparar lo construido con la maqueta en ambos tamaños y revisar consola y red

## 5. Integración y entrega

- [ ] 5.0 Con la `0009` y la `0010` en `develop`, actualizar la rama, hacer que la `0011` siga a la `0010` y verificar una sola cadena con `test_migraciones.py`
- [x] 5.1 Correr `infra/pruebas/integral.sh` y `controles.sh web`
- [x] 5.2 Actualizar `CHANGES.md`, el traspaso y `metricas.md`

## 6. Correcciones de la revisión del PR 29

- [x] 6.1 Repetir E05_02, E05_03, E05_04 y E05_07 devuelve el mismo recurso aunque la versión haya avanzado; verificar con la base real
- [x] 6.2 Poner una fecha mínima al cierre en la API y en la web; verificar con pruebas
- [x] 6.3 Conservar la clave al cancelar tras un corte o si falla la sesión, y reabrir la ventana si Escape la cierra con un pedido en curso; verificar en un navegador
