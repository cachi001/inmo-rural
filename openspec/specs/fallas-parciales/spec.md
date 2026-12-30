# fallas-parciales Specification

## Purpose

Que ante la caída de una parte el resto siga, nada incierto se repita a ciegas y se pase a manual a tiempo.

## Requirements

### Requirement: Mapa caído
Sin el proveedor del mapa, el catálogo y la ficha MUST seguir mostrando las propiedades y sus datos.

#### Scenario: Proveedor cortado
- **WHEN** el navegador no llega al proveedor del mapa
- **THEN** la lista y las fichas se leen, y el catálogo avisa que el mapa no está

### Requirement: Ingreso caído
Sin el proveedor de identidad, lo público MUST seguir funcionando y lo que no se pueda comprobar MUST rechazarse sin efectos.

#### Scenario: Catálogo sin ingreso
- **WHEN** el proveedor de identidad no responde
- **THEN** el catálogo y las fichas responden

#### Scenario: Sesión todavía vigente
- **WHEN** una sesión no venció y el proveedor no responde
- **THEN** la API sigue atendiendo bajas y reservas de esa persona

#### Scenario: Sesión vencida
- **WHEN** la sesión venció y no se puede renovar
- **THEN** la API responde 401 y no cambia ningún dato

#### Scenario: Alta de usuario
- **WHEN** se intenta una operación que necesita al proveedor
- **THEN** responde 503 y no queda nada a medias

### Requirement: API caída
Con la API caída, la web MUST avisar que no está disponible, MUST NOT mostrar ofertas sin confirmar y MUST recuperarse sin reiniciarla.

#### Scenario: Catálogo y ficha
- **WHEN** la API está detenida
- **THEN** el catálogo y la ficha responden 503 con un aviso, sin datos de ofertas

#### Scenario: Vuelta
- **WHEN** la API vuelve
- **THEN** el catálogo y la ficha muestran los datos actuales

### Requirement: Resultado incierto de una escritura
Una escritura sin respuesta MUST poder consultarse por su clave antes de repetirse, y repetirla con la misma clave MUST NOT duplicar el efecto.

#### Scenario: Reserva guardada sin respuesta
- **WHEN** la API guarda una reserva y la respuesta se pierde
- **THEN** la consulta por la clave la informa confirmada, y repetirla no la duplica

#### Scenario: Pedido que no llegó
- **WHEN** el pedido se corta antes de llegar
- **THEN** la consulta no lo informa confirmado, y repetirlo con la misma clave lo aplica una vez

#### Scenario: Otra inmobiliaria
- **WHEN** una persona de B consulta la clave de A
- **THEN** no obtiene el resultado

### Requirement: Telemetría caída
La caída del recolector MUST NOT impedir una escritura ni su consulta por clave.

#### Scenario: Reserva sin recolector
- **WHEN** el recolector está detenido durante una reserva
- **THEN** la reserva se aplica una vez, se consulta por su clave y los registros no llevan datos personales

### Requirement: Respuesta preparada con cupos agotados
Con los cupos de una inmobiliaria agotados, las demás MUST poder preparar y copiar, y una baja MUST impedir copiar el texto anterior.

#### Scenario: Otra inmobiliaria responde
- **WHEN** A agota sus guardados
- **THEN** B prepara y copia una respuesta

#### Scenario: Baja y copia
- **WHEN** A, con sus guardados agotados, retira una oferta con una respuesta preparada
- **THEN** la baja se aplica y ese texto ya no se puede copiar

### Requirement: Paso a manual cronometrado
Cada corte MUST tener una guía con cómo se detecta, cuándo se pasa a manual y cómo se vuelve, y un ensayo que registre los tiempos.

#### Scenario: Corte con aviso
- **WHEN** se ensaya un corte que dispara una alerta, con los tiempos reales
- **THEN** quedan anotados el corte, el aviso y el paso a manual, comparados contra 30 minutos

#### Scenario: Corte sin aviso
- **WHEN** se ensaya un corte que ninguna alerta detecta
- **THEN** el resultado lo dice y la guía indica cómo detectarlo a mano
