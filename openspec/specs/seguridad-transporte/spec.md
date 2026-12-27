# seguridad-transporte Specification

## Purpose

Proteger la comunicación entre las personas y la plataforma frente a interceptación, contenido inyectado y llamadas desde sitios ajenos.

## Requirements

### Requirement: HTTPS obligatorio
La entrada MUST atender por HTTPS, redirigir los pedidos HTTP y enviar HSTS.

#### Scenario: Pedido sin cifrar
- **WHEN** se abre la dirección HTTP
- **THEN** la respuesta redirige a la misma ruta por HTTPS

#### Scenario: Pedido cifrado
- **WHEN** se abre la dirección HTTPS
- **THEN** la respuesta incluye HSTS limitado al nombre del proyecto, sin afectar otros sitios locales

### Requirement: Orígenes cerrados
La API MUST aceptar llamadas de navegador solo desde orígenes declarados.

#### Scenario: Origen ajeno
- **WHEN** un navegador consulta desde un origen no declarado
- **THEN** la respuesta no incluye autorización para ese origen

### Requirement: Cabeceras de protección
Las páginas MUST enviar una política de contenido que impida scripts no autorizados y la carga dentro de sitios ajenos.

#### Scenario: Página inicial
- **WHEN** se abre la página inicial
- **THEN** incluye la política de contenido, sin permitir scripts en línea sin autorización
- **AND** funciona sin violaciones de esa política en la consola
