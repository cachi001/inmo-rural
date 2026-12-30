# Tasks

## 1. Límite por origen (fuera de zona: `infra/entrada/`)

- [x] 1.1 Prueba que muestre el problema: nombres inventados desde un origen dejan a otro sin catálogo
- [x] 1.2 Zonas de `limit_conn` para catálogos y fichas, y para fotos públicas
- [x] 1.3 Comprobar 20 visitas juntas, la galería de 30, las precargas del catálogo y que `integral.sh` siga pasando

## 2. Cupos con la respuesta (`pruebas/fallas/`)

- [x] 2.1 Con A agotada, B prepara y copia; A retira y el texto anterior no se copia
- [x] 2.2 Medir cuántas visitas juntas admite el catálogo general

## 3. Cortes (`pruebas/fallas/`)

- [x] 3.1 Armar `ensayo.sh` con un entorno temporal y dos inmobiliarias
- [x] 3.2 API caída: catálogo y ficha en 503, y vuelta
- [x] 3.3 Respuesta de escritura perdida y pedido que no llega, con ET_01
- [x] 3.4 Recolector detenido (PR35)
- [x] 3.5 Ingreso caído
- [x] 3.6 Mapa caído, en el navegador

## 4. Alerta de cupos (fuera de zona: `infra/alertas/`)

- [x] 4.1 Regla, umbral, prueba con tiempo simulado y procedimiento
- [x] 4.2 `infra/controles.sh alertas`

## 5. Paso a manual

- [x] 5.1 Guía por corte en `pruebas/fallas/README.md`
- [x] 5.2 Cronometrar los avisos con tiempos reales; el paso a mano lo ensaya un agente a pedido de Emiliano (falta que lo mida una persona)
- [x] 5.3 Anotar resultados y decidir los umbrales con esas mediciones

## 6. Cierre

- [x] 6.1 Ruff, `controles.sh secretos` e `integral.sh`
- [x] 6.2 Traspaso `knowledge-base/entrega/C-22b.md` con tiempos y consumo
