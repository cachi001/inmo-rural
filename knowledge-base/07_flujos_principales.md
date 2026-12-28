# Flujos principales

Los procesos P01–P15 y los estados están en [01 Funcional](../Definitiva/01-Funcional.md).

## Recorrido mínimo (M1)

```mermaid
flowchart LR
  A["Ingresar"] --> B["Cargar borrador"]
  B --> C{"¿Faltan datos?"}
  C -->|Sí| B
  C -->|No| D["R aprueba"]
  D --> E["Preparar respuesta"]
  E --> F{"¿Sigue vigente?"}
  F -->|No| E
  F -->|Sí| G["Copiar o compartir"]
```

## Alta de agencia
```mermaid
flowchart LR
  S["Solicitud pública"] --> P{"P la revisa"}
  P -->|Rechaza con motivo| X["Rechazada"]
  P -->|Aprueba| H["Habilitada, con su encargado"]
  M["Alta manual de P"] --> H
  H --> C["Contraseña temporal, vista una vez"]
  C --> K["Confirma su correo con un código"]
  K --> E["La persona elige la suya"]
  E --> Q["El encargado suma a su equipo"]
  Q --> C
```

- Quien da el alta ve la contraseña temporal una sola vez y se la pasa a la persona. No se envían invitaciones; en el primer ingreso llega un código para confirmar el correo.
- Vence a los siete días. Hasta cambiarla, la persona no puede hacer otra cosa.
- Quien ya tiene cuenta con ese correo verificado queda vinculado y entra con la contraseña que ya usa.

Cambios M11 y M12, ficha C-14. Reemplazan la invitación de `Definitiva`.

## Disponibilidad
R u O reservan. R libera con motivo o cierra. Reofertar crea otra referencia.

## Errores

| Situación | Respuesta |
|---|---|
| Dato inválido | 400, sin escribir |
| Sin permiso | 401 o 403 |
| Versión vieja | 409; recargar |
| Faltan datos para publicar | 422 |
| Dependencia imprescindible caída | 503, sin efecto; procedimiento manual |
| Se perdió la respuesta | Consultar el resultado antes de repetir |

**(TBD)** Comportamiento con señal débil: primero se mide (M3). Hoy sin conexión no se puede copiar.
