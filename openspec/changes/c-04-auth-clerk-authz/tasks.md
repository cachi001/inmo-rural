# Tasks

Ninguna empieza sin la aprobación de la propuesta.

## 1. Pantallas
- [ ] 1.1 Crear las maquetas de ingreso, elección de agencia y «sin acceso», y aprobarlas antes de la web

## 2. Claves
- [ ] 2.1 Crear el script que carga las claves en sus volúmenes, y verificar que no quedan en imágenes ni registros
- [ ] 2.2 Crear el comando que vincula un usuario de Clerk con una persona inventada

## 3. API
- [ ] 3.1 Validar el token y verificar vencido, otra firma, otro emisor y otro origen
- [ ] 3.2 Crear el control por agencia y acción, y verificar la matriz completa con dos agencias
- [ ] 3.3 Dejar el control de segundo factor apagado por configuración y probarlo apagado y encendido
- [ ] 3.4 Publicar `GET /api/v1/me` según el contrato y regenerar el cliente
- [ ] 3.5 Verificar que una revocación rige en el pedido siguiente

## 4. Web
- [ ] 4.1 Agregar el ingreso y la sesión, con la política de contenido por tipo de ruta
- [ ] 4.2 Crear la elección de agencia y «sin acceso», según las maquetas

## 5. Integración
- [ ] 5.1 Sumar ingreso y permisos a la prueba integral, con una clave de ensayo
- [ ] 5.2 Ingresar de verdad con la instancia de desarrollo, sin segundo factor
- [ ] 5.3 Documentar en `infra/README.md` cómo cargar las claves y vincular usuarios
- [ ] 5.4 Anotar el segundo factor como TBD en `knowledge-base/03`, `09` y `10`
- [ ] 5.5 Revisar el código antes de unir y escribir el traspaso
