"use client";

import { Entrega } from "../acceso/Entrega";
import { useAcceso } from "../acceso/useAcceso";
import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { DIRECCION_PUBLICA } from "../comun/marca";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera, Estado, Pares, Volver } from "../comun/pantalla/Piezas";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { CambiarEstado } from "./CambiarEstado";
import { type Agencia, SITUACION } from "./tipos";

export function DetalleDeAgencia({
  agencia,
  lugar,
  correoDeIngreso,
}: {
  agencia: Agencia;
  lugar: string;
  /** Sale de la solicitud aprobada: el de la inmobiliaria es el de consultas. */
  correoDeIngreso?: string | undefined;
}) {
  const [acceso, setAcceso] = useAcceso();
  if (acceso) {
    return (
      <div className={estilos.angosto}>
        <Cabecera titulo="Contraseña nueva" bajada="Pasale al encargado su acceso." />
        <Entrega
          persona={agencia.encargado ?? "Encargado"}
          correo={correoDeIngreso}
          acceso={acceso}
          listo="/administracion"
        />
      </div>
    );
  }
  const activa = agencia.estado === "activa";
  const { tono, nombre } = SITUACION[activa ? "habilitada" : "suspendida"];
  return (
    <div>
      <Volver href="/administracion">Volver a Inmobiliarias</Volver>
      <Cabecera titulo={agencia.nombre} bajada={`${DIRECCION_PUBLICA}/${agencia.slug}`} />
      <div className={estilos.detalle}>
        <section className={estilos.caja}>
          <h2>Datos</h2>
          <Pares
            datos={[
              [
                "Estado",
                <Estado key="estado" tono={tono}>
                  {nombre}
                </Estado>,
              ],
              ["Encargado", agencia.encargado],
              ["Localidad", lugar],
              ["WhatsApp", agencia.whatsapp],
              ["Correo", agencia.correo],
              ["Motivo", agencia.motivo],
            ]}
          />
          {activa && (
            <div className={clases(estilos.fila, estilos.acciones)}>
              <a
                className={clases(estilos.boton, estilos.peligro, estilos.ancho)}
                href={`/administracion/inmobiliarias/${agencia.id}/suspender`}
              >
                Suspender
              </a>
            </div>
          )}
        </section>
        {!activa && (
          <section className={estilos.caja}>
            <h2>Reactivar</h2>
            <p className={estilos.tenue}>Necesita al menos un encargado activo.</p>
            <CambiarEstado agencia={agencia} estado="activa" />
          </section>
        )}
        {activa && agencia.acceso_inicial && (
          <OtraClaveInicial
            agenciaId={agencia.id}
            vencida={agencia.acceso_inicial === "vencida"}
            alGenerar={setAcceso}
          />
        )}
      </div>
    </div>
  );
}

function OtraClaveInicial({
  agenciaId,
  vencida,
  alGenerar,
}: {
  agenciaId: string;
  vencida: boolean;
  alGenerar: ReturnType<typeof useAcceso>[1];
}) {
  const api = useApi();
  const { ocupado, fallo, mandar } = useEnvio((_: "otra-clave", { clave }) =>
    api((cliente, comunes) =>
      cliente.POST("/agencias/{agenciaId}/clave-inicial", {
        ...comunes,
        params: { path: { agenciaId }, header: { "Idempotency-Key": clave } },
      }),
    ),
  );
  return (
    <section className={estilos.caja}>
      <h2>Acceso del encargado</h2>
      <p className={estilos.tenue}>
        {vencida
          ? "Su contraseña temporal venció sin que la cambie. Generá otra para que pueda entrar."
          : "Todavía no cambió su contraseña temporal. Si la perdió, generá otra: la anterior deja de servir."}
      </p>
      {fallo && (
        <div className={estilos.acciones}>
          <Aviso tipo="mal">
            {textoDeFallo(fallo, {
              409: "No se le puede generar otra: ya confirmó su correo. Puede entrar con «Olvidé mi contraseña».",
              503: "No pudimos generar la contraseña. Esperá un momento y reintentá.",
            })}
          </Aviso>
        </div>
      )}
      <div className={clases(estilos.fila, estilos.acciones)}>
        <button
          type="button"
          className={clases(estilos.boton, estilos.secundario, estilos.ancho)}
          disabled={ocupado}
          onClick={() => {
            void mandar("otra-clave").then((resultado) => {
              if (resultado?.bien) alGenerar(resultado.datos);
            });
          }}
        >
          {ocupado ? "Un momento…" : "Generar otra contraseña"}
        </button>
      </div>
    </section>
  );
}
