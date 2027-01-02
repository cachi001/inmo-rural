# Verificación visual · UX-01

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

[Maquetas originales](https://cortezalberto.github.io/inmorural-maquetas/carga/datos/index.html) · [Flujo y decisiones](../../design.md)

El 31/12/2026 se comparó la revisión 1 sobre el sistema 7 con los componentes reales Marco, Editor y Cartera. Se cargaron con la tipografía Figtree y los estilos de la aplicación en un servidor local aislado, con identidad y ofertas de prueba y sustitutos de las acciones y el enrutador. Se usó Playwright MCP y se repitieron las capturas completas con Chrome sin la barra vertical de Windows, que recortaba 15 píxeles. Se inspeccionaron las seis imágenes finales. El servidor quedó detenido.

| Pantalla | Escritorio 1440 × 900 | Celular 390 × 844 | Reproducción |
|---|---|---|---|
| Alta | Comprobado | Comprobado | Propiedades → Nueva propiedad |
| Datos | Comprobado | Comprobado | CA-014, Campo, Venta → Crear borrador y seguir. Completar nombre, paraje, 36,1 ha y USD 2.500 por hectárea |
| Borradores | Comprobado | Comprobado | Dejar el precio pendiente → Guardar y salir. Buscar CA-014 |

## Diferencias

| Prioridad | Dónde | Maqueta | Componente observado |
|---|---|---|---|
| Menor | Todas, ambos tamaños | Cabecera del prototipo | Navegación existente del panel y perfil de prueba. El menú pasa arriba en móvil |
| Menor | Datos, ambos | Hora de sesión y estados de ejemplo | La hora solo aparece después de una confirmación local de guardado. El enlace de permiso lleva a Revisión sin inferir su estado |
| Menor | Propiedades, ambos | Ficha única con una foto de ejemplo | Lista con filtros, pendientes de datos comerciales, Continuar y el ícono del panel. El resumen disponible no trae portada. En móvil se conserva Nueva propiedad al pie |

No se observaron bloqueos en los flujos simulados. La comprobación adicional de anchos 320, 390, 768, 1024, 1200 y 1440 no detectó desbordamiento horizontal de página. No hubo errores de consola ni solicitudes fallidas en la última ejecución aislada.

## Pruebas funcionales

Se comprobó el foco del primer error, creación mínima, loteo vacío, loteo nuevo y número, cambio de lote a casa, fallo de red simulado y reintento con las mismas claves, confirmación o cancelación al cambiar unidad, precio a consultar, edición incompleta, cambios pendientes en pasos, Atrás y menú, conflicto de versiones y enlaces por referencia. El recorrido en la demostración local comprobó crear, salir, retomar y avanzar hasta el límite de Ubicación.

Sin verificar en esta etapa quedan la escritura autenticada en la API, la recarga desde una base real, las interrupciones entre escrituras, la navegación histórica nativa del navegador, usuarios reales, dispositivos físicos y las pantallas posteriores. Tampoco se validó la gestión de imágenes ni se alteraron permisos o reglas de publicación.
