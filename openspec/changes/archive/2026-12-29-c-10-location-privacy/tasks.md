# Tasks

Las pantallas (grupo 6) no empiezan hasta que la [maqueta](mockups/README.md) esté aprobada; es su criterio de aceptación.

## 1. Pruebas de aceptación

- [x] 1.1 Escribir `apps/api/pruebas/db/test_ubicacion.py` con A01 a A09 y N01 a N07, y verificar que fallan por aserción o por 404 antes de construir

## 2. Base

- [x] 2.1 Crear la migración `0011` (tablas, restricciones, seguridad por fila, disparadores y permisos) y verificar subida, bajada y aislamiento con dos agencias
- [x] 2.2 Crear `ficha_publica_ubicada` con precisión y punto público, sin tocar `ficha_publica`, y verificar que su rol no puede leer las columnas privadas (N07)
- [x] 2.3 Actualizar las pruebas que fijan la última migración y la cantidad de tablas, y verificar que pasan

## 3. API de ubicación

- [x] 3.1 Escribir los modelos de `ubicacion/` y verificar sus formas contra el contrato, incluidos los 400
- [x] 3.2 Construir E03_01 y verificar A01, N02 y el caso sin ubicación
- [x] 3.3 Construir E03_02 con el orden de evaluación del diseño y verificar A04 a A07 y N03 a N06
- [x] 3.4 Copiar la ubicación al abrir otra revisión y verificar A09

## 4. Permiso de precisión

- [x] 4.1 Construir el comando de alta y baja, y verificar vigencia, vencimiento, baja, repetición y que la salida no trae datos privados
- [x] 4.2 Documentar el comando en `infra/README.md` y verificar que funciona como está escrito

## 5. Publicación

- [x] 5.1 Sumar la ubicación a la ficha y a la vista previa, y verificar A02 y A03
- [x] 5.2 Frenar la exacta en faltantes y verificar A08
- [x] 5.3 Buscar los puntos privados en respuestas, errores, registros y trazas, y verificar N01
- [x] 5.4 Regenerar el cliente si el contrato cambia y verificar la prueba de contrato

## 6. Web

- [x] 6.1 Sumar MapLibre y la política de contenido del panel, y verificar que las páginas públicas no habilitan el dominio del mapa
- [x] 6.2 Construir «Ubicación» según la maqueta y verificar con pruebas el guardado, 403, 409, 422 y la carga manual
- [x] 6.3 Habilitar «Ubicación» en las secciones y sumarla a «Revisión», y verificar con pruebas

## 7. Integración

- [x] 7.1 Correr `controles.sh python`, `web` y `secretos`, la integración con PostGIS e `integral.sh`, y verificar que pasan
- [x] 7.2 Comparar cada pantalla con la maqueta a 390×844 y 1440×900, y guardar las capturas en `mockups/verify/`
- [x] 7.3 Completar `knowledge-base/entrega/C-10.md` y la zona real en `CHANGES.md`, y verificar los enlaces

## Workflow follow-up

- Medir el consumo de tokens y archivar después de unir el PR.
