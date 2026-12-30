# Infraestructura y operación

## Infraestructura

### Alojamiento
Un VPS. **(TBD)** proveedor: si es Hostinger, se propone empezar con KVM 4 (16 GB) y medir el consumo.

```mermaid
flowchart LR
  I["Internet"] --> N["NGINX"]
  subgraph VPS["VPS con Docker Compose"]
    N --> W["web"]
    N --> A["api"]
    T["worker"]
    D[("PostgreSQL")]
    A --> D
    T --> D
    O["telemetría"]
  end
  D -->|"archivo continuo cifrado"| R["Almacenamiento externo"]
  A --> F["Fotos privadas externas"]
  T --> F
```

En el servidor se usa EasyPanel, con un servicio por aplicación para ver el estado de cada una; Compose queda para la PC y las pruebas (`m1`, 2026-12-30; [guía](../infra/easypanel.md)). Paneles, alertas y respaldos todavía no están resueltos ahí.

### Respaldos
Las copias semanales que incluye el proveedor **no cumplen** la pérdida máxima de 15 minutos. Se necesita archivado continuo de la base fuera del servidor, copia base periódica, cifrado y restauración probada. **(TBD)** herramienta y proveedor de almacenamiento.

### Propuestas, sin aprobar
- Entorno de ensayo separado del piloto.
- Integración y despliegue con GitHub Actions, imágenes fijadas por resumen.
- Fotos y respaldos en un almacenamiento compatible con S3 fuera del VPS.
- Medir la memoria de la telemetría completa antes de elegir el plan.

## Límites de recuperación

| Medida | Límite |
|---|---|
| Pérdida de datos | 15 minutos |
| De la detección al paso a manual | 30 minutos |
| De la detección a la recuperación integral | 4 horas, en horario de atención |

Aceptados por `m1` el 2026-12-30 en [D08](09_decisiones_y_supuestos.md#d08-pérdida-y-caída-aceptables). Falta medirlos en el servidor definitivo (B54, B94).

## Operación e incidentes

### Cuándo se detiene el piloto
Cruce entre agencias, dato privado expuesto, precio incorrecto u oferta retirada difundida (RN47).

### Secuencia ante una falla
1. Detectar y anotar la hora.
2. Si no se recupera enseguida, pasar al procedimiento manual antes de los 30 minutos.
3. Restaurar base, fotos, permisos y cola juntos, en menos de 4 horas en horario de atención.
4. Conciliar bajas y resultados inciertos antes de reabrir. Nada revocado vuelve a publicarse. Pasos en [recuperación total](../infra/recuperacion/README.md).

### Manual
[Guía de canales y vuelta a la planilla](../docs/operacion/canales.md), con sus dos planillas. Los canales y sus bajas están en la pantalla «Canales» (C-24a). El retorno se ensaya en C-24b (B60b, AC3).

### Alertas y tableros
Según la [propuesta de observabilidad](../Definitiva/11-Propuesta-observabilidad.md), sin Sentry.

### Pendiente
En el piloto no se reciben avisos; más adelante van a ser por Sentry, decidido el 30 de diciembre de 2026. **(TBD):** horario de atención, guardia, suplente, procedimiento ante incidente de seguridad (S12).

## Dominio y certificados

Un dominio propio, con certificado TLS de renovación automática en NGINX. **(TBD):** nombre, titular y costo.

## Costo mensual estimado

Precios consultados el 26 de diciembre de 2026, en USD, sin impuestos.

| Concepto | Al inicio | Al renovar | Fuente |
|---|---|---|---|
| VPS KVM 4, pagando 24 meses por adelantado | 12,99 | 28,99 | [Hostinger](https://www.hostinger.com/vps-hosting) |
| Clerk Pro (20 con pago anual) | 25 | 25 | [Clerk](https://clerk.com/pricing) |
| Fotos en Garage, en el mismo servidor | 0 | 0 | [Garage](https://garagehq.deuxfleurs.fr/) |
| Respaldos en Cloudflare R2, hasta 10 GB | 0 | 0 | [R2](https://developers.cloudflare.com/r2/pricing/) |
| Mapas en el piloto | 0 | 0 | Argenmap |
| **Total** | **37,99** | **53,99** | |

Con MapTiler Flex se suman 30. Falta el dominio. Queda por debajo de los USD 124 mensuales de S6. El segundo factor exige Clerk Pro. Las fotos quedan en Garage, en el mismo servidor, decidido el 30 de diciembre de 2026: ocupan su disco y necesitan una copia afuera. R2 como destino de los respaldos es una propuesta, sin aprobar.

## Objetivos de velocidad y carga

**Provisorios**, para completar la [ficha D02](../Definitiva/anexos/ficha-carga-D02.csv) y medir en B91–B93.

| Medida | Objetivo |
|---|---|
| Lecturas de la API, percentil 95 | hasta 800 ms |
| Escrituras de la API, percentil 95 | hasta 1,5 s |
| Ficha pública visible en un teléfono con 4G | hasta 3 s |
| Carga de ensayo | 2 agencias y 20 usuarios simultáneos |
| Errores bajo esa carga | menos del 1 % |
