# Riesgos que se comprueban antes de aceptar una versión

> **Revisión del 02/01/2027.** Esta matriz describe la referencia integrada. Para el ensayo adicional AC1 del PR 69 y sus límites, consultá [versiones y pruebas](../../../docs/actualizacion/versiones.md).

Alcance acordado el 2026-12-30. Las pruebas están en `apps/api/pruebas/`, salvo las que empiezan con `web/` o `packages/`; `apps/api/pruebas/test_casos_de_aceptacion.py` controla que sigan existiendo.

## Una inmobiliaria no ve datos de otra

| Caso | Prueba |
|---|---|
| PR01 revocación con dos agencias | `db/test_permisos.py::la_revocacion_rige_en_el_pedido_siguiente` |
| PR20 política aislada | `db/test_aislamiento.py::sin_filtro_solo_ve_su_agencia`<br>`db/test_aislamiento.py::no_escribe_en_otra_agencia`<br>`db/test_aislamiento.py::toda_tabla_esta_protegida` |
| PR34 reutilización de conexión | `db/test_aislamiento.py::la_conexion_reutilizada_no_conserva_nada` |
| PR40 enlace puntual | `acceso/test_enlaces.py::retirar_en_una_no_toca_la_otra` |

## No se publica una ubicación ni una foto privada

| Caso | Prueba |
|---|---|
| PR08 acceso privado | `db/test_ubicacion.py::n01_los_puntos_privados_no_salen`<br>`db/test_ubicacion.py::a08_la_exacta_sin_permiso_vigente_no_se_publica` |
| PR23 dato privado | `db/test_ubicacion.py::n07_la_funcion_publica_no_puede_leer_lo_privado`<br>`db/test_recorrido.py::una_aproximada_no_manda_ninguna_coordenada_del_contorno` |
| PR36 original y copia | `db/test_fotos.py::c05_el_contenido_es_la_copia_y_nunca_el_original`<br>`db/test_fotos.py::n08_listo_no_difunde_y_el_original_no_sale` |
| AC8 archivos y revisión de origen | `db/test_fotos.py::n03_otra_agencia_no_sube_ni_ve`<br>`db/test_publicar_fotos.py::n05_la_imagen_publica_solo_sale_de_la_revision_publicada` |

## Una oferta o foto dada de baja no reaparece

| Caso | Prueba |
|---|---|
| PR04 retiro al editar | `db/test_visibilidad.py::aprobar_sobre_una_vencida_la_deja_oculta`<br>`acceso/test_enlaces.py::aprobar_una_oculta_no_abre_el_enlace` |
| PR10 reserva durante la respuesta | `db/test_respuesta.py::c05_oferta_cambiada_entre_preparar_y_copiar`<br>`db/test_respuesta.py::n07_una_oferta_oculta_despues_de_preparar_no_se_copia` |
| PR14 y PR29 foto revocada | `db/test_publicar_fotos.py::c06_revocar_saca_la_foto_de_todas_las_revisiones_y_del_enlace_viejo`<br>`db/test_foto_revision.py::revocar_y_guardar_a_la_vez_no_deja_la_revocada` |
| PR39 revocación durante el procesamiento | `db/test_fotos.py::c08_revocar_mientras_se_procesa_impide_confirmar` |
| PR46 restauración | `db/test_conciliacion.py::las_bajas_que_la_copia_no_tiene_no_vuelven`<br>`db/test_conciliacion.py::una_foto_revocada_no_vuelve_al_liberar_ni_al_mostrar`<br>`db/test_transicion.py::volver_de_la_planilla_no_reactiva_nada` |
| AC7 permiso y barrera | `db/test_visibilidad.py::proteger_no_se_deshace_mostrando` |
| AC9 visibilidad y cierre | `db/test_visibilidad.py::retirada_no_admite_nada`<br>`db/test_visibilidad.py::la_baja_no_reabre_una_retirada` |

## No hay dos reservas sobre lo mismo

| Caso | Prueba |
|---|---|
| PR05 dos reservas | `db/test_disponibilidad.py::dos_reservas_a_la_vez` |
| PR06 confirmación perdida | `db/test_disponibilidad.py::repetir_despues_de_otro_cambio_devuelve_lo_mismo`<br>`db/test_cola.py::repetir_la_intencion_no_duplica` |

## El precio no sale mal

| Caso | Prueba |
|---|---|
| H01 cierre multiplicado por cien | `web/cartera.test.ts::lee importes argentinos y rechaza los ambiguos`<br>`web/disponibilidad.test.tsx::lee el importe como se escribe acá y explica lo que no entiende`<br>`db/test_disponibilidad.py::importe_con_correcciones`<br>`db/test_disponibilidad.py::la_base_rechaza_importes_invalidos` |
| PR11 y H02 precio por hectárea | `db/test_catalogo.py::tope_por_hectarea_y_los_dos_juntos`<br>`db/test_catalogo.py::tope_total_exacto_y_sin_convertir`<br>`test_faltantes.py::el_total_redondea_mitad_hacia_arriba` |
| Precio en la ficha y la respuesta | `test_texto_respuesta.py::precio_total_y_a_consultar`<br>`web/respuesta.test.tsx::la ficha muestra precio total, por hectárea y superficie en hectáreas` |

Además, `pruebas/recuperacion/ensayo.sh` destruye el servidor, recupera y comprueba que lo dado de baja no vuelva.

## Fuera de esta aceptación

No condicionan la versión. La prueba indicada corre igual con las demás, pero no se revisó si cubre el caso entero.

| Caso | Prueba |
|---|---|
| PR02 último responsable | `db/test_equipo.py::no_se_quita_al_ultimo_encargado`<br>`db/test_equipo.py::dos_encargados_se_quitan_a_la_vez` |
| PR03 cambios sin publicar | `acceso/test_enlaces.py::un_cambio_rechazado_conserva_lo_publicado` |
| PR07 nueva oferta e historial | `db/test_disponibilidad.py::reofertar_una_vendida` |
| PR09 parcela sin validar | `db/test_lotes.py::un_lote_se_publica_solo_con_la_fraccion_confirmada` |
| PR21 mínimos y permisos | `db/test_revision.py::con_faltantes_no_hay_ficha_ni_transicion`<br>`test_faltantes.py::precio_pendiente_nombre_zona_y_pendientes_frenan` |
| PR22 denegación y salida segura | `db/test_visibilidad.py::rn08_caida_no_impide_ocultar`<br>`test_faltantes.py::si_rn08_falla_la_accion_no_sigue` |
| PR24 paridad del filtro | `db/test_catalogo.py::mas_de_50_hectareas`<br>`db/test_catalogo.py::no_reemplaza_una_medida_por_otra` |
| PR30 modo sombra del motor | No aplica: ZEN fuera del piloto (M6, M23) |
| PR32 promoción de lotes del motor | No aplica: ZEN fuera del piloto (M6) |
| PR33 entrega defectuosa | `infra/pruebas/integral.sh` comprueba la vuelta a la versión anterior |
| PR35 exportador fuera de servicio | `packages/comun/pruebas/test_telemetria.py::sin_destino_no_demora_ni_acumula` |
| PR37 atomicidad | `db/test_cola.py::se_guarda_con_el_cambio_o_no_se_guarda` |
| PR38 concesión vencida | `db/test_cola.py::un_intento_vencido_no_confirma`<br>`db/test_fotos.py::c09_un_intento_vencido_no_confirma_y_queda_una_copia` |
| PR41 ventana espacial | `db/test_catalogo.py::la_ventana_solo_mira_la_zona_publica`<br>`db/test_catalogo_velocidad.py::una_ventana_usa_el_indice_espacial` |
| PR42 cursor y topes | `db/test_catalogo.py::101_ofertas_sin_huecos_ni_repetidas`<br>`db/test_catalogo.py::un_cursor_no_sirve_en_otra_busqueda` |
| PR43 agencia saturada | `limites/test_agencia_saturada.py::una_saturada_puede_retirar_y_la_otra_trabaja` |
| PR44 guardia y métricas | `infra/pruebas/alertas.sh` |
| PR45 carga interrumpida | `apps/api/pruebas/carga/ensayo_de_colas.py` |
| AC1 funciones aplazadas fuera de servicio | Sin prueba |
| AC2 salida sin pedido | `db/test_respuesta.py::n04_sin_destinatario_ni_campos_extra` |
| AC3 planilla y canal manual | `db/test_transicion.py::volver_de_la_planilla_no_reactiva_nada`<br>`db/test_canales.py::vence_sin_confirmarse_sola` |
| AC4 crear, configurar y suspender | `db/test_plataforma.py::suspender_corta_solo_esa_inmobiliaria_y_reactivar_la_devuelve` |
| AC5 alta y baja de integrantes | `db/test_equipo.py::sumar_a_alguien_sin_cuenta`<br>`db/test_equipo.py::el_cambio_rige_en_el_pedido_siguiente` |
| AC6 inventario y tipos no publicables | `db/test_ofertas.py::un_loteo_no_se_ofrece`<br>`db/test_ofertas.py::cada_agencia_usa_sus_referencias` |
