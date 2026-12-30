# C-18c: una inmobiliaria saturada no frena las bajas

## Why

La API separa lo público, las lecturas y los guardados, pero no por inmobiliaria: una sola puede ocupar todos los lugares y dejar a las demás con 429. Una baja también queda rechazada, porque comprueba el permiso con las lecturas del panel y comparte las escrituras con todo lo demás. Además, cada pedido en espera ocupa uno de los 40 hilos de la API: con la cola de fotos llena, hasta lo que no usa la base se demora.

Es el caso PR43 (B91): con las búsquedas de A agotadas, B consulta y A puede reservar o retirar. C-22b y C-22c prueban las fallas y la carga sobre estos cupos.

## What Changes

- **Cupo por inmobiliaria y tipo de pedido:** catálogo y ficha, fotos públicas, lecturas del panel, guardados y carga de fotos. Ninguna usa más de la mitad de los lugares de cada tipo, en curso y en espera. El exceso recibe 429 con `Retry-After`.
- **Capacidad propia para bajas, reservas, cierres y permiso de fotos** (E02_13, E05_02, E05_04 y E07_05), también para comprobar el permiso.
- **Las esperas dejan de ocupar hilos.** Se espera antes de tomar uno, con un plazo.
- **Cada tipo usa solo sus conexiones**, permiso incluido. El total por réplica sigue en 11.
- **Colas más largas**, porque esperar ya no cuesta un hilo: 20 visitas en el mismo instante dejan de recibir 429.
- **Límite grueso en NGINX** por dirección de origen, como pide B91.
- Un contador de rechazos por tipo de pedido, sin datos de la inmobiliaria.

## Capabilities

### New Capabilities

- `cupos-por-agencia`: cómo se reparte la atención entre inmobiliarias y qué queda reservado para las bajas.

### Modified Capabilities

- `capacidad-base`: las bajas y las reservas tienen conexiones propias, y las esperas no ocupan la capacidad de atención.

## Impact

- API: `apps/api/inmorural_api/limites/` (nuevo), `db/grupos.py`, `auth/dependencias.py` y la declaración del tipo de pedido en las rutas.
- Entrada: `infra/entrada/`. Telemetría: el contador nuevo en `infra/telemetria/`.
- Documentación: el presupuesto de conexiones en `infra/README.md`.
- Fuera de la zona de la ficha: `db/`, `auth/`, `infra/` y las rutas, porque el reparto cruza toda la API.
- Sin migración, sin cambios en el contrato ni en la web.
- Fuera de alcance: cupos por minuto, umbrales de alerta (C-22b), carga con trabajador detenido (C-22c) y límites del trabajador en segundo plano.
