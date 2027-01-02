# InmoRural al 2 de enero de 2027

**Recomendación para la dirección.** Continuar los ensayos aislados con información ficticia. Mantener aplazados el piloto formal y el ingreso de datos reales. La próxima decisión es la revisión independiente del contrato de la API. El equipo puede preparar en paralelo las pruebas con personas y la guardia.

[Informe de situación en Word](Estado-de-InmoRural-2027-01-02.docx) · [Índice general](../README.md) · [Resultados comprobables de GitHub](versiones.md)

## Qué funciona y dónde

| Edición | Alcance comprobado | Límite de la evidencia |
|---|---|---|
| [Base en 947162c](https://github.com/cachi001/inmo-rural/tree/947162c524a6f2394bc5421489e43ada70b51a20) | Gestión de agencias y equipos, cartera, revisiones, ubicación y fotos, catálogo, QR, reservas, bajas, consultas y trabajo en segundo plano. Las 32 fichas de [la planificación técnica](../../CHANGES.md) figuran hechas. | El cierre de las tareas de desarrollo no determina qué versión atiende al público. |
| [Contrato en a50c6bd](https://github.com/cachi001/inmo-rural/pull/70) | Especificación y cliente generado. Ocho controles satisfactorios. | Revisión independiente solicitada. Sin dictamen registrado en la consulta. |
| [Aplicación en 4121e4c](https://github.com/cachi001/inmo-rural/pull/69) | Carga guiada, recepción por archivo, permiso por versión, respuesta comercial y cambios de operación. Ocho controles satisfactorios. | PR abierto, con el contrato incorporado en su historial. Falta revisar la diferencia final después de integrar el contrato. |
| [Catálogo en 5468e25](https://github.com/cachi001/inmo-rural/pull/71) | Búsqueda, mapas, fotos, consulta y accesibilidad. Ocho controles satisfactorios. | Revisión solicitada, sin dictamen. Evaluar el catálogo por separado y volver a probarlo con la base elegida. |
| [Instalación documentada](../../infra/easypanel.md) | La comprobación del 30 de diciembre de 2026 registra portada, pantalla de ingreso y salud. | Sin consulta a EasyPanel en esta edición. Se desconoce si las imágenes activas corresponden a alguna de estas referencias. |

## Qué cambió desde el análisis inicial

1. **Carga.** La candidata permite guardar con una identificación mínima. Explica qué falta para enviar y conserva la referencia al retomar. La autorización de una imagen y el permiso de la ficha tienen recorridos separados. [Practicar con una oferta de ejemplo](carga.md).
2. **Respuesta comercial.** P06 vuelve a comprobar la disponibilidad antes de compartir. P07 mantiene la propiedad seleccionada durante la copia. P08 unifica la presentación de superficie y precio. En la candidata, un total inferior a un centavo se omite y se avisa a quien carga. Verificar de nuevo estos tres casos sobre la versión que se decida publicar.
3. **Operación.** El ensayo de cambio de versión registró 168 consultas correctas. La recuperación aislada tomó 29 segundos en la ejecución de la aplicación. La medición deja intervalos entre consultas y excluye el tiempo de aviso, la decisión humana y la conciliación. [Datos y duración por control](versiones.md).
4. **Experiencia de uso.** A04 tuvo ayuda y B04 fue automatizada. El acceso desde un Samsung acredita conectividad. Falta observar una tarea completa en cada teléfono y comparar dos rondas de seis participantes diferentes. [Protocolo y 24 tareas](usabilidad.md).

**Catálogo público.** El PR 71 se revisa de forma independiente. Para ver las propuestas, recorré las [maquetas públicas](https://cortezalberto.github.io/inmorural-maquetas/). El sitio contiene datos ficticios y no permite validar una versión instalada.

## Qué impide habilitar datos reales

| Riesgo | Responsable propuesto | Evidencia para cambiar la decisión |
|---|---|---|
| Probar un código diferente al que se instala | Revisor y responsable de versión | Dictámenes de las versiones incluidas, ocho controles sobre el código final y correspondencia entre commit, imágenes y esquema. |
| Difundir una oferta retirada, una foto sin permiso o una ubicación privada | Encargado de agencia y pruebas | Contrastar vista pública, QR, consulta, revocación, reserva y bajas en portales manuales. Comprobar aislamiento entre dos agencias. |
| No poder recuperar el servicio o contactar a una persona | Operación | Destino externo verificado, restauración en réplica, acuse del titular y suplente, paso a planilla y conciliación cronometrada. |
| Depender de ayuda para terminar una ficha | Producto y pruebas | Medir finalización, tiempo, errores y ayudas en condiciones comparables. Incluir teclado, lector de pantalla y teléfonos físicos. |
| Confundir ensayo con autorización | Dirección y agencia | Decidir por escrito el piloto ficticio y luego la admisión de una sola agencia real. Registrar límites y condiciones de suspensión. |

## Próximos pasos en orden

- **Revisión de código (P20).** Obtener la revisión del PR 70, actualizar y validar el PR 69 después de integrar el contrato y revisar el PR 71 por separado. La aprobación debe corresponder al código final.
- **Preparación en paralelo (P01–P19).** Mantener el registro de pendientes de operación y permisos. Probar con otra persona la [guía de soporte](soporte.md). Las comprobaciones que precisan el panel del servidor quedan abiertas.
- **Ensayos y decisión (P21–P25).** Medir capacidad y fallos, dos teléfonos físicos y recuperación con responsables. Revisar el acta del piloto ficticio.
- **Incorporación gradual (P26–P30).** Si se autoriza, comparar con la planilla y decidir la primera agencia. Observar al menos 72 horas antes de considerar una segunda y verificar el aislamiento en ambos sentidos.

[Estado, responsables sugeridos y criterio por tarea](Seguimiento-P01-P30.csv) · [Plan de producción legible](produccion.md) · [Inventario técnico](referencia.md)

## Fuentes y alcance

Se contrastaron el código y las ramas de GitHub, el contrato, las migraciones, las guías de infraestructura y las evidencias locales de los ensayos. Los resultados de integración provienen de ejecuciones existentes. Esta edición documental no ejecutó otra campaña de pruebas ni modificó las ramas remotas. Los responsables del plan son propuestas. No se verificaron asignaciones externas en ClickUp. Se mantienen las actas, los diseños y las especificaciones aprobadas con su fecha.
