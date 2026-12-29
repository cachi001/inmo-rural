"use client";

import type { components } from "@inmorural/cliente";
import { type FormEvent, useState } from "react";

import {
  CampoDeDireccion,
  CampoDeMatricula,
  CAMPOS_DE_INMOBILIARIA,
  CamposDeContacto,
  resumenDeErrores,
} from "../alta/CamposDeAlta";
import { armarCambio } from "../alta/datos";
import { Lugar } from "../alta/Lugar";
import type { Lugar as Opcion } from "../alta/pedirLocalidades";
import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { DIRECCION_PUBLICA } from "../comun/marca";
import { Campo, Lista } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { controlar, type Errores, erroresDeCampos, leerFormulario } from "../comun/validar";

type Agencia = components["schemas"]["Agencia"];

const CAMPOS = [...CAMPOS_DE_INMOBILIARIA, "direccion"];
const ZONAS: Readonly<Record<string, string>> = {
  "America/Argentina/Buenos_Aires": "Argentina (Buenos Aires)",
};

export function MiInmobiliaria({
  agencia,
  provincias,
  localidades,
  edita,
}: {
  agencia: Agencia;
  provincias: readonly Opcion[];
  /** Las de la provincia actual, para no pedirlas al abrir. */
  localidades?: readonly Opcion[] | undefined;
  /** Solo para no ofrecer lo que la API va a rechazar. */
  edita: boolean;
}) {
  const api = useApi();
  const [version, setVersion] = useState(agencia.version);
  const [errores, setErrores] = useState<Errores>({});
  const [guardada, setGuardada] = useState(false);
  const formulario = useFocoEnError(errores);
  const { ocupado, fallo, mandar } = useEnvio(
    (cuerpo: components["schemas"]["CambiarAgencia"], { clave }) =>
      api((cliente, comunes) =>
        cliente.PUT("/agencias/{agenciaId}", {
          ...comunes,
          params: {
            path: { agenciaId: agencia.id },
            header: { "Idempotency-Key": clave, "X-Version-Esperada": version },
          },
          body: cuerpo,
        }),
      ),
  );

  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const datos = leerFormulario(new FormData(evento.currentTarget));
    const propios = controlar(datos, CAMPOS);
    setGuardada(false);
    setErrores(propios);
    if (Object.keys(propios).length > 0) return;
    const resultado = await mandar(armarCambio(datos));
    if (resultado?.bien) {
      setVersion(resultado.datos.version);
      setGuardada(true);
    } else if (resultado) setErrores(erroresDeCampos(resultado.fallo.campos, CAMPOS));
  };

  const cabecera = <Cabecera titulo="Mi inmobiliaria" bajada="Lo que se muestra en las fichas" />;
  if (fallo?.estado === 409) {
    return (
      <div className={estilos.angosto}>
        {cabecera}
        <Aviso tipo="atencion">
          <b>Otra persona cambió estos datos mientras los editabas.</b> No guardamos lo tuyo. Volvé a
          cargarlos antes de seguir.
        </Aviso>
        <a
          className={clases(estilos.boton, estilos.ancho)}
          href={`/panel/${agencia.slug}/inmobiliaria`}
        >
          Cargar los datos actuales
        </a>
      </div>
    );
  }

  const conErrores = Object.keys(errores).length > 0;
  const zonas = { ...ZONAS, [agencia.zona_horaria]: ZONAS[agencia.zona_horaria] ?? agencia.zona_horaria };
  return (
    <div className={estilos.angosto}>
      {cabecera}
      {(conErrores || fallo) && (
        <Aviso tipo="mal">{conErrores ? resumenDeErrores(errores) : fallo && textoDeFallo(fallo)}</Aviso>
      )}
      {guardada && <Aviso tipo="bien">Guardamos los cambios.</Aviso>}
      <form
        ref={formulario}
        method="post"
        noValidate
        className={estilos.caja}
        onSubmit={(evento) => void enviar(evento)}
      >
        <fieldset className={estilos.grupo} disabled={!edita}>
          <Campo etiqueta="Nombre" name="nombre" defaultValue={agencia.nombre} error={errores.nombre} />
          <Lugar
            provincias={provincias}
            provincia={agencia.provincia_id}
            localidad={agencia.localidad_id}
            localidades={localidades}
            errores={errores}
          />
          <CampoDeDireccion valor={agencia.direccion} error={errores.direccion} />
          <CampoDeMatricula valor={agencia.matricula} error={errores.matricula} />
          <CamposDeContacto valores={agencia} errores={errores} />
          <Lista etiqueta="Zona horaria" name="zona_horaria" defaultValue={agencia.zona_horaria}>
            {Object.entries(zonas).map(([zona, nombre]) => (
              <option key={zona} value={zona}>
                {nombre}
              </option>
            ))}
          </Lista>
          <Campo
            etiqueta="Dirección web"
            value={`${DIRECCION_PUBLICA}/${agencia.slug}`}
            ayuda="No se puede cambiar: ya está en enlaces y códigos QR."
            disabled
          />
        </fieldset>
        {edita && (
          <div className={estilos.acciones}>
            <button className={clases(estilos.boton, estilos.ancho)} disabled={ocupado}>
              {ocupado ? "Guardando…" : "Guardar cambios"}
            </button>
          </div>
        )}
      </form>
    </div>
  );
}
