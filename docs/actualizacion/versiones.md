# Versiones, contrato y evidencia

**2 de enero de 2027.** Los tres PR siguen abiertos, sin aprobación registrada. Hay solicitudes de revisión en el contrato y el catálogo. La implementación de la carga depende del contrato.

| Referencia | Contenido | Resultado de la ejecución |
|---|---|---|
| [Base 947162c](https://github.com/cachi001/inmo-rural/tree/947162c524a6f2394bc5421489e43ada70b51a20) | main y develop. 23 migraciones. | [8 de 8 en develop](https://github.com/cachi001/inmo-rural/actions/runs/52867631636) |
| [PR 70](https://github.com/cachi001/inmo-rural/pull/70) en [a50c6bd](https://github.com/cachi001/inmo-rural/commit/a50c6bdad57cef434dd385fdbb31c5b243b9e709) | OpenAPI y cliente generado. Dos archivos. | [8 de 8 en 11 min 31 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587), 1.618 pruebas |
| [PR 69](https://github.com/cachi001/inmo-rural/pull/69) en [4121e4c](https://github.com/cachi001/inmo-rural/commit/4121e4c1e92efaccc815347e7309e1be7e5fd580) | Aplicación, 25 migraciones y cambios de operación. | [8 de 8 en 11 min 26 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155), 1.731 pruebas |
| [PR 71](https://github.com/cachi001/inmo-rural/pull/71) en [5468e25](https://github.com/cachi001/inmo-rural/commit/5468e2532d184ae64d920c05c208df1e1b59eb3a) | Catálogo público, 51 archivos. Conserva el contrato y las migraciones de la base. | [8 de 8 en 11 min 17 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247) |
| EasyPanel | El repositorio documenta una instalación inicial. | Versión y operación actuales sin comprobar |

[Comparar los 103 archivos de implementación](https://github.com/cachi001/inmo-rural/compare/a50c6bdad57cef434dd385fdbb31c5b243b9e709...4121e4c1e92efaccc815347e7309e1be7e5fd580). El PR 69 incluye como antecedente el commit del 70 y mantiene el mismo contenido que 874686c. La comparación con la base anterior muestra 105 archivos. Contra el contrato quedan 66 archivos web, 25 de API, 11 de infraestructura y el modelo DBML. Las dos ejecuciones comparten casos y no se suman para estimar la cobertura.

## Catálogo y maquetas

La revisión de catálogo parte de `947162c`. El PR 71 modifica la web y sus pruebas. En una agencia de ensayo, verificá la recuperación de filtros, las propiedades reservadas, la galería sin imágenes y la salida del visor 3D. Si se combina con el PR 69, revisá en conjunto la portada, el mapa, los estilos y sus pruebas. Los resultados por rama no cubren esa combinación.

[GitHub Pages](https://cortezalberto.github.io/inmorural-maquetas/) sirve una copia estática independiente de [la documentación de maquetas](https://github.com/cachi001/inmo-rural/tree/DOC-02-maquetas/docs/maquetas). La [publicación de referencia](https://github.com/cortezalberto/inmorural-maquetas/commit/027f86fa53044886811f2d6f185035b25e82bb76) permite observar los diseños sin iniciar sesión. Para verificar el sistema real hay que identificar el commit instalado y usar su entorno de prueba.

## Contrato y migraciones

El identificador OpenAPI 1.8.0-piloto.r14-s6 aparece en las dos versiones. El recuento de 49 rutas, 58 operaciones y 118 esquemas se mantiene. Identificá el archivo por commit. [Inventario completo](referencia.md).

| Operación | Antes de integrar la candidata | Cambio que se revisa |
|---|---|---|
| E02_12, decisión sobre la ficha | Una ficha puede enviarse sin el permiso previo y bloquearse al aprobar. | Acción `pedir_difusion` y exigencia de permiso vigente al enviar y aprobar. |
| E07_01, subida | El contrato anterior carece del nombre privado. | `X-Nombre-Archivo` identifica el nombre de origen. La lectura se limita a la membresía de la subida. |
| E07_02, galería | La galería no ofrece este mecanismo de recepción individual. | `ofertaId` limita el listado. `Idempotency-Key` y `X-Revision-Id` permiten consultar el intento propio. Comprobar `recepcion_verificada` y la respuesta individual. |

El resumen puede incluir `portada_id` y `difusion_solicitada_en`. La migración [0024](https://github.com/cachi001/inmo-rural/blob/4121e4c1e92efaccc815347e7309e1be7e5fd580/apps/api/inmorural_api/db/migraciones/versions/v0024_pedido_difusion.py) une fecha y versión positiva del pedido. La [0025](https://github.com/cachi001/inmo-rural/blob/4121e4c1e92efaccc815347e7309e1be7e5fd580/apps/api/inmorural_api/db/migraciones/versions/v0025_nombre_privado_foto.py) enlaza el archivo con la membresía de su agencia. Los archivos anteriores pueden conservar ambos datos vacíos. La migración no permite inferir el autor de la foto a partir de quien modificó el permiso.

## Riesgos de aceptación

La [matriz de la base](../../apps/api/pruebas/casos_de_aceptacion.md) cubre separación de agencias, privacidad, bajas, reservas y precios. El PR 69 agrega la [prueba de funciones aplazadas AC1](https://github.com/cachi001/inmo-rural/blob/4121e4c1e92efaccc815347e7309e1be7e5fd580/apps/api/pruebas/db/test_ac1.py). Comprueba las cuatro operaciones manuales de canales y bajas de M27 (E09_02, E09_04, E09_05 y E09_06) y la ausencia de contactos, tareas y exportaciones de funciones excluidas. Falta repetir la comprobación tras la integración.

## Controles de integración

Cada enlace abre un registro de la ejecución correspondiente. Los trabajos se ejecutan en paralelo y los tiempos no son acumulables.

| Control | Contrato a50c6bd | Aplicación 4121e4c | Catálogo 5468e25 |
| --- | --- | --- | --- |
| cambios | [10 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630515239) | [10 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630768644) | [8 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826492431) |
| python | [1 min 54 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630515176) (432 casos) | [1 min 41 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630768736) (441 casos) | [1 min 45 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826492884) |
| web | [43 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630515129) (267 casos) | [47 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630768855) (342 casos) | [41 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826492856) |
| secretos | [32 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630515137) | [22 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630768452) | [23 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826492892) |
| alertas | [2 min 30 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630514921) | [2 min 31 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630768669) | [2 min 31 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826492805) |
| plataforma (pruebas) | [5 min 27 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630592898) (919 casos) | [5 min 04 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630847873) (948 casos) | [6 min 18 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826552971) |
| plataforma (servicios) | [6 min 17 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630592944) | [5 min 06 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630847884) | [4 min 51 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826553080) |
| respaldos | [11 min 15 s](https://github.com/cachi001/inmo-rural/actions/runs/53163923587/job/164630592855) | [11 min 11 s](https://github.com/cachi001/inmo-rural/actions/runs/53164004155/job/164630847832) | [11 min 03 s](https://github.com/cachi001/inmo-rural/actions/runs/53225642247/job/164826553012) |

El cambio y el regreso en la aplicación produjeron 168 respuestas correctas durante el muestreo de API y portada. Hubo intervalos de hasta 1,08 s entre consultas a la portada. Se recuperó la copia en 29 s, con una antigüedad de 184 s para datos y 183 s para fotos. Son tiempos de ensayo. La referencia de 30 s corresponde a la ejecución del contrato o a ensayos anteriores.

[Datos de verificación de GitHub, referencias y trabajos](evidencia/controles-2027-01-02.json). La actualización documental cotejó los registros existentes sin disparar otras ejecuciones.

## Orden de integración

```mermaid
flowchart TD
  C["PR 70. Contrato y cliente"] --> R["Obtener revisión independiente"]
  R --> D["Integrar el contrato en develop con autorización"]
  I["PR 69. Carga y operación"] --> A["Actualizar y revisar la implementación"]
  D --> A
  A --> B["Comprobar el resultado de cada integración"]
  K["PR 71. Catálogo"] --> L["Revisar el catálogo por separado"]
  L --> B
  B --> V["Repetir los ocho controles sobre la versión elegida"]
  V --> H["Confirmar la aprobación y evaluar el piloto"]

```

Cada cambio requiere revisión de un integrante distinto del autor. El catálogo se puede revisar independientemente del contrato. Si se incluye en la entrega, comprobar también el resultado combinado. Si se modifica la base, comprobar de nuevo los controles. El pase a main y el despliegue tienen sus propias autorizaciones. [Criterios del proyecto](../../CHANGES.md) y [seguimiento de salida](produccion.md).
