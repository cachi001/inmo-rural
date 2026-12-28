# datos-sinteticos Specification

## Purpose

Probar con ejemplos inventados sin que lleguen a un visitante ni se mezclen con datos reales.

## Requirements

### Requirement: Dos agencias de ensayo
El juego de datos MUST incluir dos agencias, los perfiles R, O y S, una persona con vínculo en ambas y una referencia repetida entre ellas.

#### Scenario: Carga repetida
- **WHEN** se carga el juego dos veces
- **THEN** los recuentos no cambian

#### Scenario: Datos inventados
- **WHEN** se revisa el juego
- **THEN** no contiene nombres, contactos ni inmuebles reales

### Requirement: Separación de lo publicado
Las imágenes que se despliegan MUST NOT incluir los datos sintéticos.

#### Scenario: Revisión de las imágenes
- **WHEN** se buscan los datos en las imágenes de web, API y trabajador
- **THEN** no aparecen

#### Scenario: Rutas de muestra
- **WHEN** se piden `/romero/lote` y `/romero/muestra` con la base en marcha y con la base caída
- **THEN** responden 404 en los dos casos

### Requirement: Carga solo en bases de ensayo
La carga MUST detenerse si la base contiene una agencia ajena al juego.

#### Scenario: Base con otros datos
- **WHEN** se intenta cargar en una base con otra agencia
- **THEN** no escribe nada y explica el motivo
