# Tasks

Requisito previo: [maqueta](mockups/README.md) aprobada en `design.md`, sección UI Mockups.

## 1. Compatibilidad y estructura

- [x] 1.1 Probar juntas las versiones aprobadas en contenedores temporales y verificar que instalan, importan y compilan; ante un conflicto, frenar y consultar
- [x] 1.2 Crear el monorepo con uv y pnpm, y verificar que la instalación con bloqueo estricto termina bien y falla si el bloqueo no coincide
- [x] 1.3 Configurar Ruff, control de tipos de Python y TypeScript estricto sin `any`, y verificar que cada uno rechaza un ejemplo incorrecto

## 2. API

- [x] 2.1 Implementar el formato `Fallo` y verificar con pruebas 400, 404 y 500 sin detalles internos
- [x] 2.2 Implementar el registro automático de rutas y verificar con pruebas un módulo válido, uno defectuoso y una operación repetida
- [x] 2.3 Implementar las sondas y verificar con un PostGIS real los casos de base disponible, caída y recuperada
- [x] 2.4 Agregar la prueba de correspondencia con el contrato y los 176 casos, y verificar que rechaza una operación no declarada

## 3. Trabajador

- [x] 3.1 Crear el proceso con conexión a la base, control de estado y cierre ordenado, y verificar con pruebas que informa la base caída y termina al pedírselo

## 4. Cliente y web

- [x] 4.1 Generar el cliente desde el contrato y verificar que compila con TypeScript 6.0.3 y que un cliente alterado hace fallar el control
- [x] 4.2 Implementar el registro del menú y verificar con pruebas cero, una y varias entradas
- [x] 4.3 Implementar la página inicial según la maqueta aprobada y verificar con pruebas los estados disponible, caído, lento e inválido
- [x] 4.4 Emitir la CSP por pedido y verificar en el navegador que no hay violaciones en la consola

## 5. Infraestructura

- [x] 5.1 Crear las imágenes sin usuario root y con bases fijadas por resumen, y verificar que construyen y no contienen secretos
- [x] 5.2 Crear la preparación de claves y certificado, y verificar que genera claves distintas, conserva las existentes y no las deja en la carpeta del proyecto
- [x] 5.3 Crear el Compose con redes separadas y verificar que solo NGINX publica puertos y que la web no llega a la base
- [x] 5.4 Configurar NGINX y verificar redirección, HSTS, cabeceras y rechazo de un origen ajeno
- [x] 5.5 Escribir la guía de arranque, con el lugar de los datos sintéticos que agrega C-02, y verificarla paso a paso desde cero

## 6. Integración continua

- [x] 6.1 Crear los controles en paralelo con acciones fijadas por SHA y permisos mínimos, y verificar que un error de prueba deja el control en rojo
- [x] 6.2 Agregar Gitleaks y verificar que detecta una clave ficticia y aprueba el repositorio

## 7. Verificación integral

- [x] 7.1 Ejecutar en un proyecto de Compose temporal el arranque limpio, la persistencia, la API caída y la recuperación, y guardar el resultado
- [x] 7.2 Ensayar la reversión de la versión B a la A y verificar que el dato de prueba se conserva
- [x] 7.3 Comparar la página con la maqueta en 390x844 y 1440x900 y guardar las capturas en `mockups/verify/`
- [x] 7.4 Actualizar `knowledge-base/entrega/C-01.md` con la evidencia y verificar que cubre los seis datos del traspaso

## Workflow follow-up

- Abrir el pull request contra `develop` con autorización de la persona.
- Obtener la validación de D02 antes de cerrar la ficha.
- Archivar el cambio con la evidencia de tiempo y consumo.
