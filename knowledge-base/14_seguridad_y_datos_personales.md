# Seguridad y datos personales

## Comprobaciones pendientes de operación

El ejercicio de laboratorio cubrió separación entre agencias y revocación. Para habilitar cuentas reales, verificar el segundo factor y la recuperación de acceso, el destino externo de copias y la entrega de alertas. En la candidata, el nombre original de la foto solo se devuelve a la membresía que la subió, si corresponde. Excluir nombres, coordenadas y enlaces privados de evidencias compartidas.

El enlace de las maquetas es público. Usá únicamente datos ficticios. Retirá identificadores, contactos y rutas del equipo antes de compartir evidencias.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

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

Las [lecturas previas y de plataforma](../apps/api/inmorural_api/db/migraciones/versions/v0002_accesos.py) y la [cola por agencia](../apps/api/inmorural_api/db/migraciones/versions/v0003_trabajo.py) están en las migraciones. Contrastá las acciones con la [matriz vigente](../apps/api/inmorural_api/auth/matriz.py) y repetí la comprobación de acceso con dos agencias en la versión final.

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
