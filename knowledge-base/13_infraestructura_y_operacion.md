# Infraestructura y operación

## Qué se pudo comprobar

Hay un antecedente documentado del 30/12/2026 para EasyPanel en Hostinger. El ensayo de la candidata en GitHub registró 168 consultas correctas durante el cambio y la vuelta. La restauración tardó 29 segundos en el laboratorio. Se requiere otra comprobación con la instalación efectiva, acuse de guardia y conciliación de bajas.

El [sitio de maquetas](https://cortezalberto.github.io/inmorural-maquetas/) tiene una publicación independiente. Para validar continuidad del servicio, identificá las imágenes activas y el commit de la aplicación en el entorno bajo prueba.

[Estado y fuentes al 02/01/2027](../docs/actualizacion/estado.md) · [Comparar versiones](../docs/actualizacion/versiones.md)

## Infraestructura

### Alojamiento
Hostinger con EasyPanel figura en la [guía de instalación del servidor](../infra/easypanel.md). El dimensionamiento de 16 GB sigue siendo una hipótesis hasta verificar el plan y el consumo del entorno real.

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
Las copias semanales que incluye el proveedor **no cumplen** la pérdida máxima de 15 minutos. Se necesita archivado continuo de la base fuera del servidor, copia base periódica, cifrado y restauración probada. Los [ensayos de copia](../infra/respaldos/README.md) usan pgBackRest para la base y rclone para las fotos. Falta verificar el destino externo real.

### Propuestas, sin aprobar
- Entorno de ensayo separado del piloto.
- Automatización del despliegue con imágenes fijadas por resumen. Los [controles de integración](../docs/actualizacion/versiones.md) ya se ejecutan en GitHub Actions.
- Almacenamiento externo para las copias. La decisión del 30 de diciembre mantiene las fotos de servicio en Garage en el VPS.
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
El [receptor de alertas](../infra/alertas/README.md) se verificó en laboratorio. La propuesta de usar Sentry más adelante sigue separada del piloto. Falta acreditar entrega a personas, horario, guardia, suplente y procedimiento de incidentes. Ver [P16 y registro de acuses](../docs/actualizacion/soporte.md).

## Dominio y certificados

Un dominio propio, con certificado TLS de renovación automática en NGINX. **(TBD):** nombre, titular y costo.

## Costo mensual estimado en diciembre de 2026

Referencias históricas del 26 de diciembre de 2026, en USD, sin impuestos. Comprobar plan, capacidad y precios antes de tomar una decisión de compra.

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
