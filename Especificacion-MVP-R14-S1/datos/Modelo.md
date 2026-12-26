# Modelo de datos · PostgreSQL y PostGIS · S1

**R14 · S1 · Documento de trabajo.** Las once decisiones están pendientes de validación. Los resultados se expresan como condiciones que habrá que comprobar. No hay autorización de inicio.

[Supuestos y datos faltantes](../Supuestos.md) · [Reglas](../Reglas.md) · [Backlog](../Backlog.md) · [Casos de RN08](../Publicacion.md)

[Índice](../LEEME.md) · [DBML declarativo](Modelo-Coevo.dbml) · [Diccionario del piloto](Diccionario.csv) · [Claves foráneas](Relaciones.csv) · [Impacto por atributo](Impacto-301-campos.csv) · [Impacto por relación](Impacto-81-relaciones.csv)

## Qué cambia en S1

- En E02 el borrador admite datos incompletos. RN08 informa faltantes por tipo. La API distingue consulta expresa de precio pendiente, contrasta permisos y vigencia y no acepta una revisión incompleta. Ver [matriz de nueve escenarios](../Publicacion.md).
- En E04 la ficha textual autorizada admite una colección de imágenes vacía. Una oferta reservada no es una ficha disponible. La respuesta previa se revalida antes de copiar y no se puede abrir un canal externo.
- En E05 se ensaya el cierre directo documentado sin fabricar una reserva. Sólo R puede cerrar. Para S1 se propone conservar la referencia al respaldo en el acta externa, con oferta y fecha. La API no comprueba un adjunto inexistente. Si Romero exige cargar o bloquear por comprobante digital, revisar D01, D05, B31, contrato y persistencia antes de implementarlo.
- En E07 la revocación deniega nuevas descargas. El permiso de difusión de la ficha y el derecho sobre la imagen son independientes.
- No se incorporan rutas, columnas, roles ni permisos adicionales. E06, E08 y E09 siguen sin API comercial. La versión documental S1 añade notas de dominio a siete operaciones. Los ejemplos de estructura no ejecutan RN08, controles de autorización ni transacciones.

## Alcance lógico propuesto

El perfil usa 19 de las 28 tablas de R3, 197 de 301 atributos y 54 de 81 relaciones. Los elementos no utilizados siguen en la referencia. Si la base existente ya contiene los objetos diferidos se conservan, sin habilitar lectura, escritura ni tareas. En una base nueva y aislada el DBML representa el núcleo mínimo. No ejecutar eliminaciones ni usar este diseño como migración.

| Ámbito | Tablas necesarias | Tablas futuras | Atributos activos | Relaciones de salida |
| --- | --- | --- | --- | --- |
| E01 | agencia, persona, invitacion, membresia | — | 38 | 7 |
| E02 | inmueble, oferta, revision, autorizacion, publicacion | — | 58 | 16 |
| E03 | ubicacion | — | 16 | 4 |
| E04 | preparacion | — | 10 | 4 |
| E05 | reserva, cierre, importe_cierre | — | 27 | 11 |
| E06 | — | contacto, pedido, aviso | 0 | 0 |
| E07 | archivo, foto_revision | pieza | 17 | 5 |
| E08 | actividad | — | 10 | 3 |
| E09 | — | anuncio, verificacion, lote_carga, fila_carga, origen_pedido | 0 | 0 |
| ET | comando, trabajo | — | 21 | 4 |

### Relaciones principales

El diagrama resume las relaciones de negocio. El CSV y el DBML detallan las claves compuestas por agencia y las referencias cruzadas.

[Mermaid editable](../diagramas/Relaciones.mmd) · [Diagrama vectorial](../diagramas/Relaciones.svg)

```mermaid
erDiagram
    agencia ||--o{ invitacion : emite
    agencia ||--o{ membresia : delimita
    persona ||--o{ membresia : participa
    agencia ||--o{ inmueble : contiene
    inmueble ||--o{ oferta : origina
    oferta ||--o{ revision : versiona
    revision ||--o| autorizacion : documenta
    oferta ||--o{ publicacion : registra
    revision ||--o| ubicacion : ubica
    revision ||--o{ foto_revision : ordena
    archivo ||--o{ foto_revision : ilustra
    revision ||--o{ preparacion : sustenta
    oferta ||--o{ reserva : admite
    oferta ||--o| cierre : concluye
    cierre ||--o{ importe_cierre : historiza
    agencia ||--o{ comando : delimita
    comando ||--o{ actividad : identifica
    comando ||--o{ trabajo : difiere
```


## Invariantes que no se pueden recortar

1. **Agencia.** Verificar permiso y pertenencia por acción. No unir personas por correo. Las claves de dominio incluyen la agencia. Al reutilizar conexiones fijar el contexto sólo en la transacción. Impedir revocar al último responsable.
2. **Identidad comercial.** Referencia única por agencia incluso tras la baja. Separar inmueble, oferta, revisión de trabajo y versión pública. La revisión pública debe pertenecer a la misma oferta. No reutilizar una referencia para otro negocio. Aplicar los índices únicos parciales descritos en el DBML.
3. **Precio.** Importe decimal con dos posiciones, área positiva con cuatro. Convertir 12.500,00 a 12500.00 tras confirmación. Comparar el total por ha multiplicando importe por ofrecida_m2 y dividiendo por 10.000 antes de redondear para mostrar. No sustituir superficie ofrecida por terreno o cubierta. Con moneda incompatible o base desconocida excluir de un filtro numérico. En ventas, monto privado ausente es pendiente. Precio pendiente bloquea publicación, a consultar es explícito.
4. **Geografía.** Point y MultiPolygon con SRID 4326. Coordenadas en orden longitud y latitud. Rechazar geometría vacía o inválida. Comprobar autorizaciones antes del filtro espacial y aplicar GiST sobre punto_publico. El punto de entrada no deriva del contorno. No inferir el área comercial del cálculo de PostGIS.
5. **Concurrencia.** Una reserva activa por oferta y un solo cierre compatible. Claves de idempotencia por agencia y persona, vinculadas a operación e intención. El reintento no duplica un efecto ni sustituye la política registrada. En una mutación, confirmar dominio, comando y actividad de negocio aplicable juntos. La carga de foto agrega su trabajo en la misma transacción. Un fallo no deja efectos parciales.
6. **Versiones.** Distinguir version de concurrencia, version_comercial de oferta y versión del lote de RN08. No adelantar una generación de caché. El lote vigente y motivo se guardan en comando.politicas cuando procede. Las ejecuciones en sombra no alteran los hechos.
7. **Objetos privados.** La base registra referencias de objetos y evidencia de uso. Una revocación prevalece sobre el resultado tardío. Conciliar objetos externos después de una interrupción. No servir el original ni reabrir la descarga sin comprobar derechos tras restaurar.
8. **Cola.** En trabajo, sólo preparar_copia con recurso de la misma agencia. Reclamar atómicamente con plazo en disponible_en e intentos creciente sin reinicio. Confirmar con estado, agencia, ID, plazo e intento vigentes. Si el efecto es incierto, conciliar antes de reintentar. Separar reintento y revisión humana.

## Diferencias respecto de R3

| Ubicación | Efecto en ensayo | Al reactivar |
| --- | --- | --- |
| revision.texto_origen | Omitido. No se conserva el aviso pegado. | B19 exige revisar almacenamiento privado y distinguir sugerencia de confirmación. |
| preparacion.pedido_id | Omitido junto con la FK compuesta hacia pedido. No hay alta ni lectura de contactos. | Tras D06 completa y B44, restituir la FK por agencia y comprobar permiso también al salir. |
| oferta.version_comercial | Se conserva sin originar eventos de aviso. | Revisar disparadores antes de habilitar RN33. |
| actividad | Se conserva, sin endpoints del panel. No duplicar montos ni teléfonos. | Verificar históricos, intervalos, permisos y actividad de prueba antes de E08. |
| trabajo.tipo | Sólo preparar_copia. El consumidor no procesa tareas futuras. | Activar productores y consumidores compatibles por versión y después de pruebas específicas. |
| archivo.tipo | Sólo image/jpeg e image/png. | Video requiere D09 y PR15. |
| Nueve tablas diferidas | No asumir que no existen en una base previa. | Antes de habilitar, revisar datos existentes, claves compuestas, roles y reversión en un entorno aislado. |

## Verificación de recuperación

B54 ensaya SQL y versiones de objetos. B94 agrega manifiesto de políticas, trabajos e integridad por agencia. Registrar punto recuperado, duración, faltantes, comprobación del acceso y autorización de reapertura. D08 debe fijar límites propios. La caída de un nodo o un sitio completo pertenece a la salida distribuida y no queda demostrada por el piloto.

## Medidas y evidencia fuera del sistema

Las columnas de medida conservan la posibilidad de valores nulos para borradores. Aplicar la exigencia por tipo al validar la revisión, sin convertir todas las superficies en obligatorias en la tabla. La confirmación comercial se coteja en el proceso de revisión con evidencia de la fuente. La fracción usa ubicacion.fraccion_confirmada. El terreno no sustituye a la cubierta. Sin fotos y con autorización textual, no inventar un archivo ni una portada.

Sólo el cierre con reserva consume una reserva previa. Para el directo, cierre.reserva_id queda nulo. En S1 no se crea una columna de comprobante. Custodia de casos, firmas, plazos, ofertas de pago y evidencias por canal se llevan fuera de la base del piloto.
