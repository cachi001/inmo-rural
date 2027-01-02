## Purpose

Permitir recuperar una respuesta perdida y continuar a Revisión sin repetir efectos.

## ADDED Requirements

### Requirement: Recepción privada
La API MUST devolver en la consulta de recepción únicamente una subida confirmada de la misma agencia, persona, clave y revisión, sin alterar el listado general ni escribir datos.

#### Scenario: Se pierde una respuesta tras el guardado
- **WHEN** la persona vuelve a consultar su intento
- **THEN** recibe el archivo confirmado, una sola vez, sin retransmitir la imagen ni exponer claves

#### Scenario: No hay coincidencia
- **WHEN** cambia la persona, agencia, clave o revisión
- **THEN** no se revela el archivo ni se asume que una imagen de la lista sea la solicitada

### Requirement: Reintentar sin duplicar
El panel MUST distinguir un rechazo de una respuesta incierta y mantener la clave al reintentar el mismo archivo.

#### Scenario: La red no vuelve
- **WHEN** no hay respuesta ni confirmación
- **THEN** queda disponible el reintento individual y no se informa un rechazo definitivo

### Requirement: Continuar sin repetir el guardado
El panel MUST esperar la confirmación de los cambios y permitir recuperar una apertura lenta sin volver a escribir.

#### Scenario: Revisión tarda
- **WHEN** se guardó el orden y tarda la transición
- **THEN** se informa la espera y se ofrece abrir la revisión por lectura

#### Scenario: Falló el guardado
- **WHEN** el servidor no confirma la selección
- **THEN** la persona permanece en Fotos, conserva el orden y puede reintentar

### Requirement: Ver las decisiones pendientes sin recargar la ficha
El panel MUST consultar automáticamente las decisiones pendientes de la ficha visible sin modificar la información ni sustituir la decisión de cada perfil.

#### Scenario: El encargado autoriza otra imagen mientras el vendedor elige fotos
- **WHEN** una foto lista recibe autorización en otra sesión y el vendedor mantiene Fotos abierta
- **THEN** puede agregarla sin recargar, conserva la selección y la portada locales y no se guarda nada por ese motivo

#### Scenario: Se resuelve el pedido de difusión
- **WHEN** el vendedor espera un permiso solicitado y el encargado registra su decisión
- **THEN** Revisión refleja la decisión sin recargar y solo ofrece enviar si se cumplen todos los requisitos
- **AND** el envío sigue requiriendo una acción explícita del vendedor

#### Scenario: Se interrumpe la consulta
- **WHEN** la pestaña está oculta, el equipo está sin conexión o se está guardando
- **THEN** se suspenden las nuevas consultas automáticas y se reanudan si la decisión sigue pendiente

### Requirement: Mantener el nombre local de cada foto
El panel MUST conservar en la pestaña de quien sube la foto el nombre original de cada archivo recibido al actualizar sus permisos, sin usarlo como prueba de identidad.

#### Scenario: El encargado autoriza las fotos en distinto momento
- **WHEN** se actualiza la galería del vendedor automáticamente o mediante el botón de actualización
- **THEN** cada miniatura recibida en esa pestaña mantiene el nombre del archivo correspondiente al elegir, ordenar y cambiar la portada

#### Scenario: Se sustituye un archivo rechazado o se recupera una subida
- **WHEN** se confirma la recepción de un archivo tras reemplazar el anterior o recuperarse de un corte
- **THEN** el nombre visible es el del archivo confirmado, asociado por el identificador que devolvió el servidor

#### Scenario: Otro perfil visualiza la ficha
- **WHEN** la persona que abre la ficha no subió esos archivos con esa membresía
- **THEN** conserva la identificación habitual sin revelar nombres locales de otro perfil

### Requirement: Recuperar el nombre privado después de salir de la ficha
El panel MUST recuperar el nombre original de las nuevas imágenes de quien las subió al recargar el documento y al volver a abrir la ficha desde Propiedades.

#### Scenario: Reapertura en una sesión nueva
- **WHEN** la misma membresía vuelve a abrir Fotos tras la autorización de otra persona
- **THEN** cada nombre corresponde al identificador recibido, con independencia del estado, la posición y la portada
- **AND** ni el navegador ni la URL conservan el nombre como medio de recuperación

#### Scenario: Archivo antiguo, otra membresía o archivo revocado
- **WHEN** no existe un nombre propio disponible para la imagen
- **THEN** se conserva el identificador corto y no se expone el nombre al público, a otras membresías ni en los registros

#### Scenario: Un reintento del mismo archivo propone otro nombre
- **WHEN** se repite una operación ya confirmada con la misma clave, revisión y contenido
- **THEN** permanece el nombre original del primer registro y no se duplica la foto

### Requirement: Reconocer el borrador y el estado de cada imagen

El panel MUST distinguir los borradores por referencia y separar la autorización de una imagen de su inclusión en la ficha.

#### Scenario: Dos borradores de igual tipo y operación
- **WHEN** se abre Propiedades con dos borradores sin nombre
- **THEN** el enlace principal de cada borrador comienza con su propia referencia, que no se repite en la línea del paraje, y Continuar abre la ficha correspondiente

#### Scenario: Fotos recibidas sin elegir
- **WHEN** hay imágenes recibidas y ninguna elegida
- **THEN** el panel explica que subir no equivale a agregar y que se puede revisar sin fotos
- **AND** la foto pendiente de permiso no permite agregarla hasta la autorización

#### Scenario: Selección y guardado
- **WHEN** se autoriza una foto, se elige y se guarda la ficha
- **THEN** se distingue cada estado hasta que la foto queda guardada y la portada persiste después de reabrir

### Requirement: Continuidad en pantallas de celular

El panel MUST facilitar la búsqueda y hacer visibles las acciones y el resultado de la carga en celulares.

#### Scenario: Filtro de borradores y búsqueda por referencia
- **WHEN** se busca una referencia que solo coincide con uno de dos borradores
- **THEN** se ve un resultado de dos, con el filtro de borradores entre los primeros y la búsqueda identificada sin truncar

#### Scenario: Elección de portada y envío
- **WHEN** la persona elige la portada y pasa a Revisión
- **THEN** puede ver el estado de guardado y la acción de avance sin perder el acceso a los últimos controles
- **AND** solo tras el envío confirmado se presenta la constancia en el área visible con foco, sin otra escritura ni publicación

#### Scenario: El encargado registra el permiso entre dos lecturas
- **WHEN** el permiso del borrador ya está registrado y las versiones leídas por el vendedor difieren
- **THEN** no se habilita el envío y se hace una lectura automática adicional
- **AND** si persiste la discrepancia se mantiene el reintento manual y no se repite ninguna escritura
