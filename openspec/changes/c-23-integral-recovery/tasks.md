# Tasks

No empezar el grupo 2 sin las aprobaciones del grupo 1.

## 1. Antes de programar

- [x] 1.1 `m2` aprueba propuesta y diseño (autonomía CRÍTICA): 2026-12-30
- [ ] 1.2 (pendiente, no frenó la construcción) `m4` acepta los límites de D08 y el cambio en `infra/respaldos/restaurar.sh`
- [x] 1.3 C-22b y C-22c unidas; ajustar 4.3 a lo que dejaron
- [x] 1.4 Definir quién confirma por cada inmobiliaria: su encargado. Si no contesta, la inmobiliaria queda suspendida
- [x] 1.5 Revisar esta propuesta contra `develop` y las horas (28 h sin reestimar)

## 2. Modo conciliación

- [x] 2.1 Pruebas primero: cada operación pública y de respuesta da 503, el panel funciona y una operación sin clasificar hace fallar la prueba
- [x] 2.2 El control en la API y su variable en `infra/compose.yml`, y verificar que sin ella nada cambia
- [x] 2.3 Verificar en la web el aviso de sin servicio en ficha, QR, recorrido, los dos catálogos y la portada

## 3. Conciliar y reabrir

- [x] 3.1 Restaurar lo último archivado en modo conciliación, informando las fotos que falten
- [x] 3.2 Lista por inmobiliaria, y verificar con dos que no se cruzan y que no pasa a los registros
- [x] 3.3 Comando que suspende los accesos marcados antes de abrir el panel, y verificar dos inmobiliarias, único encargado y repetición
- [x] 3.4 Comando de reapertura, y verificar cada rechazo: sin confirmar, sin cargar, cambio posterior, foto ausente, otra versión y sin respaldo nuevo
- [x] 3.5 Puesta en servicio: claves, destino nuevo, primera copia completa y trabajador con la revalidación activa

## 4. Ensayo

- [x] 4.1 Destruir el origen después de bajas que la copia no tiene, en dos inmobiliarias, recuperar y comprobar que ninguna vuelve: retiro en las dos, reserva, foto y acceso. El permiso exacto y la inmobiliaria suspendida se prueban con base real, sin restaurar
- [x] 4.2 Respuesta preparada y respuesta habilitada anteriores a la baja: 200 caducada y 409 al copiar
- [x] 4.3 Cola después de una falla parcial: almacén cortado y trabajador detenido
- [x] 4.4 Medir pérdida, paso a manual y recuperación contra D08
- [ ] 4.5 Ensayo con dos encargados reales, con sus tiempos

## 5. Cierre

- [x] 5.1 Procedimiento en `infra/recuperacion/README.md` y enlace desde el de respaldos y la guía de `docs/operacion/`
- [x] 5.2 Acta sin datos personales y traspaso `knowledge-base/entrega/C-23.md` con tiempo y consumo
