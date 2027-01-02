# Verificación visual P04, P06 y P07

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

31/12/2026. [Revisión 1 aprobada](../README.md). Sistema compartido en revisión 7. Se montaron Marco y Responder con sus estilos y datos inventados en Chrome 159 de escritorio y WebKit 27.2 táctil. Se sustituyeron acciones del servidor, enrutamiento, cuenta y funciones del dispositivo. Se sirvió la compilación en memoria mediante Playwright, sin conexiones externas. En paralelo, la API se probó por separado con PostgreSQL.



| Estado verificado | WebKit 390 × 844 | Chrome 1440 × 900 |
|---|---|---|
| lista | Sí | Sí |
| espera | Sí | Sí |
| alternativa | Sí | Sí |
| copiando | Sí | Sí |
| copiada | Sí | Sí |
| cambio | Sí | Sí |
| reintento | Sí | Sí |
| error | Sí | Sí |
| compartida | Sí | Sí |

## Diferencias respecto de la maqueta

- **Menor, las nueve vistas en ambos tamaños.** La maqueta tiene un selector superior de demostración. El marco de la aplicación conserva la navegación, la cuenta y el enlace «Volver a Propiedades». La altura y la posición inicial de los controles varían. Para reproducirlo, abrir la misma vista en ambas columnas y contrastar con la maqueta.
- **Menor, vigencia y selección en ambos tamaños.** La maqueta usa hora fija y una propiedad. La prueba calcula el vencimiento, ofrece CA-014 y CA-015 y usa el selector nativo. WebKit aplica fondo gris al control. El estado deshabilitado se verificó mediante el control, además de la captura.
- Sin diferencias de gravedad mayor o bloqueante en los textos y acciones de respuesta. Sin desborde horizontal, excepciones de página, errores de consola ni solicitudes fallidas en la última ejecución. Las respuestas fallidas del transporte simulado se provocaron dentro de los casos.
- No se verificaron el inicio de sesión real, el menú ni el portapapeles nativos, una página desplegada, navegadores físicos o una sesión con participantes. La confirmación de compartir refleja el resultado de la acción del dispositivo. No acredita recepción por terceros.

Para repetir, usar [las instrucciones del ensayo](../../../../../knowledge-base/entrega/P01-P08/README.md).
