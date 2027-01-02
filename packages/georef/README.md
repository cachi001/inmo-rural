# Provincias y localidades

> **Revisión del 02/01/2027.** La localidad de referencia y la ubicación que se muestra en la ficha son datos distintos. Verificar por separado la autorización de precisión y de llegada en la [guía de carga](../../docs/actualizacion/carga.md).

Copia local de Georef que usan la web y la API. Nadie llama a Georef mientras la aplicación funciona.

- **Fuente:** Servicio Georef – [argentina.gob.ar/georef](https://www.argentina.gob.ar/georef), recursos `provincias` y `localidades` de `https://apis.datos.gob.ar/georef/api/v2.0`.
- **Fecha de la copia:** 2026-12-28.
- **Licencia:** [Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/deed.es), según las [condiciones de uso](https://www.argentina.gob.ar/georef/condiciones-de-uso-y-licencia). Pide citar la fuente como «Servicio Georef – argentina.gob.ar/georef» o con un enlace, y avisar si los datos se modificaron.
- **Contenido:** 24 provincias y 3923 localidades.

## Cambios sobre el original

- Solo quedan el identificador y el nombre.
- Si dos localidades de una provincia se llaman igual, el nombre lleva el departamento entre paréntesis.
- Se quitaron 105 entidades que repetían el nombre de la localidad que las contiene, como Merlo dentro de Merlo. Queda la localidad.

## Uso

- **Web:** `import { PROVINCIAS, localidadesDe } from "@inmorural/georef"`.
- **API:** `inmorural_api.agencias.ubicaciones.existe(provincia_id, localidad_id)`. El paquete instalado lleva su propia copia de `datos.json`, que se agrega al construirlo.

## Actualizar

```sh
node packages/georef/regenerar.mjs
```

El programa no escribe nada si los datos no cumplen lo esperado. Después, revisá el diff: una localidad que desaparece puede estar en uso. Cambiá también la fecha y las cantidades de este archivo.
