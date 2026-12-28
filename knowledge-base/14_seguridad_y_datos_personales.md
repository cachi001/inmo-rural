# Seguridad y datos personales

## Multiagencia
Una sola instalación, una sola API y una sola base para todas las agencias. «API por agencia» del diagrama de R3 se entiende como cupos y permisos por agencia, no como una instalación separada.

## Barreras de aislamiento
1. La API verifica identidad, agencia activa y vínculo en cada acción.
2. Las claves de dominio incluyen la agencia.
3. Seguridad por fila en la base:
   - Activada y forzada en las tablas que tienen agencia.
   - API y trabajador usan roles sin permiso para saltearla y que no son dueños de las tablas.
   - La agencia se fija solo dentro de la transacción (PR34).
   - Migraciones con un rol aparte.
   - Una prueba con dos agencias tiene que fallar ante un cruce.

**(TBD) en B12:** políticas para las acciones de plataforma, para que el trabajador tome tareas de varias agencias y para las tablas sin agencia, como `persona`.

## Controles P0 aprobados
S01 segundo factor (P y R), S03 HTTPS y cabeceras, S04 aislamiento en la base, S06 secretos y S09 respaldos. Detalle y P1 en la [revisión](../Definitiva/12-Propuesta-seguridad.md).

## Datos personales
- Antes de cargar datos de personas reales se cierran los controles P0 y el encuadre legal (S13).
- No se registran interesados.
- Ninguna señal de observación lleva teléfono, correo, coordenadas privadas, textos preparados ni motivos.
- **(TBD):** Ley 25.326, retención y borrado, a validar con un profesional.

## Conservación de registros técnicos

| Registro | Se conserva |
|---|---|
| Trazas | 7 días |
| Logs operativos | 14 días |
| Métricas | 30 días |

El historial de negocio vive en la base y no se rige por estos plazos; su retención está pendiente (S13).
