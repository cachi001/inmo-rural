# Comparación con las maquetas · 2026-12-30

Aplicación completa en Docker, con la web compilada, la API y PostgreSQL reales, y datos inventados. Chromium, 390x844 y 1440x900. La sesión es una identidad de ensayo, fuera del repositorio: nada salió a Clerk.

**Las 14 pantallas coinciden**, sin desbordes ni errores de JavaScript.

## Diferencias menores

- «Volver a Propiedades» está arriba del título, como en las demás secciones.
- «Asignar responsable» reemplaza a «Asignar suplente»: también puede faltar el titular.
- «Todavía no hay canales cargados», porque lo lee también el vendedor.
- Al agregar un canal se avisa que solo cuenta desde ese momento.
- Al colaborador que abre la dirección se le dice que no tiene permiso.

## Lo que se probó en el navegador

- Dos personas confirman la misma baja: vale la primera y la otra ve su constancia.
- Se corta la conexión al confirmar: se reintenta con la misma clave.
- Se suspende a un suplente: el canal queda bloqueado y se le asigna otro.
- El vendedor reserva desde su pantalla y aparecen las bajas.

## Ensayo del circuito

En dos ventanas de tamaño teléfono, con una foto por propiedad. La carga, la aprobación, la reserva y el retiro se hicieron con pedidos a la API; el catálogo, la ficha y la respuesta, en pantalla.

| Paso | Campo | Casa | Lote | Campo de la otra inmobiliaria |
|---|---|---|---|---|
| Aparece en su catálogo y en el general, y en la ficha con foto | Sí | Sí | Sí | Sí |
| La respuesta coincide con el catálogo y se copia | Sí | Sí | Sí | Sí |
| Reservar desde el otro teléfono bloquea la copia | Sí | Sí | Sí | Sí |
| Reservada: sale de los catálogos y el enlace muestra solo el aviso | Sí | Sí | Sí | Sí |
| Queda una baja por canal | 2 | 2 | 2 | 0, sin canales |
| Al liberarla, el mismo enlace la vuelve a mostrar | Sí | Sí | Sí | Sí |
| Retirada: el enlace anterior no muestra datos y la foto da 410 | Sí | Sí | Sí | Sí |

Una inmobiliaria recibe 404 al pedir una propiedad de la otra.

## Sin probar

**Dos teléfonos reales**, que es lo que pide la ficha, una sesión real de Clerk y Safari.
