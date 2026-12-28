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
P aprueba la solicitud y la inmobiliaria queda con su encargado. El encargado suma a su equipo con contraseña temporal (M11 y M12).

**Envío del correo.** La API crea la invitación propia y pide a Clerk una [invitación de aplicación](https://clerk.com/docs/guides/users/inviting), que manda el correo y redirige a la pantalla de aceptación. Clerk solo entrega y autentica: el vínculo y el perfil los decide la API.

**(TBD):** cómo viaja el comprobante de un uso sin quedar expuesto, y alinear el vencimiento (Clerk vence al mes). Sin proveedor de correo aparte.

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
