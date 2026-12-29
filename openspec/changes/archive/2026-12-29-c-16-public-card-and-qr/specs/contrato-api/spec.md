## ADDED Requirements

### Requirement: Datos de la ficha pública
El esquema `Ficha` SHALL admitir `whatsapp`, `correo`, `uso_actual`, `acceso`, `agua` y `mejoras`, todos opcionales, sin quitar ni cambiar los campos existentes.

#### Scenario: Cliente anterior
- **WHEN** un cliente que no conoce los campos nuevos lee una ficha
- **THEN** los campos que ya usaba conservan su nombre y su forma
