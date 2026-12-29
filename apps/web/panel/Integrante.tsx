"use client";

import type { components } from "@inmorural/cliente";
import { type FormEvent, useState } from "react";

import { Entrega } from "../acceso/Entrega";
import { useAcceso } from "../acceso/useAcceso";
import { useApi } from "../comun/api";
import { clases } from "../comun/clases";
import { Lista, Motivo } from "../comun/pantalla/Campos";
import estilos from "../comun/pantalla/pantalla.module.css";
import { Aviso, Cabecera, Estado, Volver } from "../comun/pantalla/Piezas";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { errorDeMotivo } from "../comun/validar";
import { dia } from "../comun/fechas";
import { estadoDeMiembro } from "./Equipo";
import { type Miembro, PERFIL, type Perfil } from "./perfiles";

export function textoDeClave({ clave_temporal, clave_vence_en }: Miembro): string {
  if (clave_temporal === "vencida") return "Venció sin que la cambie.";
  return `Todavía no la cambió.${clave_vence_en ? ` Vence el ${dia(clave_vence_en)}.` : ""}`;
}

export type Accion = components["schemas"]["CambiarMiembro"]["accion"];

const ACCION: Record<Accion, { opcion: string; boton: string }> = {
  perfil: { opcion: "Cambiar el perfil", boton: "Guardar cambio" },
  suspender: { opcion: "Suspender", boton: "Suspender" },
  revocar: { opcion: "Quitar del equipo", boton: "Quitar del equipo" },
  activar: { opcion: "Reactivar", boton: "Reactivar" },
};

/** Lo que admite el contrato en cada estado. La primera es la que se propone. */
export function accionesPosibles({ estado, clave_temporal }: Miembro): readonly Accion[] {
  switch (estado) {
    case "activa":
      return clave_temporal ? ["revocar", "suspender", "perfil"] : ["perfil", "suspender", "revocar"];
    case "suspendida":
    case "pendiente":
      return ["activar", "revocar"];
    case "revocada":
      return [];
  }
}

export function Integrante({
  agencia,
  miembro,
  unico,
  propio,
  pedida,
}: {
  agencia: { id: string; nombre: string; slug: string };
  miembro: Miembro;
  /** Es el único encargado activo. */
  unico: boolean;
  /** Es la persona de la sesión. */
  propio: boolean;
  pedida?: Accion | undefined;
}) {
  const [acceso, setAcceso] = useAcceso();
  const listado = `/panel/${agencia.slug}/usuarios`;
  const volver = <Volver href={listado}>Usuarios</Volver>;
  const [tono, estado] = estadoDeMiembro(miembro);
  const cabecera = (
    <Cabecera titulo={miembro.nombre} bajada={`${PERFIL[miembro.perfil]} en ${agencia.nombre}`}>
      <Estado tono={tono}>{estado}</Estado>
    </Cabecera>
  );

  if (acceso) {
    return (
      <div className={estilos.angosto}>
        <Volver href={listado}>Volver a Usuarios</Volver>
        <Cabecera
          titulo="Contraseña nueva"
          bajada={`${miembro.nombre} · ${PERFIL[miembro.perfil]}`}
        />
        <Entrega persona={miembro.nombre} acceso={acceso} listo={listado} />
      </div>
    );
  }

  const acciones = accionesPosibles(miembro);
  if (unico || acciones.length === 0) {
    return (
      <div className={estilos.angosto}>
        {volver}
        {cabecera}
        <Aviso tipo="informe">
          {unico ? (
            <UnicoEncargado propio={propio} />
          ) : (
            "Ya no está en el equipo. Si vuelve, sumalo de nuevo desde Usuarios."
          )}
        </Aviso>
        <a className={clases(estilos.boton, estilos.secundario, estilos.ancho)} href={listado}>
          Volver a Usuarios
        </a>
      </div>
    );
  }

  const primera = pedida && acciones.includes(pedida) ? pedida : acciones[0];
  const suspender = pedida === "suspender" && primera === "suspender";
  return (
    <div className={suspender ? estilos.angosto : undefined}>
      {volver}
      {suspender ? (
        <Cabecera
          titulo={`Suspender a ${miembro.nombre}`}
          bajada="Deja de entrar enseguida. Lo podés reactivar cuando quieras."
        />
      ) : (
        cabecera
      )}
      <div className={suspender ? undefined : estilos.detalle}>
        {miembro.clave_temporal && !suspender && (
          <OtraClave
            agenciaId={agencia.id}
            miembro={miembro}
            alGenerar={setAcceso}
          />
        )}
        <Cambiar
          agenciaId={agencia.id}
          miembro={miembro}
          acciones={suspender ? ["suspender"] : acciones}
          primera={primera ?? "perfil"}
          listado={listado}
          propio={propio}
        />
      </div>
    </div>
  );
}

function UnicoEncargado({ propio }: { propio: boolean }) {
  return propio ? (
    <>
      <b>Sos el único encargado activo.</b> Para cambiar tu perfil o salir, primero nombrá a otra
      persona como encargada.
    </>
  ) : (
    <>
      <b>Es el único encargado activo.</b> Para cambiarlo, primero nombrá a otra persona como
      encargada.
    </>
  );
}

function OtraClave({
  agenciaId,
  miembro,
  alGenerar,
}: {
  agenciaId: string;
  miembro: Miembro;
  alGenerar: ReturnType<typeof useAcceso>[1];
}) {
  const api = useApi();
  const { ocupado, fallo, mandar } = useEnvio((_: "otra-clave", { clave }) =>
    api((cliente, comunes) =>
      cliente.POST("/agencias/{agenciaId}/miembros/{miembroId}/clave", {
        ...comunes,
        params: { path: { agenciaId, miembroId: miembro.id }, header: { "Idempotency-Key": clave } },
      }),
    ),
  );
  return (
    <section className={estilos.caja}>
      <h2>Contraseña temporal</h2>
      <p className={estilos.tenue}>
        {textoDeClave(miembro)} Si la perdió, generá otra: la anterior deja de servir.
      </p>
      {fallo && (
        <div className={estilos.acciones}>
          <Aviso tipo="mal">
            {textoDeFallo(fallo, {
              409: "No se le puede generar otra: ya confirmó su correo o se la dio otra inmobiliaria. Puede entrar con «Olvidé mi contraseña».",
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

function Cambiar({
  agenciaId,
  miembro,
  acciones,
  primera,
  listado,
  propio,
}: {
  agenciaId: string;
  miembro: Miembro;
  acciones: readonly Accion[];
  primera: Accion;
  listado: string;
  propio: boolean;
}) {
  const api = useApi();
  const [accion, setAccion] = useState(primera);
  const [errores, setErrores] = useState<{ motivo?: string }>({});
  const formulario = useFocoEnError(errores);
  const { ocupado, fallo, mandar } = useEnvio(
    (cuerpo: components["schemas"]["CambiarMiembro"], { clave }) =>
      api((cliente, comunes) =>
        cliente.POST("/agencias/{agenciaId}/miembros/{miembroId}/cambios", {
          ...comunes,
          params: {
            path: { agenciaId, miembroId: miembro.id },
            header: { "Idempotency-Key": clave, "X-Version-Esperada": miembro.version },
          },
          body: cuerpo,
        }),
      ),
  );
  const perfiles = (["colaborador", "vendedor", "encargado"] satisfies Perfil[]).filter(
    (p) => p !== miembro.perfil,
  );
  const unaSola = acciones.length === 1;
  const peligro = accion === "suspender" || accion === "revocar";

  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const datos = new FormData(evento.currentTarget);
    const motivo = String(datos.get("motivo") ?? "").trim();
    const error = errorDeMotivo(motivo);
    setErrores(error ? { motivo: error } : {});
    if (error) return;
    const perfil = perfiles.find((p) => p === datos.get("perfil"));
    const resultado = await mandar({
      accion,
      motivo,
      ...(accion === "perfil" && perfil && { perfil }),
    });
    if (resultado?.bien) window.location.assign(listado);
    else if (resultado?.fallo.campos.includes("motivo")) setErrores({ motivo: "Revisá el motivo." });
  };

  return (
    <section className={estilos.caja}>
      {!unaSola && <h2>Cambiar su acceso</h2>}
      <form ref={formulario} method="post" noValidate onSubmit={(evento) => void enviar(evento)}>
        {!unaSola && (
          <Lista
            etiqueta="Qué querés hacer"
            value={accion}
            onChange={(evento) => {
              const elegida = acciones.find((a) => a === evento.target.value);
              if (elegida) setAccion(elegida);
            }}
          >
            {acciones.map((a) => (
              <option key={a} value={a}>
                {ACCION[a].opcion}
              </option>
            ))}
          </Lista>
        )}
        {accion === "perfil" && (
          <Lista etiqueta="Perfil nuevo" name="perfil">
            {perfiles.map((p) => (
              <option key={p} value={p}>
                {PERFIL[p]}
              </option>
            ))}
          </Lista>
        )}
        {accion === "revocar" && (
          <Aviso tipo="atencion">
            Deja de entrar enseguida y no se puede deshacer. Si vuelve, lo sumás de nuevo. Lo que cargó
            se conserva.
          </Aviso>
        )}
        <Motivo
          error={errores.motivo}
          {...(!unaSola && { ayuda: "Queda guardado. El cambio rige enseguida." })}
        />
        {fallo && !errores.motivo && (
          <div className={estilos.acciones}>
            <Aviso tipo="mal">
              {fallo.estado === 422 ? (
                <UnicoEncargado propio={propio} />
              ) : (
                textoDeFallo(fallo, {
                  409: "Alguien cambió su acceso recién. Volvé a Usuarios para ver cómo quedó.",
                })
              )}
            </Aviso>
          </div>
        )}
        <div className={clases(estilos.fila, estilos.acciones)}>
          <button
            className={clases(estilos.boton, peligro && estilos.peligro, estilos.ancho)}
            disabled={ocupado}
          >
            {ocupado ? "Un momento…" : ACCION[accion].boton}
          </button>
          {peligro && (
            <a className={clases(estilos.boton, estilos.secundario, estilos.ancho)} href={listado}>
              Cancelar
            </a>
          )}
        </div>
      </form>
    </section>
  );
}
