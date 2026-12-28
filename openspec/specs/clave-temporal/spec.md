# clave-temporal Specification

## Purpose

Dar el primer ingreso a una persona sin mandar correos, de modo que la contraseña que conoce quien da el alta deje de servir enseguida.

## Requirements

### Requirement: Contraseña mostrada una sola vez
El sistema MUST generar la contraseña temporal al azar y mostrarla solo en la respuesta del alta o de su reemplazo. MUST NOT guardarla, registrarla ni enviarla.

#### Scenario: Alta de una persona nueva
- **WHEN** se da de alta a alguien sin cuenta
- **THEN** quien lo hizo ve la contraseña una vez, con el aviso de que no se vuelve a mostrar

#### Scenario: Consulta posterior
- **WHEN** se vuelve a consultar a esa persona o se repite el pedido
- **THEN** la contraseña no aparece

#### Scenario: Revisión de registros
- **WHEN** se buscan la contraseña y el correo en registros, trazas y métricas después de un alta
- **THEN** no aparecen

### Requirement: Cambio obligatorio
Con una contraseña temporal pendiente, la persona MUST NOT poder hacer nada más que consultar su sesión y cambiarla.

#### Scenario: Pedido antes del cambio
- **WHEN** pide cualquier otra operación privada, incluso sin pasar por la web
- **THEN** responde 403

#### Scenario: Cambio
- **WHEN** elige una contraseña propia que cumple las reglas
- **THEN** la temporal deja de servir, se cierran sus otras sesiones y puede operar

#### Scenario: Recuperada antes del primer ingreso
- **WHEN** la persona elige una contraseña con «Olvidé mi contraseña» sin haber terminado su primer ingreso
- **THEN** esa contraseña vale como definitiva, aunque la temporal haya vencido, y no se le pide otra

#### Scenario: Salida a mitad del primer ingreso
- **WHEN** la persona todavía no eligió su contraseña y quiere irse
- **THEN** las pantallas del código y de la contraseña nueva le ofrecen cerrar la sesión

#### Scenario: Correo sin confirmar
- **WHEN** intenta elegir la contraseña sin haber confirmado su correo con el código que le llegó
- **THEN** responde 403, la temporal sigue siendo la vigente y la web le pide el código

#### Scenario: Sesión anterior a la contraseña vigente
- **WHEN** alguien que ingresó con una contraseña temporal ya reemplazada intenta elegir la definitiva
- **THEN** responde 401 y el cambio sigue pendiente

#### Scenario: Otra entrada en la cuenta
- **WHEN** la cuenta tiene otro correo, un dispositivo o un ingreso externo además de la contraseña
- **THEN** responde 422 y el cambio sigue pendiente

#### Scenario: Contraseña no admitida
- **WHEN** la nueva es corta, conocida por filtraciones o igual a la temporal
- **THEN** responde 422 y el cambio sigue pendiente

### Requirement: Vencimiento
Una contraseña temporal MUST vencer a los siete días de emitida.

#### Scenario: Ingreso después del vencimiento
- **WHEN** la persona entra con una contraseña temporal vencida
- **THEN** no puede cambiarla ni operar, y se le indica que pida otra

### Requirement: Reemplazo de la contraseña temporal
Un encargado SHALL poder generar otra contraseña temporal para alguien de su equipo, y la plataforma para el encargado inicial, solo si la emitió esa misma inmobiliaria y la persona todavía no la cambió.

#### Scenario: Contraseña perdida
- **WHEN** se pide un reemplazo para quien todavía no la cambió
- **THEN** la anterior deja de servir y se muestra una nueva, con siete días más

#### Scenario: Persona con contraseña propia
- **WHEN** se pide un reemplazo para quien ya eligió la suya
- **THEN** responde 409 y su contraseña no cambia

#### Scenario: Correo ya confirmado
- **WHEN** se pide un reemplazo para quien confirmó su correo y todavía no eligió la contraseña
- **THEN** responde 409, la anterior no cambia ni renueva su plazo y la persona la recupera por correo

#### Scenario: Emitida por otra inmobiliaria
- **WHEN** el pedido viene de una inmobiliaria distinta de la que dio el alta
- **THEN** responde 409 y no cambia nada
