# manejo-secretos Specification

## Purpose

Evitar que una clave del proyecto termine en el repositorio, en una imagen o en un registro, y detectarlo a tiempo si ocurre.

## Requirements

### Requirement: Secretos fuera del código y las imágenes
Los secretos MUST entregarse al servicio al ejecutarse y MUST NOT quedar en el repositorio, las imágenes ni los registros.

#### Scenario: Revisión de imágenes
- **WHEN** se inspeccionan las capas y la configuración de las imágenes construidas
- **THEN** no contienen el valor de ningún secreto

#### Scenario: Secreto faltante
- **WHEN** un servicio arranca sin un secreto obligatorio
- **THEN** se detiene e informa el nombre del secreto, nunca su valor

### Requirement: Secretos propios de cada entorno
Cada entorno local MUST generar sus propios secretos al azar, sin valores por defecto compartidos.

#### Scenario: Dos instalaciones
- **WHEN** dos personas preparan el entorno
- **THEN** obtienen claves distintas

#### Scenario: Preparación repetida
- **WHEN** se repite la preparación con secretos existentes
- **THEN** se conservan los actuales

### Requirement: Escaneo en cada cambio
La integración MUST rechazar un cambio que contenga un secreto.

#### Scenario: Clave de prueba
- **WHEN** el escáner analiza un ejemplo con una clave ficticia
- **THEN** la detecta y termina con error
