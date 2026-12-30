"use client";

import Link from "next/link";
import { type FormEvent, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { useApi } from "../comun/api";
import { useFocoEnError } from "../comun/pantalla/useFoco";
import { textoDeFallo } from "../comun/resultado";
import { useEnvio } from "../comun/useEnvio";
import { Campo } from "../disponibilidad/Ventana";
import type { Miembro } from "../panel/perfiles";
import e from "./canales.module.css";
import { type Canal, type ErroresDeCanal, faltanEn, type GuardarCanal, leerCanal, PLAZOS } from "./datos";

const CON_BAJAS = "No se puede cambiar mientras tenga bajas pendientes.";

/** Agregar o cambiar un canal. Solo el encargado; la API lo vuelve a decidir. */
export function EditarCanal({
  agencia,
  numero,
  canal,
  conBajas = false,
  personas,
}: {
  agencia: { id: string; nombre: string; slug: string };
  numero: 1 | 2;
  canal: Canal | undefined;
  /** Tiene avisos por bajar: sigue siendo el mismo sitio hasta confirmarlos. */
  conBajas?: boolean;
  /** Encargados y vendedores activos. */
  personas: readonly Pick<Miembro, "id" | "nombre">[];
}) {
  const api = useApi();
  const [errores, setErrores] = useState<ErroresDeCanal>({});
  const formulario = useFocoEnError(errores);
  const listado = `/panel/${agencia.slug}/canales`;
  const { ocupado, fallo, mandar } = useEnvio((body: GuardarCanal, { clave }) =>
    api((cliente, comunes) =>
      cliente.PUT("/agencias/{agenciaId}/canales/{numero}", {
        ...comunes,
        params: {
          path: { agenciaId: agencia.id, numero },
          header: { "Idempotency-Key": clave, ...(canal && { "X-Version-Esperada": canal.version }) },
        },
        body,
      }),
    ),
  );
  const enviar = async (evento: FormEvent<HTMLFormElement>) => {
    evento.preventDefault();
    const { cuerpo, errores: propios } = leerCanal(new FormData(evento.currentTarget));
    setErrores(propios);
    if (Object.keys(propios).length > 0) return;
    const r = await mandar(cuerpo);
    if (r?.bien) return window.location.assign(listado);
    const campos = r?.fallo.campos ?? [];
    const yaNo = "Ya no puede hacerse cargo. Elegí a otra persona.";
    setErrores({
      ...(campos.includes("titular_id") && { titular_id: yaNo }),
      ...(campos.includes("suplente_id") && { suplente_id: yaNo }),
      ...(campos.includes("nombre") && {
        nombre: r?.fallo.estado === 422 ? CON_BAJAS : "Revisá el nombre.",
      }),
    });
  };
  const faltan = canal ? faltanEn(canal) : [];
  const plazos = [...new Set([...PLAZOS, canal?.plazo_horas ?? 24])].sort((a, b) => a - b);
  const persona = (cual: "titular" | "suplente") => (
    <Campo id={cual} rotulo={cual === "titular" ? "Titular" : "Suplente"} error={errores[`${cual}_id`]}>
      {(atributos) => (
        <select
          {...atributos}
          name={`${cual}_id`}
          defaultValue={canal?.[cual].activo ? canal[cual].membresia_id : ""}
        >
          <option value="">Elegí una persona</option>
          {personas.map((m) => (
            <option key={m.id} value={m.id}>
              {m.nombre}
            </option>
          ))}
        </select>
      )}
    </Campo>
  );
  return (
    <>
      <Link className={p.back} href={listado}>
        <Icono nombre="volver" /> Volver a Canales
      </Link>
      <div className={p.head}>
        <div>
          <h1>{canal ? "Editar canal" : "Agregar canal"}</h1>
          <p className={p.muted}>{agencia.nombre}</p>
        </div>
      </div>
      {faltan.map((f) => (
        <div key={f.cual} className={`${p.alerta} ${p.aviso} ${e.formulario}`}>
          <h2>
            <Icono nombre="alerta" /> Falta el {f.cual}
          </h2>
          <p>{f.nombre} ya no puede hacerse cargo.</p>
        </div>
      ))}
      <form
        ref={formulario}
        method="post"
        noValidate
        className={`${p.box} ${e.formulario}`}
        onSubmit={(evento) => void enviar(evento)}
      >
        <Campo
          id="nombre"
          rotulo="Nombre del canal"
          ayuda={
            canal && !errores.nombre
              ? conBajas
                ? CON_BAJAS
                : "Si vas a poner otro sitio, primero bajá los avisos que queden en este."
              : undefined
          }
          error={errores.nombre}
        >
          {(atributos) => (
            <input
              {...atributos}
              name="nombre"
              maxLength={80}
              readOnly={conBajas}
              autoComplete="off"
              defaultValue={canal?.nombre}
              placeholder="Por ejemplo, el nombre del portal"
            />
          )}
        </Campo>
        <div className={`${p.grid2} ${p.conAire} ${e.personas}`}>
          {persona("titular")}
          {persona("suplente")}
        </div>
        <div className={p.conAire}>
          <Campo
            id="plazo"
            rotulo="Plazo para bajar el aviso"
            ayuda="Se cuenta desde que la propiedad deja de ofrecerse, también de noche y los feriados."
          >
            {(atributos) => (
              <select {...atributos} name="plazo_horas" defaultValue={canal?.plazo_horas ?? 24}>
                {plazos.map((h) => (
                  <option key={h} value={h}>
                    {h === 1 ? "1 hora" : `${h} horas`}
                  </option>
                ))}
              </select>
            )}
          </Campo>
        </div>
        <p className={`${p.muted} ${p.small} ${p.conAire}`}>
          Solo el titular y el suplente pueden confirmar una baja. Si falta uno, el canal queda bloqueado.
        </p>
        {!canal && (
          <p className={`${p.muted} ${p.small} ${e.nota}`}>
            Cuenta desde ahora: los avisos de lo que ya vendiste revisalos a mano.
          </p>
        )}
        {fallo && Object.keys(errores).length === 0 && (
          <p className={`${p.err} ${p.conAire}`} role="alert">
            {textoDeFallo(fallo, { 409: "Alguien cambió este canal recién. Volvé a Canales para ver cómo quedó." })}
          </p>
        )}
        <div className={e.pie}>
          <Link className={`${p.btn} ${p.sec}`} href={listado}>
            Cancelar
          </Link>
          <button type="submit" className={p.btn} disabled={ocupado}>
            {ocupado ? "Un momento…" : "Guardar canal"}
          </button>
        </div>
      </form>
    </>
  );
}
