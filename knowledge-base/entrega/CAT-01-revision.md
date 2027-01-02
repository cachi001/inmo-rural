# CAT-01 · Guía de revisión del catálogo público

La rama `CAT-01-catalogo-publico` se basa en `develop` en `947162c`. El cambio se limita a la web pública, las pruebas y ocho variantes de imágenes. Conserva el contrato de la API, la autorización de las ofertas y la política de indexación del piloto.

## Qué revisar

1. En Inicio, seleccionar venta, el tipo y el rango de superficie. Comprobar los límites de 20 y 40 ha en campos, 80 y 150 m² cubiertos en casas y 500 y 1000 m² en lotes. Cada límite debe pertenecer a un solo tramo.
2. En `/propiedades`, quitar un filtro, cambiar entre lista y mapa, abrir una ficha y volver. Deben conservarse los otros filtros, el cursor y la oferta de origen. Probar dos agencias con la misma referencia.
3. Verificar el precio, el acceso a la consulta por teclado y la galería con cero, dos y muchas fotos. Retirar la oferta de prueba antes de confirmar la consulta. La web debe volver a consultar su estado y evitar la salida con datos anteriores. Usar contactos ficticios e interceptar las salidas.
4. Comprobar los estados sin resultados, servicio interrumpido, mapa no disponible y recuperación. Revisar el QR y el regreso del recorrido 3D. Confirmar que las atribuciones se pueden leer sin tapar el mapa.
5. Probar computadora, Android e iPhone, y ampliar el texto. Comparar la lectura del título en pantallas de 1500 a 2400 px, en particular 1920 × 1080. En los tres formatos de la foto el contraste mínimo del título debe ser de 3 a 1.

## Comandos desde la raíz

Utilizar Node 26 y pnpm 12.31.0. Para Vitest, dejar sin definir `INMORURAL_API_URL` y trabajar fuera de entornos de producción.

```sh
pnpm install --frozen-lockfile
pnpm --filter @inmorural/cliente controlar
pnpm --filter @inmorural/web tipos
pnpm --filter @inmorural/web estilo
pnpm --filter @inmorural/web exec vitest run --maxWorkers=1
pnpm --filter @inmorural/web build
```

## Alcance de la revisión

El trabajo se puede evaluar directamente contra `develop`. Los PR #69 y #70 no forman parte de la rama. Si cambia la base, actualizar la comparación y repetir las pruebas, con especial atención a los créditos fotográficos de Inicio y Nosotros y a los usos compartidos del mapa del panel.

Las fotos de muestra derivan de los [originales del piloto](../../apps/web/publico/fotos-portada.md). Los archivos AVIF y WebP son versiones redimensionadas y comprimidas para la web.

- Campo de [Horacio_Fernandez](https://commons.wikimedia.org/wiki/File:Caballos_en_un_campo_de_Tandil_._-_panoramio.jpg), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
- Casa de [ezarate](https://commons.wikimedia.org/wiki/File:CasadeCampo-AvdonBoscoyRuta74-Tandil-1.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Las variantes conservan la misma licencia.

**Observación de teclado.** WebKit en el perfil de iPhone 13 omitió los enlaces de los créditos al usar Tab y Mayús + Tab. También pasó en HTML mínimo. En el navegador de prueba, declarar `tabIndex={0}` explícitamente en los enlaces permitió recorrerlos en ambos sentidos con foco visible en el catálogo, la ficha y el recorrido. La rama conserva el comportamiento original. Los enlaces respondieron al toque.

**Antes de abrir el piloto al público**, comprobar los créditos visibles de estas fotos que aporta el PR #69 o reemplazarlas. Quedan pendientes el lector de pantalla, los teléfonos físicos, el teclado externo en iPhone, el QR en papel, la observación con compradores y la decisión de apertura. Verificar Esri con una cuenta autorizada solo si se habilita esa capa. La revisión técnica de la rama no autoriza un despliegue.
