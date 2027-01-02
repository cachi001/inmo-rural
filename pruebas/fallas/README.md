# Fallas parciales

> **Revisión del 02/01/2027.** Este guion se interpreta dentro del entorno de ensayo. La evidencia de las ramas P20 se separa de las pruebas de interrupción en réplica. [Ver P24](../../docs/actualizacion/produccion.md).

Qué sigue andando cuando se corta una parte, y cuándo se pasa a la planilla.

## Regla

Anotá la hora al detectar la falla. **Si no se recupera enseguida, pasá al procedimiento manual antes de los 30 minutos** contados desde ese momento. Los pasos están en la guía de canales, [«Si el sistema no anda»](../../docs/operacion/canales.md#si-el-sistema-no-anda), y se anota en el [registro manual](../../docs/operacion/registro-manual.csv).

## Por corte

| Corte | Cómo se detecta | Qué sigue andando | Qué no | Cuándo pasar a manual | Cómo volver |
|---|---|---|---|---|---|
| API o base | Aviso `ApiNoDisponible` | La web responde y dice que en este momento no puede | Catálogo, ficha, panel y bajas | Si a los 15 minutos no volvió | [ApiNoDisponible](../../infra/alertas/README.md#apinodisponible); conciliar las bajas hechas a mano antes de reabrir |
| Web | Aviso `WebNoDisponible` | La API | El sitio entero | Si a los 15 minutos no volvió | [WebNoDisponible](../../infra/alertas/README.md#webnodisponible) |
| Respuesta de una escritura | Lo ve la persona: no sabe si se guardó | Todo | Saberlo sin consultar | Nunca por sí solo | La pantalla consulta por la clave antes de repetir. Repetir con la misma clave no duplica |
| Recolector | Aviso `SinTelemetria` | Todo el sitio | **Las demás alertas** | No hace falta | [SinTelemetria](../../infra/alertas/README.md#sintelemetria) |
| Ingreso (Clerk) | **A mano**: alguien no puede entrar | Catálogo, fichas y las sesiones abiertas mientras duren | Entrar, y seguir pasada la vigencia de la sesión | Si hay una baja que hacer y nadie con sesión abierta | Probar de nuevo; no hay nada que conciliar |
| Mapa (Argenmap) | **A mano**: el mapa dice «no está disponible» | Lista, fichas, filtros y bajas | El dibujo del mapa | No hace falta | Vuelve solo, o «Probar de nuevo» |
| Lugar agotado | Avisos `BajaSinCupo` o `MuchosRechazosPorCupo` | Las otras inmobiliarias y los otros tipos de pedido | Lo que no entra recibe «probá de nuevo» | Si una baja no entra antes de los 30 minutos | [BajaSinCupo](../../infra/alertas/README.md#bajasincupo) |

Mapa e ingreso son de terceros y no tienen alerta: los detecta una persona.

## Cómo se ensaya

Arma un entorno propio con dos inmobiliarias inventadas, en los puertos 18080 y 18443, y lo borra al terminar. No toca el de desarrollo.

```bash
bash pruebas/fallas/ensayo.sh          # todo; o una parte: origen, cupos, api, escritura, telemetria, ingreso, mapa
bash pruebas/fallas/avisos.sh          # cuánto tarda cada aviso, con los plazos reales
```

La parte `mapa` corre en la máquina: necesita Node, Chrome y Playwright. Si Playwright no está instalado en el proyecto, indicá su carpeta en la variable `PLAYWRIGHT`.

Con `FALLAS_CONSERVAR=1` el entorno queda en pie; con `FALLAS_PROYECTO=<nombre>` se reutiliza.

## Cronometrar el paso a manual

Lo hace una persona. Una vez por el corte de la API:

1. Levantá el entorno: `FALLAS_CONSERVAR=1 FALLAS_PROYECTO=manual bash pruebas/fallas/ensayo.sh origen`.
2. Anotá la hora y cortá: `docker compose -p manual -f infra/compose.yml stop api`.
3. Cuando llegue el aviso (`docker compose -p manual -f infra/compose.yml logs -f avisos`), anotá la hora.
4. Abrí la planilla y cargá una baja inventada siguiendo los pasos. Anotá la hora al terminar.
5. Borrá el entorno: `docker compose -p manual -f infra/compose.yml down -v`.

El ensayo está bien si entre el paso 2 y el 4 pasan **menos de 30 minutos**.

## Resultados

Ver el [traspaso de C-22b](../../knowledge-base/entrega/C-22b.md).
