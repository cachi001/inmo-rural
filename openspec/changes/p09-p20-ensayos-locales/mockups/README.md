# P09 | Créditos de las fotos de ejemplo | Revisión 1

## PR 69 · Revisión 1 de ubicación y precio

Approval: approved (2027-01-01, by user)

El equipo de carga necesita distinguir qué ubicación verá el visitante. Para ubicación exacta mostrar en solo lectura el punto público y la entrada únicamente cuando se habilitó la llegada. Distinguir el punto privado y explicar el permiso vigente. Para el precio por hectárea conservar la cifra unitaria y omitir el total que no llega al centavo, según RN32. Reutilizar el estado de precio pendiente. Sin cambios de permiso de acceso ni de publicación.

Abrir [la vista publicada](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/ubicacion-precio.html) a 390 × 844 y 1440 × 900. [Móvil](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/ubicacion-precio-390.png) y [escritorio](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/ubicacion-precio-1440.png). Mapa esquemático y datos ficticios, implementación con Mapa de Ubicación. Referencias en la revisión 7 del sistema, UX-02, EnRevision.tsx y Definitiva/02-Reglas-de-negocio.md.

## PR 69 · Revisión 2 del aviso de precio

Approval: approved (2027-01-01, by user)

El vendedor necesita reconocer que ya informó el área y el precio unitario cuando un total menor al centavo se omite por RN32. Comparar [la propuesta](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/precio.html) a [390 × 844](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/precio-390.png) y [1440 × 900](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/precio-1440.png). Se conservan los controles del panel, los tokens de revisión 7 y la ubicación de la revisión 1. La segunda lectura detectó el aviso erróneo al reensayar el componente.

[Resultados de la comprobación](verify/README.md#aviso-de-precio) en Chrome con datos ficticios. El ensayo incluyó el total inferior a un centavo, el importe de un centavo y la ausencia de superficie. Se probó además el cambio entre estas situaciones, el área justo por debajo del umbral, la mitad que redondea hacia arriba, una superficie de 36,1 ha y la ausencia del importe.

## Créditos de P09

Approval: approved (2026-12-31, by user)

[Comparación](https://cortezalberto.github.io/inmorural-maquetas/carga/detalles/previews/resumen.png) · Inicio [390](https://cortezalberto.github.io/inmorural-maquetas/creditos/previews/index-390.png) y [1440](https://cortezalberto.github.io/inmorural-maquetas/creditos/previews/index-1440.png) · Nosotros [390](https://cortezalberto.github.io/inmorural-maquetas/creditos/previews/nosotros-390.png) y [1440](https://cortezalberto.github.io/inmorural-maquetas/creditos/previews/nosotros-1440.png).

Se muestra el final de [Inicio](https://cortezalberto.github.io/inmorural-maquetas/creditos/index.html) y [Nosotros](https://cortezalberto.github.io/inmorural-maquetas/creditos/nosotros.html), con la página y el pie existentes como contexto. La novedad está en la franja de créditos anterior al pie. El nombre abre la fuente original y la licencia abre sus condiciones, sin enviar la página de origen. Se identifica la adaptación para web. El resto de los botones es ilustrativo.

Usar el sistema aprobado 7 y el [inventario](../../../../knowledge-base/entrega/P09-P20/fuentes.md). Abrir cada HTML localmente en 390 × 844 y 1440 × 900. Comprobar contraste, ajuste, orden y foco de los enlaces.

## Capturas de la propuesta

Las secciones anteriores incluyen enlaces a cada propuesta en ambos tamaños de pantalla. Para consultar las pruebas del panel, abrí el [registro de verificación](verify/README.md).

[Alcance de las capturas de créditos](previews/README.md).
