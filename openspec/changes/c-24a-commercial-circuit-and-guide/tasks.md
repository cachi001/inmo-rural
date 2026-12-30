# Tasks

## 1. Antes de programar

- [x] 1.1 Aprobar la propuesta, las decisiones 1 a 6 y las maquetas
- [x] 1.2 Comprobar que C-11b, C-15, C-18b, C-19b y C-20 estén unidas, actualizar la rama y repasar la propuesta contra lo unido
- [ ] 1.3 Acordar D07 en el PR 52
- [x] 1.4 Registrar el cambio en `knowledge-base/11_cambios_sobre_r14s6.md`
- [x] 1.5 Definir dónde se hace el recorrido con dos teléfonos: en el navegador, sin teléfonos, por decisión de `m2`

## 2. Contrato y base

- [x] 2.1 Sumar las operaciones de E09 y sus permisos en un pull request propio y regenerar el cliente; verificar con las pruebas de contrato
- [x] 2.2 Crear `canal` y `baja_canal` con una migración; verificar subida, bajada, seguridad por fila con dos inmobiliarias y que una baja no se modifica
- [x] 2.3 Mantener en la base desde cuándo no se ofrece cada oferta; verificar reservar, liberar, cerrar, ocultar, proteger, mostrar, retirar, descartar un borrador y aprobar otra revisión

## 3. API

- [x] 3.1 Listar y guardar canales; verificar permisos, límite de dos, misma persona y canal bloqueado al irse un responsable
- [x] 3.2 Calcular las pendientes; verificar reservar, liberar, volver a reservar, vender, ocultar, retirar y un canal cargado después
- [x] 3.3 Confirmar una baja; verificar titular, suplente, otra persona, constancia vacía, repetición y dos a la vez
- [x] 3.4 Verificar que la constancia no sale en páginas públicas, registros ni trazas

## 4. Web

- [x] 4.1 Construir la pantalla de canales y sumarla al menú; verificar por perfil, sin canales, bloqueado y al día
- [x] 4.2 Construir la confirmación; verificar errores, conflicto y corte de conexión
- [x] 4.3 Sumar «Bajas por canal» al detalle de la propiedad; verificar disponible y no disponible
- [x] 4.4 Comparar cada pantalla con su [maqueta](mockups/README.md) en teléfono y escritorio

## 5. Guía y circuito

- [x] 5.1 Escribir la guía y la planilla en `docs/operacion/`; verificar que otra persona las siga sin ayuda. Escritas; `m2` decidió cerrar sin esa verificación
- [x] 5.2 Recorrer campo, casa y lote en dos teléfonos con dos inmobiliarias; registrar cada paso, su hora y su resultado. Hecho en el navegador, con una inmobiliaria: ver [recorrido](recorrido.md)
- [x] 5.3 Comparar la respuesta con el catálogo en los tres casos
- [x] 5.4 Retirar una propiedad y probar el enlace y las fotos anteriores

## 6. Integración

- [ ] 6.1 Correr `controles.sh`; la verificación integral la corre `plataforma`
- [ ] 6.2 Escribir el traspaso y avisar a C-24b
