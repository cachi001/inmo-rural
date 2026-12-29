# Tasks

## 0. Antes de programar

- [x] 0.1 Aprobación de la propuesta y la maqueta por `m7`; verificar que quede en `design.md`
- [x] 0.2 Unir `develop` con C-16 adentro; verificar que la última migración sea la anterior a la nuestra

## 1. Base

- [x] 1.1 Crear la migración con la regla pública única, la función de lectura y sus permisos; verificar subida, bajada y que el rol público no lea el punto privado, la constancia ni el motivo

## 2. API

- [x] 2.1 Ocultar, proteger y retirar; verificar estados admitidos, reserva intacta, borradores, RN08 caído, versiones y dos agencias
- [x] 2.2 Mostrar; verificar RN08, total, difusión, permiso, barrera y cerradas
- [x] 2.3 Repetición, conflicto y dos pedidos a la vez; verificar un solo evento
- [x] 2.4 Quitar el freno `ubicacion_exacta` y comprobar el permiso al enviar y aprobar, y la barrera al aprobar; verificar una exacta publicada de punta a punta, y que tras proteger y aprobar una aproximada una exacta siga dando 422 hasta mostrar
- [x] 2.5 Baja y vencimiento del permiso; verificar que corten lo publicado, con reserva, sin tocar un borrador ajeno ni reabrir una retirada
- [x] 2.6 Ficha pública sobre la regla única; verificar 404, 410, antecedente, exacta vigente y vencida, y que ningún punto privado salga
- [x] 2.7 Caducidad de la respuesta preparada y habilitada; verificar ocultar, proteger, retirar, volver a mostrar y vencer

## 3. Web

- [x] 3.1 Ventanas de ocultar, proteger, mostrar, retirar y descartar; verificar con pruebas y contra la maqueta
- [x] 3.2 Acciones y avisos por perfil y estado, incluido el permiso vencido; verificar con pruebas
- [x] 3.3 Ficha pública con la exacta, con y sin la entrada, y textos de ubicación y revisión que decían que no se podía; verificar con pruebas y contra la maqueta

## 4. Verificación

- [x] 4.1 `infra/controles.sh` y `infra/pruebas/integral.sh`; verificar que terminen bien
- [x] 4.2 Comparar con la maqueta a 390×844 y 1440×900, con la API y la base reales
- [ ] 4.3 Recorrido con una sesión real de Clerk antes de pasar a `main`

## 5. Cierre

- [ ] 5.1 Actualizar `knowledge-base/entrega/C-13.md` y `metricas.md`; al unir, sumar el consumo de la revisión y marcar `CHANGES.md`
- [ ] 5.2 Revisión de otra persona, por gobernanza CRÍTICO
