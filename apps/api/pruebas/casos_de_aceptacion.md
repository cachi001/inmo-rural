# Riesgos que se comprueban antes de aceptar una versión

Alcance acordado el 2026-12-30. Las pruebas están en `apps/api/pruebas/` y corren con PostgreSQL real; `apps/api/pruebas/test_casos_de_aceptacion.py` controla que sigan existiendo.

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

Además, `pruebas/recuperacion/ensayo.sh` destruye el servidor, recupera y comprueba que lo dado de baja no vuelva.
