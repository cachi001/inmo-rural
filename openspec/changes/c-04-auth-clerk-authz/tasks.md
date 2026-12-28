# Tasks

Ninguna empieza sin la aprobación de la propuesta.

## 1. Pantallas
- [x] 1.1 Crear las maquetas de ingreso, elección de agencia y «sin acceso», y aprobarlas antes de la web

## 2. Claves
- [x] 2.1 Crear el script que carga las claves en sus volúmenes, y verificar que no quedan en imágenes ni registros
- [x] 2.2 Crear el comando que vincula un usuario de Clerk con una persona inventada

## 3. API
- [x] 3.1 Validar el token y verificar vencido, otra firma, otro emisor y otro origen
- [x] 3.2 Crear el control por agencia y acción, y verificar la matriz completa con dos agencias
- [x] 3.3 Dejar el control de segundo factor apagado por configuración y probarlo apagado y encendido
- [x] 3.4 Publicar `GET /api/v1/me` según el contrato y regenerar el cliente
- [x] 3.5 Verificar que una revocación rige en el pedido siguiente

## 4. Web
- [x] 4.1 Agregar el ingreso y la sesión, con la política de contenido por tipo de ruta
- [x] 4.2 Crear la elección de agencia y «sin acceso», según las maquetas

## 5. Integración
- [x] 5.1 Sumar ingreso y permisos a la prueba integral, con una clave de ensayo
- [x] 5.2 Ingresar de verdad con la instancia de desarrollo, sin segundo factor
- [x] 5.3 Documentar en `infra/README.md` cómo cargar las claves y vincular usuarios
- [x] 5.4 Anotar el segundo factor como TBD en `knowledge-base/03`, `09` y `10`
- [x] 5.5 Revisar el código antes de unir y escribir el traspaso
