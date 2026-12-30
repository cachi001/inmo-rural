# Tasks

## 0. Antes de programar

- [x] 0.1 Aprobación de la propuesta por `m3`; verificar que quede en `design.md`
- [x] 0.2 Prueba que reproduce el problema en la API real: con A saturada en fotos y lecturas, una baja de A falla o supera 1,5 s; verificar que falle con el código actual
- [x] 0.3 Medir el punto de partida con `ensayo_de_carga.py`, con y sin `--juntos`; verificar que queden p95 y 429 por inmobiliaria

## 1. Turnos

- [x] 1.1 Turnos en `limites/`: en curso, en espera, por inmobiliaria, por persona y plazo; verificar con pruebas rápidas el tope, el turno alternado y que todo quede en cero tras un error, una cancelación o un plazo vencido
- [x] 1.2 Tabla única de tipos y números; verificar que las conexiones sumen 11 y que ninguna inmobiliaria pase de la mitad
- [x] 1.3 Uso desde las rutas, con el turno devuelto antes de enviar la respuesta; verificar con un cliente que lee lento

## 2. Conexiones y rutas

- [x] 2.1 Grupos nuevos para bajas y fotos, y reparto de conexiones; verificar `test_capacidad.py` y el margen para administrar
- [x] 2.2 `exigir` y la búsqueda de la persona usan las conexiones de su tipo; verificar que las pruebas de permisos no cambien
- [x] 2.3 Tipo declarado en todas las rutas que usan la base; verificar con una prueba que recorra las rutas registradas
- [x] 2.4 Carga de fotos con máximo antes de recibir el archivo y análisis sin hilo en espera; verificar 413, 415 y 503 como hoy

## 3. Garantías con dos inmobiliarias

- [x] 3.1 PR43: con A agotada en cada tipo y en todos a la vez, B consulta, guarda y carga, y A retira y reserva en hasta 1,5 s; verificar que pase la prueba de 0.2
- [x] 3.2 Persona de B sobre A, bajas acumuladas de A y galería de 30 fotos; verificar los escenarios de la especificación
- [x] 3.3 429 con `Retry-After` y sin efecto, reintento con la misma clave una sola vez, y 503 con la base caída

## 4. Entrada y medición

- [x] 4.1 Límite por origen en NGINX; verificar en la integral que el exceso dé el 429 del contrato y que una galería pase
- [x] 4.2 Contador de rechazos por tipo; verificar que llegue al tablero de métricas sin inmobiliaria, persona ni dirección
- [x] 4.3 Repetir el ensayo de carga, 60 segundos y 15 con `--juntos`; verificar p95 de hasta 800 ms en lecturas y 1,5 s en escrituras, y menos del 1 % de errores

## 5. Cierre

- [x] 5.1 Presupuesto y tipos en `infra/README.md`; verificar que coincidan con el código
- [x] 5.2 `infra/controles.sh` y `infra/pruebas/integral.sh`; verificar que terminen bien
- [x] 5.3 Traspaso `knowledge-base/entrega/C-18c.md` con mediciones, tiempo y consumo; verificar que cubra todas las fases
