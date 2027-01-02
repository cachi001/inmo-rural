# Design

> Registro de la etapa original. Consultá el [índice de UX-01](../../../knowledge-base/entrega/UX-01.md) para distinguir la versión integrada, los cambios en revisión y las tareas abiertas.

## Context

La ficha aprobada y el texto comercial deben coincidir. El flujo C-09 usa E04_04 para preparar y E04_06 para revalidar. ET_01 permite repetir una operación incierta con la clave original. El 31/12/2026 se repitió el control previo de T24 con una sola validación para dos toques, copia A completada con B elegida y diferencias en cuatro de cinco medidas.

## Goals / Non-Goals

Resolver P06 a P08 en la rama local. P01 a P05 separan versiones, laboratorio, autorizaciones y evidencias. No desplegar, modificar permisos, gestionar credenciales, contratar servicios ni contactar personas. No iniciar P09 ni contabilizar estas pruebas como uso humano.

## Decisions

- Ante un menú bloqueado, explicar que no se compartió y ofrecer copiar. Todo nuevo toque debe consultar E04_06. Si falta confirmación, impedir la salida y dar opción de reintentar. Sin texto reutilizable en el segundo toque.
- Mantener ocupada la selección hasta la resolución del menú o portapapeles, también en la ruta writeText. Cerrar el intento al recibir confirmación, independientemente del resultado del navegador. Confirmar la referencia que se usó.
- Formatear áreas decimales sin perder dígitos, usando la conversión de 10.000 m² por ha. Mantener los centavos del precio separados.
- Probar con dos agencias ficticias y servicios aislados en el laboratorio local. La falta de acceso a EasyPanel queda abierta en P01 y P02.

## Risks / Trade-offs

Algunos teléfonos bloquean el menú luego de una consulta. Se ofrece la copia validada. El portapapeles lo controla el dispositivo. No se puede retirar lo que ya entregó el sistema operativo. La prueba simula el menú y el portapapeles para no realizar envíos.

## UI Mockups

- Design system revision: 7
- Decision: yes (2026-12-31)
- Mockups: [revisión 1](https://cortezalberto.github.io/inmorural-maquetas/respuestas/index.html) y [capturas](mockups/README.md). Referencias de C-04, C-09 y pantalla actual.
- Approval: approved (2026-12-31, by user)
- Preview: rendered (2026-12-31, [celular](https://cortezalberto.github.io/inmorural-maquetas/respuestas/previews/resumen-390.png) y [computadora](https://cortezalberto.github.io/inmorural-maquetas/respuestas/previews/resumen-1440.png))
- Visual verify: differences (2026-12-31, [comparación y capturas](mockups/verify/README.md)). Diferencias menores del marco de navegación y los datos de ensayo. Ninguna bloquea la tarea.
