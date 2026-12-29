## 1. Aceptación
- [x] 1.1 Pruebas de aceptación con dos agencias y PostgreSQL real (`apps/api/pruebas/db/test_respuesta.py`, commit `229f352`), aprobadas antes de construir

## 2. Base y API
- [x] 2.1 Migración 0010: tabla `preparacion` con seguridad por fila y función `ficha_publica`; ida y vuelta probada
- [x] 2.2 Texto de la respuesta (`respuesta/texto.py`), con pruebas sin base
- [x] 2.3 E04_02 ficha pública (`publico/`)
- [x] 2.4 E04_04, E04_05 y E04_06 (`respuesta/`), con vigencia calculada al leer
- [x] 2.5 Pruebas que fijaban la migración anterior, a la 0010

## 3. Web
- [x] 3.1 Ficha pública mínima en `/<agencia>/<referencia>` (`publico/`)
- [x] 3.2 «Responder consultas» (`respuesta/`) y entrada en el menú del panel
- [x] 3.3 Pruebas de formato, lectura de la ficha y manejo del 409 al copiar

- [x] 3.4 Correcciones de la revisión del PR 30: operación y estado en el texto, `INMORURAL_SITIO` en Compose, grupo de lectura pública, aviso en español para la ficha que no se muestra, y pantalla «Responder consultas» (propiedad que dejó de ofrecerse, 409 al preparar y copia dentro del toque)

## 4. Verificación y cierre
- [x] 4.1 Aceptación 17/17, integración completa, Ruff, mypy y controles web
- [x] 4.2 Recorrido en el navegador (C11 y C12) con sesión de Clerk, en la demo
- [x] 4.3 Traspaso `knowledge-base/entrega/C-09.md` y zona en `CHANGES.md`
- [ ] 4.4 Consumo de tokens en el traspaso (lo completa el orquestador)
