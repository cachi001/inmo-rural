# Tareas

Las maquetas y la propuesta se aprueban antes de empezar el grupo 3.

## 1. Maquetas

- [x] 1.1 Maquetar las pantallas de plataforma, equipo, solicitud y contraseña con la revisión 6 del diseño, a partir de las de C-04; verificar con capturas a 390x844 y 1440x900
- [x] 1.2 Registrar en `design.md` la aprobación del usuario; verificar que diga `Approval: approved` con fecha

## 2. Contrato (pull request propio)

- [x] 2.1 Actualizar `openapi.json` con la tabla de la decisión 9; verificar que `test_contrato.py` pase
- [x] 2.2 Actualizar `permisos.csv`, `matriz.py` y la cantidad de mutaciones de `ET_01`; verificar que `test_matriz.py` pase
- [x] 2.3 Agregar casos válidos e inválidos de los esquemas nuevos y ajustar la cuenta en la prueba y en el delta de `contrato-api`; verificar que todos den lo declarado
- [x] 2.4 Regenerar el cliente; verificar que la integración no encuentre diferencias
- [x] 2.5 Poner al día los documentos 07, 11 y 12 y la ficha C-14; verificar que no describan invitaciones por correo

## 3. Base

- [x] 3.1 Migración con `solicitud_alta`, `acceso_temporal`, provincia y localidad, y actualizar `modelo.dbml` y la especificación `modelo-base`; verificar con `test_modelo.py` y con ida y vuelta de la migración
- [x] 3.2 Permisos y seguridad por fila de las tablas nuevas, con dos agencias; verificar que la API no lea solicitudes y que una agencia no vea accesos temporales de otra
- [x] 3.3 Usuario de plataforma con clave y conexión propias, y presupuesto en `infra/README.md`; verificar que no lea ofertas ni equipo

## 4. Clerk desde la API

- [x] 4.1 Entregar la clave secreta a la API en un volumen propio; verificar que sin ella no arranque y que no aparezca en imágenes ni registros. `integral.sh` hoy exige que la API no la tenga: cambiar ese control por «solo web y API la tienen, y el trabajador no»
- [x] 4.2 Módulo con las cinco acciones y su reemplazo para ensayo; verificar plazos, errores, correo sin verificar y ausencia de datos en registros, sin red

## 5. Contraseña temporal

- [x] 5.1 Emisión, vencimiento y rechazo en `exigir` y `exigir_administrador`; verificar con la matriz completa que nada privado pase con el cambio pendiente
- [x] 5.2 `PUT /me/clave` y `clave_temporal` en `/me`; verificar cambio, contraseña no admitida, vencida y falla de Clerk
- [x] 5.3 Reemplazo por encargado y por plataforma; verificar los 409 de contraseña propia y de otra agencia.

## 6. Alta de inmobiliarias

- [x] 6.1 Copia de Georef con fuente, fecha y licencia; verificar que cada localidad tenga provincia y que una combinación inválida dé 400
- [x] 6.2 Solicitud pública y límite en NGINX; verificar repetición de correo, 429 y que no se cree ninguna cuenta
- [x] 6.3 Resolución y alta manual en tres pasos; verificar cortes después de cada paso, reintento, dos resoluciones a la vez y dirección ocupada
- [x] 6.4 Lista, suspensión, reactivación y edición; verificar 409, 422 y efecto en el pedido siguiente

## 7. Equipo

- [x] 7.1 Sumar, listar y consultar integrantes; verificar los escenarios de `equipo-de-agencia` con dos agencias
- [x] 7.2 Cambios de perfil y vigencia; verificar último encargado con dos bajas simultáneas en PostgreSQL real

## 8. Web

- [x] 8.1 Pantallas de plataforma y solicitud pública; verificar con pruebas y contra la maqueta
- [x] 8.2 Pantallas de inmobiliaria y equipo, con la contraseña visible una sola vez; verificar que no quede en la dirección, el almacenamiento ni el historial del navegador
- [x] 8.3 Paso de cambio de contraseña y aviso de vencida; verificar que no se pueda saltear entrando directo a `/panel`

## 9. Integración

- [x] 9.1 Correr `controles.sh` y `integral.sh` completos; verificar que terminen sin errores. Aprobados sobre `ca08beb`: [ejecución en GitHub](https://github.com/cachi001/inmo-rural/actions/runs/52316555545)
- [x] 9.2 Confirmar en el navegador que «Olvidé mi contraseña» funciona con una cuenta creada por la API. Recorrido real con correos `+clerk_test`: solicitar, aprobar, entrar, cambiar contraseña, sumar un vendedor y revocarlo; verificar cada paso en el navegador. Hecho el 2026-12-28 por el usuario con una cuenta creada por la API: recupera la contraseña y el primer ingreso se la volvía a pedir. Corregido el mismo día: la recuperada queda como definitiva, con pruebas contra la base
- [x] 9.5 Crear una cuenta, completar el primer ingreso con una contraseña y después confirmar el correo como su dueño: ver si la contraseña anterior sigue entrando y anotar el resultado (pedido en la revisión del PR 26). Si sigue, quien dio el alta podría llegar a otra inmobiliaria. **Resultado: sigue.** Detalle en «Risks» de `design.md`
- [x] 9.6 Cerrar la falla de 9.5 y repetir la prueba con Clerk de desarrollo. Con el correo confirmado, «Generar otra contraseña» responde que no se puede (probado por el usuario el 2026-12-28)
- [x] 9.3 Comparar cada pantalla con su maqueta en teléfono y escritorio; registrar el resultado en `design.md`
- [x] 9.4 Revisión de seguridad de la ficha; verificar que no queden hallazgos altos abiertos. Repetida el 2026-12-28: un hallazgo alto, corregido; uno bajo, anotado en «Risks» de `design.md`

## Workflow follow-up

- Traspaso en `knowledge-base/entrega/C-14.md` y revisión de Juan Cruz, C-15, si el orden vigente lo confirma.
- Validar tiempo y tokens antes de archivar.
