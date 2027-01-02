# Revisión final y envío a aprobación

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

31/12/2026 · Diseño 7 · [Revisión 1 aprobada](https://cortezalberto.github.io/inmorural-maquetas/carga/revision/index.html)

## Qué se comprobó

Se abrieron en Chrome los componentes del panel con su navegación visual y datos sintéticos. Las operaciones y el enrutamiento de Next se simularon en este ensayo de interfaz. La API se ejercitó por separado con PostgreSQL y PostGIS. Se inspeccionaron 11 estados en 390 × 844 y 1440 × 900. Las imágenes muestran el recorrido desplazable completo.

| Vista y reproducción | Resultado esperado | Observación en ambos tamaños | Diferencia |
|---|---|---|---|
| Faltantes móvil y escritorio. Omitir paraje y precio. | Enlaces para completar cada campo. | Se enfoca el campo correcto y se vuelve a Revisión al guardar. Fotos sin imágenes figura como opcional y completo. | Menor |
| Pedido móvil y escritorio. Completar datos como vendedor. | Pedir permiso, ver valores y portada. | Se distingue el trámite de la decisión posterior. Se conserva el menú del panel y se usa el icono de candado para el permiso. | Menor |
| Encargado móvil y escritorio. Abrir un pedido. | Registrar la autorización. | Abre el formulario real en el paso, con fecha y constancia obligatorias. Cancelar descarta la constancia. | Menor |
| Decisión móvil y escritorio. Enviar y abrir como encargado. | Aprobar o devolver. | La acción principal dice «Aprobar y publicar» y cambia para reservas y ofertas ocultas. La devolución exige un motivo. | Menor |
| Resultado móvil y escritorio. Aprobar una oferta visible. | Confirmar el resultado y volver a Propiedades. | También permite iniciar una edición. Siguen disponibles el detalle y el historial. | Menor |

En las cinco vistas se usa la navegación real del panel y se reúne el historial en una sección desplegable. No se encontraron diferencias mayores ni bloqueantes en las vistas cotejadas.

### Otros estados del recorrido

| Situación | Sí | Sí |
|---|---|---|
| Pedido vigente sin opción de duplicarlo | Abrir | Abrir |
| Bandeja del encargado con pedido y revisión | Abrir | Abrir |
| Registro de la decisión del propietario | Abrir | Abrir |
| Envío manual tras registrar el permiso | Abrir | Abrir |
| Devolución con motivo y corrección | Abrir | Abrir |
| Verificación no disponible con reintento | Abrir | Abrir |

## Interacciones y límites

- Se probaron el foco en nombre, paraje, superficie, precio y fracción, el regreso a revisión, los tres perfiles, la solicitud, la espera, el registro separado, la denegación, la aprobación, el motivo de devolución, el reintento y un conflicto. Sin errores de consola ni solicitudes fallidas durante las capturas y las pruebas de interacción.
- Sin desbordamiento horizontal en los 11 estados a 320, 390, 768, 1024 y 1440 px. La galería abrió las 22 imágenes.
- En la demostración local se verificaron el alta, la corrección del paraje y precio, el cambio de perfil, la bandeja, la autorización, el envío, la devolución, la corrección, el reenvío, la aprobación simulada y una denegación.
- No se probaron cuentas autenticadas reales, dispositivos físicos, la cartografía remota ni el almacenamiento real con el panel conectado a la API. Antes del piloto, repetir el ciclo en dos sesiones de prueba, editar y revocar una foto con una decisión abierta, comprobar el 409 y releer la versión vigente. Probar una reserva, una publicación oculta y una devolución de una ficha anterior sin permiso.
- Las capturas usan las [fotografías de prueba acreditadas en UX-02](../../../ux-02-ubicacion-fotos/mockups/verify/README.md).
