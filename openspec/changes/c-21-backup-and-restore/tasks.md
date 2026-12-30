# Tasks

## 1. Base

- [x] 1.1 Imagen de la base con pgBackRest y verificar que archiva y restaura con PostgreSQL 18
- [x] 1.2 Claves de cifrado y del destino en volúmenes propios, y verificar que ningún otro servicio las ve ni quedan en imágenes o registros
- [x] 1.3 Archivado continuo y copias programadas, y verificar que sin destino el entorno arranca igual

## 2. Fotos

- [x] 2.1 Copia incremental cifrada, y verificar que un borrado en origen no se propaga

## 3. Restauración

- [x] 3.1 Comando de restauración aislada a un momento, con sus comprobaciones
- [x] 3.2 Verificar que falla sin una foto, con otra clave y con una copia dañada

## 4. Medición y aviso

- [x] 4.1 Ensayo `infra/respaldos/ensayo.sh` que destruye el origen, mide pérdida y tiempo, y correrlo en CI (agregado; todavía no corrió en GitHub)
- [x] 4.2 Alerta de respaldo detenido con su prueba y su procedimiento

## 5. Cierre

- [x] 5.1 Procedimiento en `infra/respaldos/README.md` y traspaso `knowledge-base/entrega/C-21.md` con tiempo y consumo
