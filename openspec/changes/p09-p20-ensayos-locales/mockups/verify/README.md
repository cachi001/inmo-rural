# P09 | Comprobación de créditos en la web compilada

> Registro de pruebas con datos ficticios. Las capturas de ejecución se conservan en el laboratorio. Las [maquetas](../README.md) muestran el diseño aprobado.

31/12/2026 · [Sistema 7](../../../../../design-system/README.md) · [Revisión 1 aprobada](../README.md) · [Propuesta](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/resumen.png) · Resultado

| Pantalla | Vista pequeña | Escritorio | Resultado observado |
|---|---|---|---|
| Inicio | 390 × 844 | 1440 × 900 | Campo y casa, cuatro enlaces en orden. En dos líneas de autoría en el celular y una en escritorio. |
| Nosotros | 390 × 844 | 1440 × 900 | Solo casa, dos enlaces. Sin referencia al campo. |

**Recorrido.** Abrir la página local, ir al pie y avanzar por los créditos con Tab. Medir el ancho, la distancia al pie y el alto de los enlaces. Revisar los destinos, la indicación de recorte, los saltos de línea, el foco y los pedidos de red. Las dos páginas muestran la franja antes del pie. Las áreas de los enlaces miden 45 px en celular y 33 px en escritorio. Las cuatro vistas conservan el ancho de pantalla, el orden de foco y los destinos de la maqueta.

**Diferencias.** Sin diferencias funcionales ni de disposición en la franja. Diferencia menor en el contexto de ambas páginas en ambos tamaños. La maqueta muestra un fragmento con fuente de respaldo. El sitio usa Figtree local y en las capturas se ve el final de la página completa. Cambia el corte vertical del contenido anterior.

**Entorno.** Se usó Chrome con Playwright y la versión compilada de Next.js en un entorno aislado. Se simularon respuestas de salud correcta y catálogo vacío. Una petición de un componente externo al sitio quedó bloqueada durante el ensayo.

## Ubicación y precio

El ensayo del panel distinguió la ubicación privada del punto que verá el visitante. En la opción de ubicación exacta se comprobó el punto público de solo lectura y la entrada cuando la llegada está habilitada. Consultá la [propuesta de detalle](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/ubicacion-precio.html).

## Aviso de precio

Cuando el valor calculado es positivo pero inferior a un centavo, el panel explica el motivo y conserva el importe por hectárea. Con datos válidos el aviso desaparece. La [segunda revisión](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/precio.html) muestra los estados del aviso.
