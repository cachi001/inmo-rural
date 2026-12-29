# Tasks

## 1. Antes de programar

- [x] 1.1 Aprobar propuesta y maquetas
- [x] 1.2 Comprobar que C-09, C-10, C-12 y C-14 estén unidas a `develop` y actualizar la rama

## 2. Contrato y dependencia

- [x] 2.1 Sumar los campos opcionales de `Ficha` en un pull request propio y regenerar el cliente; verificar con las pruebas de contrato
- [x] 2.2 Agregar la biblioteca del QR en un pull request propio; verificar licencia, mantenimiento y controles
- [x] 2.3 Aprobar las maquetas con «Destacados»

## 3. Base y API

- [x] 3.1 Crear `ficha_publica_completa` con una migración; verificar subida, bajada, permisos y que no salga ninguna otra columna
- [x] 3.2 Completar E04_02; verificar disponible, reservada, vendida y alquilada, y el aislamiento con dos inmobiliarias, incluida una suspendida

## 4. Web

- [x] 4.1 Completar la ficha con marca, características y «Consultar»; verificar con y sin datos opcionales, y los formatos de teléfono
- [x] 4.2 Sumar la zona en el mapa; verificar que no salga el punto privado y que la ficha sirva con el mapa caído
- [x] 4.3 Crear la página del QR; verificar que el código se lea, que no aparezca si no está disponible y el 503 sin servicio
- [x] 4.4 Sumar los estilos de impresión; verificar una hoja A4 y los avisos
- [x] 4.5 Agregar `noindex` a todas las páginas públicas de una oferta; verificar cada estado

## 5. Integración

- [x] 5.1 Probar el mismo QR después de reservar, liberar, vender y volver a ofrecer
- [x] 5.2 Comparar cada pantalla con su [maqueta](mockups/README.md) en teléfono y escritorio y registrar el resultado
- [x] 5.3 Correr `controles.sh` e `integral.sh` (la integral, en GitHub sobre `ef5d3b2`)
- [x] 5.4 Completar el traspaso con tiempo y tokens, y avisar a C-11b, C-18a y C-19a (el consumo de la construcción queda pendiente de recuperar)
