## 1. Aceptación
- [x] 1.1 Pruebas de aceptación con dos agencias y PostgreSQL real (`apps/api/pruebas/db/test_publicar_fotos.py`) y de la web (`apps/web/pruebas/fotos.test.tsx`), commit `75fd751`, aprobadas antes de construir

## 2. Base y API
- [x] 2.1 Migración 0016 (hoy 0018): `foto_revision` con seguridad por fila, disparadores de asociación y congelamiento, y `imagenes_publicas` e `imagen_publica`; bajada probada
- [x] 2.2 Pruebas que fijaban la 0015, a la 0016 (`test_migraciones.py`, `test_modelo.py`, `test_altas.py`, `test_cola.py`)
- [x] 2.3 E02_08 con `fotos`: hasta 30, autorizadas, de la misma oferta; sin la lista se conservan o se copian
- [x] 2.4 E02_09 y E02_11 con las fotos en orden
- [x] 2.5 E04_02 con `imagenes` y E04_03 revalidado, `no-store` y sin redirección
- [x] 2.6 Revocar saca la foto de todas las revisiones, corre las posiciones y caduca lo preparado
- [x] 2.7 Relevo con fotos y orden consecutivo al aprobar
- [x] 2.8 Pruebas de apoyo de la base (`test_foto_revision.py`), vistas fallar con el código alterado

## 3. Web
- [x] 3.1 `apps/web/fotos/orden.ts` y la pantalla `Fotos.tsx`, con su página y la sección en los pasos y el detalle
- [x] 3.2 Rutas del panel para subir y ver la copia, y 11 MB en la entrada solo para la carga
- [x] 3.3 La ficha pública con galería

## 4. Verificación y cierre
- [x] 4.1 Aceptación de la API 17/17 y de la web 7/7
- [x] 4.2 Ruff, mypy, tipos y estilo de la web
- [x] 4.3 Verificación integral (`integral.sh`), la corre el orquestador
- [x] 4.4 Corregir C-11a N08, que choca con la ruta de E04_03 (decide el orquestador)
- [x] 4.5 Decisión K02 en `design.md`, pantalla K03 en `knowledge-base/12_pantallas_y_navegacion.md`
- [x] 4.6 Traspaso `knowledge-base/entrega/C-11b.md`, con la deuda para el integrador (K01)
- [x] 4.7 Consumo de tokens en el traspaso

## 5. Integración con develop
- [x] 5.1 Migración 0018, permiso de precisión en las fotos, cola de imágenes, portada del catálogo y orden aprobado, con sus pruebas
