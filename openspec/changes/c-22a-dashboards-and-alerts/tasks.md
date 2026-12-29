# Tasks

Propuesta y diseño aprobados por `m6` el 2026-12-29.

## 1. Métricas

- [x] 1.1 Calcular en el Collector las métricas de pedidos, base y tareas, después del filtro, y verificar sus nombres y etiquetas con envíos inventados
- [x] 1.2 Comprobar el estado de la API y la web sin guardar el texto del error, y verificar la caída y la vuelta
- [x] 1.3 Verificar que los mensajes de tareas que cuenta el Collector existen en el código del trabajador
- [x] 1.4 Agregar Prometheus con 30 días, límites y red interna, y verificar su configuración activa

## 2. Alertas

- [x] 2.1 Escribir umbrales y reglas, y verificar con tiempo simulado que cada alerta se dispara, respeta su mínimo y se normaliza
- [x] 2.2 Agregar Alertmanager y el receptor local, y verificar que llegan el aviso y la normalización, y que una caída omite sus consecuencias
- [x] 2.3 Escribir el procedimiento de cada alerta en `infra/alertas/README.md` y verificar que cada enlace existe

## 3. Tableros

- [ ] 3.1 Agregar Grafana a pedido, de solo lectura, y verificar que carga sus fuentes y los cuatro tableros
- [x] 3.2 Verificar que toda métrica citada en tableros y alertas existe, y que un nombre inventado hace fallar el control

## 4. Integración

- [ ] 4.1 Sumar el control `alertas` a `infra/controles.sh` y a GitHub, y verificar que corre en el equipo
- [ ] 4.2 Sumar a la prueba integral una demora real, señuelos y redes, y verificar que pasa completa
- [ ] 4.3 Ampliar `infra/entregar.sh` y verificar una entrega con los componentes nuevos
- [x] 4.4 Medir la memoria con carga y documentarla con el uso en `infra/README.md`

## 5. Cierre

- [x] 5.1 Preparar `infra/alertas/ficha-carga-D02.csv` y verificar que conserva las filas del anexo y marca lo que falta acordar
- [x] 5.2 Completar el traspaso en `knowledge-base/entrega/C-22a.md` y verificar sus enlaces

## Workflow follow-up

- Abrir el pull request contra `develop`, con autorización de `m6`.
- Avisar a `m1` de las imágenes nuevas.
- Archivar después de la fusión. B92 se cierra al definir canal, responsable y suplente.
