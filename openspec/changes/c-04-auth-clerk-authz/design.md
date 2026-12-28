# Diseño

## Context

C-02 dejó `persona_por_identidad(emisor, sujeto)` y la lectura de los vínculos propios antes de elegir agencia. La web y la API comparten origen. D02 y D03 están aprobadas.

## Decisions

### 1. La API valida el token con la clave pública
Con la clave pública de la instancia, sin llamar a Clerk en cada pedido. Se comprueban firma RS256, `exp`, `nbf`, `iss` y `azp` contra los orígenes configurados (cubre S02). Se descartó el SDK de Clerk para Python: agrega una dependencia mayor para lo mismo.

### 2. El permiso sale de la base, en cada pedido
Se busca la persona por emisor y sujeto, y su vínculo en la agencia pedida. No se usan organizaciones ni roles de Clerk, ni se guardan permisos en el token o en caché. La matriz sale de `Definitiva/anexos/permisos.csv`.

### 3. Segundo factor: apagado
No se activa en Clerk ni se exige en la API. La API deja el control hecho y probado: mira `fva` en el token y, si la configuración lo exige, rechaza las acciones de responsable sin segundo factor. Si hacerlo obligatorio con datos reales es **TBD**: depende de decidir el pago del plan de Clerk. Emiliano, 2026-12-27.

### 4. Pantallas propias sobre Clerk
El ingreso usa formularios propios, iguales a la maqueta, con el flujo a medida de Clerk. Sus componentes prearmados no coincidían con el diseño, mostraban registro con Google y exigían `style-src 'unsafe-inline'`; con los propios no hace falta. Las rutas privadas solo suman la dirección de Clerk. La clave publicable llega en tiempo de ejecución. Pedido de Emiliano, 2026-12-27; reemplaza el uso de componentes de Clerk.

### 5. Claves
| Dato | Quién lo usa | ¿Secreto? |
|---|---|---|
| Clave publicable | Web | No |
| Clave secreta | Web | Sí |
| Clave pública de los tokens (PEM) y dirección del emisor | API | No |

Van fuera del proyecto, en `~/.inmorural/clerk/.env`, que solo lleva la clave publicable y la secreta. El script que las copia a los volúmenes deriva la dirección del emisor de la clave publicable y baja una vez la clave pública desde `<emisor>/.well-known/jwks.json`, así la API sigue sin llamar a Clerk en cada pedido.

### 6. Personas de ensayo
Un comando asigna el identificador de un usuario de Clerk (`user_...`) a una persona inventada. Los correos de prueba usan `+clerk_test`, que no envía nada.

### 7. Pruebas
Con PostgreSQL real y tokens firmados con una clave generada en la prueba, sin red. El ingreso real en el navegador se comprueba a mano con la instancia de desarrollo.

## Risks / Trade-offs
- **[Clerk caído]** → no se puede ingresar; las sesiones abiertas duran hasta vencer.
- **[`unsafe-inline` en estilos]** → limitado a rutas privadas; los scripts siguen con valor único por pedido.
- **[Sin segundo factor]** → con solo la contraseña de un responsable se pueden aprobar ofertas y ver contactos. Sin efecto con datos inventados; resolver antes de usar datos reales.

## UI Mockups
- Design system revision: 3; propuesta de revisión 4 (verde claro) pendiente, en `mockups/tokens-propuesta.css`
- Decision: yes (2026-12-27)
- Mockups: `mockups/`
- Preview: rendered (2026-12-27, `mockups/previews/`)
- Approval: approved (2026-12-27, by user) para las pantallas de ingreso: pidió construirlas como la maqueta
- Logo y verde de la maqueta aplicados en la web; `design-system/tokens.css` queda pendiente de actualizar

## Open Questions
1. ¿Segundo factor obligatorio con datos reales? **TBD**.

Resueltas al aprobar la propuesta (Emiliano, 2026-12-27): componentes de Clerk con el permiso de estilos en rutas privadas, `PyJWT`, y Plataforma en C-14.

## Visor 3D de terrenos (fuera del alcance de C-04)
Emiliano lo da por definido (2026-12-27); no está en la base de conocimiento ni en el roadmap. Antes de construirlo falta:
1. Ficha propia en el roadmap.
2. Proveedor de imagen satelital: la maqueta usa Esri; lo aprobado es Argenmap.
3. Qué ve el visitante: el contorno sobre la imagen revela la ubicación exacta, y hay una regla de no mostrar el punto privado.
