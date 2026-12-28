## MODIFIED Requirements

### Requirement: Separación de lo publicado
Las imágenes que se despliegan MUST NOT incluir los datos sintéticos.

#### Scenario: Revisión de las imágenes
- **WHEN** se buscan los datos en las imágenes de web, API y trabajador
- **THEN** no aparecen

#### Scenario: Rutas de muestra
- **WHEN** se piden `/ensayo/lote` y `/ensayo/muestra` con la base en marcha y con la base caída
- **THEN** responden 404 en los dos casos
