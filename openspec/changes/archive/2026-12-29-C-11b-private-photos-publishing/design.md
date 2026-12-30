# Diseño

## Context

C-11a dejó la tabla `archivo`, E07_01 a E07_05, la copia depurada que prepara el trabajador y el almacén privado (Garage). El borrador (E02_08) rechazaba cualquier `fotos` con 422, la vista previa (E02_11) y la ficha pública (E04_02) devolvían `imagenes: []`, y E04_03 no existía. La ficha pública se lee por funciones acotadas de la base (`ficha_publica_ubicada`, C-09 y C-10). Lo preparado para responder (C-09) caduca cuando cambia `version_comercial`.

## Goals / Non-Goals

**Goals:** `foto_revision`, las fotos del borrador con orden y portada, la vista previa, la ficha pública y E04_03, el corte por revocación y por baja, la pantalla de fotos y la ficha con galería.
**Non-Goals:** fotos en el mapa y la retención de los objetos revocados (D02).

## Decisions

### 1. Servir las fotos por la API, revalidando cada pedido (K02)

La ficha pública lista cada foto como `{SITIO}/api/v1/publico/{slug}/ofertas/{ref}/imagenes/{archivo}`. Cada pedido llega a la API, que en la misma transacción vuelve a leer la ficha (misma regla que E04_02: 404 si está oculta, en borrador o fuera de rango; 410 si está retirada; 404 si está reservada o cerrada) y después la foto con `imagen_publica`: agencia activa, oferta publicada y disponible, foto asociada a la revisión publicada y todavía autorizada. Solo entonces lee del almacén la copia (`archivo.copia`, nunca `clave`) y la responde con su tipo, `Cache-Control: no-store` y sin `Location`.

Descartadas:

- **URLs firmadas del almacén** (prefirmadas de S3). Una firma vale hasta que vence, sin importar lo que pase después: revocar una foto, ocultar o retirar la oferta no la anula. Para que el corte sea inmediato habría que dar plazos de segundos, y entonces cada visita a la ficha volvería a firmar todo. Además exponen el almacén a internet (hoy es interno, en la red `datos`), revelan la estructura de las claves (`<agencia>/<archivo>/...`) y obligan a una redirección, que E04_03 prohíbe.
- **Una CDN o caché compartida delante.** El contrato pide «no servir copias revocables por un CDN público»: una copia en caché seguiría saliendo después de la revocación.

El costo es que cada foto pasa por la API y por una consulta. Las fotos son copias ya depuradas y chicas, el cupo público tiene sus propias conexiones (`CONEXIONES_PUBLICAS`) y el navegador pide las de la galería en paralelo. Si la carga lo pide, se puede sumar una caché privada del navegador corta, nunca compartida, y medirla en C-22.

### 2. Qué fotos lleva cada revisión

- `fotos` en E02_08 es la lista completa y ordenada; la primera es la portada.
  - Con la lista, la revisión queda exactamente con esas fotos y en ese orden (se borran las asociaciones y se vuelven a crear).
  - Sin la lista, no cambian. Así el editor de datos, que no sabe de fotos, no las pierde al guardar.
  - Una revisión nueva (borrador sobre una publicada) sin la lista copia las de la anterior, igual que la ubicación. El relevo (E02_12 `reemplazar_borrador`) también las copia.
  - La lista vacía saca todas: una ficha textual autorizada se publica sin fotos (D04-07).
- Se valida en la API y también en la base:
  - Hasta 30 (RN14). Pasar de 30 da 422 `fotos`, no 400: es una regla del negocio, como las demás de las fotos, y no un error de forma. El modelo no fija el máximo para que el error sea el mismo.
  - Solo `autorizado`, nunca `listo` (C-11a). Pendiente, lista, revocada o fallida dan 422 `fotos`.
  - Solo de la misma oferta: la revisión de origen del archivo y la de destino tienen la misma `oferta_id`. Una foto de otra revisión de la oferta se reusa sin tocar la original (C03).
  - Una de otra agencia no se ve (seguridad por fila) y da el mismo 422.
  - El disparador `foto_revision_asociable` rechaza en la base cualquier inserción que no cumpla esto y que no vaya a un borrador.
- Una revisión enviada queda congelada: E02_08 da 409 como antes. El disparador `foto_revision_congelada` impide además borrar una asociación de una revisión que no sea borrador, salvo que la foto esté revocada.
- `contenido.fotos` se omite cuando no hay fotos, igual que los demás campos vacíos.

### 3. Revocar corta todo en la misma operación

En E07_05 `revocar`, después de pasar el archivo a `revocado` y en la misma transacción:

1. Se borran sus asociaciones en todas las revisiones, enviadas y aprobadas incluidas (la única excepción a «no cambia»).
2. Las que quedan en cada revisión suben un lugar: la siguiente pasa a ser la portada. La posición única es `DEFERRABLE INITIALLY IMMEDIATE`, así se comprueba al final de la orden y las posiciones se corren en una sola orden sin chocar.
3. La oferta sube `version`, y también `version_comercial` si la foto estaba en la revisión publicada. Eso caduca lo preparado para responder (C-09) sin tocar ese módulo (C07).

E04_03 también vuelve a comprobar que la foto siga autorizada, así que un enlace anterior deja de servir aunque alguien hubiera guardado la dirección (C06).

**Orden de los bloqueos.** Guardar el borrador toma la oferta y después lee los archivos. Revocar toma primero la oferta del archivo (por su revisión de origen) y después el archivo. Con el mismo orden no se traban, y como una foto solo puede estar en su propia oferta, uno espera al otro: una revocación no se puede colar entre la validación y la asociación.

### 4. Baja de la oferta

Ocultar, retirar o reservar no tocan las fotos: E04_03 y `imagenes_publicas` exigen `publicada` y `disponible`, así que cortan en el siguiente pedido (C08). Las acciones las construye C-13; acá se prueban cambiando la base, como en C-09.

### 5. La vista previa

E02_11 devuelve las fotos autorizadas de la revisión, en orden, con la dirección que tendrán al publicarse (la de E04_03). Hasta que se publique, esa dirección da 404: la previa muestra cómo se va a ver y no hace pública la foto.

### 6. La web

- La pantalla (`apps/web/fotos/Fotos.tsx`) recibe `archivos`, `fotos` y `encargada`, y opcionalmente el `destino` para guardar. Sin destino solo muestra y ordena, que es lo que fija la aceptación.
- Los botones Autorizar y Revocar solo aparecen con el perfil de encargado (N06), y piden la constancia del propietario antes de confirmar. Igual lo decide la API.
- Guardar el orden es una acción del servidor que relee la revisión de la API y manda el borrador con sus mismos datos y la lista nueva, con la versión que vio la persona: si alguien cambió algo, 409.
- Subir y ver las miniaturas pasan por dos rutas del panel (`/panel/<slug>/fotos` y `/panel/<slug>/fotos/<archivo>`) que llaman a la API con el token del servidor, que no sale al navegador. La carga exige el mismo origen, para que otra página no suba fotos con la sesión de quien la visita, y la entrada le admite 11 MB, como a la carga de la API.
- La ficha pública dibuja `imagenes` en orden, con la portada grande y un texto alternativo por foto. Las sirve la API del mismo sitio, así que la política de contenido no cambia.

### 7. Cambios al integrar con C-13 y C-18b

- **Una sola regla.** Las fotos se ven solo si `situacion_publica` da `visible`. Antes miraban visibilidad y disponibilidad, y una exacta con el permiso vencido seguía sirviendo sus fotos.
- **Portada del catálogo.** Sale de `portadas_publicas`, una consulta aparte por página. `catalogo_publico` no cambia, así su plan y sus tiempos son los de C-18b.
- **Cola propia para las imágenes.** El grupo público admitía 12 pedidos y una galería pide hasta 30: la mayoría de las veces sobraban 429. Las imágenes comparten las 2 conexiones públicas con una cola de 40, sin ocupar los lugares de la ficha y del catálogo.
- **El orden aprobado no cambia.** El disparador `foto_revision_sin_reordenar` solo deja subir un lugar, que es lo que hace una revocación.
- **Migración `0018`.** C-13 usó la `0016` y C-18b la `0017`.

## UI Mockups

- Design system revision: 1
- Decision: provided (maquetas aprobadas de C-04: pantalla `fotos/LA-014`, galería de la ficha y tarjeta del catálogo)
- Mockups: [C-04](../2026-12-27-c-04-auth-clerk-authz/mockups/index.html)
- Approval: approved (la de C-04)
- Visual verify: ver el traspaso

## Risks / Trade-offs

- **El contrato no filtra las fotos por oferta.** E07_02 lista las de toda la agencia y `Archivo` no dice de qué revisión salió. La pantalla muestra todas en «Cargadas y sin usar», y la API rechaza con 422 la de otra propiedad. Hace falta un filtro o el dato en el contrato (deuda para el integrador).
- **C-11a N08 choca con E04_03.** Esa aceptación exige que toda ruta con «archivo» empiece con `/api/v1/agencias/`, y la ruta pública del contrato es `/api/v1/publico/{slug}/ofertas/{referencia}/imagenes/{archivoId}`. Con esta ficha esa prueba falla. Hay que corregirla (por ejemplo, admitir E04_03, que solo sirve la copia); no se cambió acá.
- **Carga por la web.** Next.js lee el cuerpo en el `proxy` hasta 10 MB por defecto, el mismo límite de la API. Falta probarlo de punta a punta con una foto de 10 MB en la verificación integral.
- **Una foto por pedido.** Cada imagen pública es una consulta y una lectura del almacén. Hay que medirlo con la carga del piloto (C-22).
- **Fotos de una revisión rechazada.** La revisión nueva copia las de la anterior por número, como la ubicación: si la anterior fue rechazada, copia esas.
