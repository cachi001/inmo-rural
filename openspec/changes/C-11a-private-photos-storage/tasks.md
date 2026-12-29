## 1. Aceptación
- [x] 1.1 Pruebas de aceptación con dos agencias y PostgreSQL real (`apps/api/pruebas/db/test_fotos.py`, commit `819f5bf`), aprobadas antes de construir

## 2. Base, código común y API
- [x] 2.1 Dependencias Pillow y boto3, en un commit propio
- [x] 2.2 Migración 0012: tabla `archivo` con seguridad por fila, permisos por columna y revocado terminal; bajada probada
- [x] 2.3 Adaptador S3 (`inmorural_comun/almacen.py`) y depuración de imágenes (`inmorural_comun/imagenes.py`), con pruebas
- [x] 2.4 E07_01 a E07_05 (`inmorural_api/fotos/`), con `no-store`, idempotencia y 503 ante una base que no confirma
- [x] 2.5 Pruebas que fijaban la migración anterior, a la 0012

## 3. Trabajador
- [x] 3.1 `PrepararCopia` y `huerfanos` (`inmorural_worker/fotos/`)
- [x] 3.2 Registro en `TAREAS` con el almacén real, y `duracion_ms` en la telemetría

## 4. Infraestructura
- [x] 4.1 Servicio `almacen` (Garage) y `almacen-preparacion` en Compose, endurecidos, con claves en volúmenes
- [x] 4.2 Claves del almacén en `preparar-claves`, y el almacén en `entregar.sh`
- [x] 4.3 Límite de la entrada para la carga de fotos, con el 413 del contrato
- [x] 4.4 Chequeos del almacén y de las fotos en `infra/pruebas/integral.sh`
- [x] 4.5 Sección del almacén en `infra/README.md` (K01)

## 5. Verificación y cierre
- [x] 5.1 Elección del almacén (K02) y tiempo medido (K03) en `design.md`
- [ ] 5.2 Aceptación 19/19 (N08 queda bloqueada por la forma de las rutas en FastAPI 0.168: ver el traspaso)
- [x] 5.3 Controles `python`, `web` y `secretos`
- [ ] 5.3b Verificación integral correcta (se corta en las pruebas por N08; sin N08 es correcta, ver el traspaso)
- [x] 5.4 Traspaso `knowledge-base/entrega/C-11a.md`
- [ ] 5.5 Consumo de tokens en el traspaso (lo completa el orquestador)
