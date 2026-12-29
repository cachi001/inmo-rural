"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { createContext, type ReactNode, useContext, useRef, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { crearIntentos, type Intentos } from "../comun/intento";
import { hoy } from "../revision/datos";
import { Aviso } from "../revision/Partes";
import r from "../revision/revision.module.css";
import { cerrarOferta, guardarImporte, liberarReserva, reservarOferta, volverAOfrecer } from "./acciones";
import type { Sobre } from "./api";
import {
  type Accion,
  type Campo as NombreDeCampo,
  enDolares,
  errorDeFecha,
  leerVenta,
  type Operacion,
  otraReferencia,
  PRIMERA_FECHA,
  type Respuesta,
} from "./datos";
import d from "./disponibilidad.module.css";
import { Campo, Ventana } from "./Ventana";

export type Contexto = {
  slug: string;
  oferta: Sobre & { referencia: string; operacion: Operacion; disponibilidad: string; visibilidad: string };
  nombre: string;
  encargado: boolean;
  /** La reserva activa, si la hay. */
  reservaId?: string;
  /** Hay una revisión abierta: al cerrar ya no se puede publicar. */
  sinAprobar?: boolean;
};

type Abierta = Accion | { importe: Sobre; vigente?: string };
type Estado = Contexto & {
  abrir: (ventana: Abierta) => void;
  conflicto: Accion | "importe" | undefined;
};

const ContextoDeOperar = createContext<Estado | undefined>(undefined);
function usarOperar(): Estado {
  const estado = useContext(ContextoDeOperar);
  if (!estado) throw new Error("Falta <Operar>");
  return estado;
}

/** Viven en <Operar>, no en la ventana: cancelar después de un corte no pierde la clave. */
type Envio = { intentos: () => Intentos; alResponder: (respuesta: Respuesta) => void; alDudar: () => void };

/** Repite la clave mientras el pedido no se resolvió; si cambia lo que se manda, usa otra. */
function usarEnvio({ intentos, alResponder, alDudar }: Envio) {
  const [ocupado, setOcupado] = useState(false);
  const [fallo, setFallo] = useState<{ mensaje: string; campo?: NombreDeCampo }>();
  const enviar = async (cuerpo: unknown, pedir: (clave: string) => Promise<Respuesta>) => {
    setOcupado(true);
    setFallo(undefined);
    let r: Respuesta;
    try {
      r = await pedir(intentos().para(cuerpo).clave);
    } catch {
      // Un corte de red: no se sabe si llegó, así que se reintenta con la misma clave.
      r = { tipo: "error", mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.", repetible: true };
    }
    setOcupado(false);
    if (r.tipo === "error" && r.repetible) alDudar();
    else intentos().cerrar();
    if (r.tipo === "error") setFallo(r);
    else alResponder(r);
  };
  const de = (campo: NombreDeCampo) => (fallo?.campo === campo ? fallo.mensaje : undefined);
  /** Al corregir un campo, su error deja de valer. */
  const alCambiar = (cambiar: (valor: string) => void) => (evento: { target: { value: string } }) => {
    setFallo(undefined);
    cambiar(evento.target.value);
  };
  return { ocupado, enviar, de, alCambiar, general: fallo?.campo ? undefined : fallo?.mensaje };
}

type DeVentana = { contexto: Contexto; envio: Envio; alCerrar: () => void };

function Reservar({ contexto, envio, alCerrar }: DeVentana) {
  const { slug, oferta, nombre, encargado } = contexto;
  const { ocupado, enviar, general } = usarEnvio(envio);
  return (
    <Ventana
      titulo={`Reservar ${nombre}`}
      texto={
        encargado
          ? "Deja de ofrecerse apenas confirmes. La reserva no vence sola."
          : "Deja de ofrecerse apenas confirmes. Después, solo el encargado puede liberarla."
      }
      boton="Reservar"
      ocupado={ocupado}
      error={general}
      alConfirmar={() => void enviar({ version: oferta.version }, (clave) => reservarOferta(slug, oferta, clave))}
      alCerrar={alCerrar}
    >
      <p className={d.nota}>El sistema no registra señas ni pagos.</p>
    </Ventana>
  );
}

function Liberar({ contexto, envio, alCerrar }: DeVentana) {
  const { slug, oferta, reservaId = "" } = contexto;
  const { ocupado, enviar, de, alCambiar, general } = usarEnvio(envio);
  const [motivo, setMotivo] = useState("");
  return (
    <Ventana
      titulo="Liberar la reserva"
      texto={
        oferta.visibilidad === "oculta"
          ? "La reserva termina, pero la propiedad sigue oculta. El motivo queda guardado."
          : "La propiedad vuelve a estar disponible y se puede ofrecer. El motivo queda guardado."
      }
      boton="Liberar"
      peligro
      ocupado={ocupado}
      error={general}
      alConfirmar={() =>
        void enviar({ motivo, version: oferta.version }, (clave) =>
          liberarReserva(slug, oferta, reservaId, motivo, clave),
        )
      }
      alCerrar={alCerrar}
    >
      <Campo id="motivo" rotulo="Motivo" error={de("motivo")}>
        {(atributos) => (
          <textarea {...atributos} value={motivo} maxLength={500} onChange={alCambiar(setMotivo)} />
        )}
      </Campo>
    </Ventana>
  );
}

/** Lo que se va a guardar, escrito completo, para confirmarlo a la vista. */
function ayudaDeImporte(texto: string, siVacio: string): string {
  const leido = leerVenta(texto);
  return "importe" in leido && leido.importe ? `Se guarda ${enDolares(leido.importe)}. ${siVacio}` : siVacio;
}

function Cerrar({ contexto, envio, alCerrar }: DeVentana) {
  const { slug, oferta, sinAprobar } = contexto;
  const { ocupado, enviar, de, alCambiar, general } = usarEnvio(envio);
  const [fecha, setFecha] = useState(hoy);
  const [importe, setImporte] = useState("");
  const [respaldo, setRespaldo] = useState(false);
  const venta = oferta.operacion === "venta";
  const reservada = oferta.disponibilidad === "reservada";
  const malFecha = fecha ? errorDeFecha(fecha, hoy()) : undefined;
  const leido = leerVenta(importe);
  const invalido = "error" in leido ? leido.error : undefined;
  const datos = { tipo: oferta.operacion, fecha, importe };
  return (
    <Ventana
      titulo={venta ? "Registrar la venta" : "Registrar el alquiler"}
      texto={
        reservada
          ? "Termina la reserva y cierra la propiedad. No se puede deshacer."
          : "No estaba reservada: se cierra directamente. No se puede deshacer."
      }
      boton={venta ? "Registrar venta" : "Registrar alquiler"}
      ocupado={ocupado}
      apagado={!fecha || Boolean(malFecha ?? invalido) || (!reservada && !respaldo)}
      error={general}
      alConfirmar={() =>
        void enviar({ ...datos, version: oferta.version }, (clave) => cerrarOferta(slug, oferta, datos, clave))
      }
      alCerrar={alCerrar}
    >
      {sinAprobar && (
        <p className={d.nota}>
          <b>Hay cambios sin aprobar.</b> Si registrás {venta ? "la venta" : "el alquiler"}, quedan guardados pero ya no
          se pueden publicar.
        </p>
      )}
      <Campo id="fecha" rotulo={venta ? "Fecha de la venta" : "Fecha del alquiler"} error={malFecha ?? de("fecha")}>
        {(atributos) => (
          <input
            {...atributos}
            type="date"
            value={fecha}
            min={PRIMERA_FECHA}
            max={hoy()}
            onChange={alCambiar(setFecha)}
          />
        )}
      </Campo>
      {venta && (
        <Campo
          id="importe"
          rotulo="Importe en USD (opcional)"
          ayuda={ayudaDeImporte(importe, "Privado: solo lo ve el encargado. Podés cargarlo después.")}
          error={invalido ?? de("importe")}
        >
          {(atributos) => (
            <input
              {...atributos}
              inputMode="decimal"
              autoComplete="off"
              value={importe}
              onChange={alCambiar(setImporte)}
            />
          )}
        </Campo>
      )}
      {!reservada && (
        <label className={d.confirma}>
          <input type="checkbox" checked={respaldo} onChange={(ev) => setRespaldo(ev.target.checked)} />
          <span>Tengo el respaldo de {venta ? "esta venta" : "este alquiler"} fuera del sistema.</span>
        </label>
      )}
    </Ventana>
  );
}

function Importe({
  contexto,
  cierre,
  vigente,
  envio,
  alCerrar,
}: DeVentana & { cierre: Sobre; vigente: string | undefined }) {
  const { ocupado, enviar, de, alCambiar, general } = usarEnvio(envio);
  const [importe, setImporte] = useState("");
  const [motivo, setMotivo] = useState("");
  const leido = leerVenta(importe);
  const invalido = "error" in leido ? leido.error : undefined;
  const datos = { importe, motivo };
  return (
    <Ventana
      titulo={vigente ? "Corregir el importe" : "Cargar el importe"}
      texto={
        vigente
          ? `Ahora dice ${enDolares(vigente)}. El anterior queda en el historial.`
          : "Privado: solo lo ve el encargado. No cambia el precio publicado."
      }
      boton="Guardar"
      ocupado={ocupado}
      apagado={!importe.trim() || Boolean(invalido)}
      error={general}
      alConfirmar={() =>
        void enviar({ ...datos, version: cierre.version }, (clave) =>
          guardarImporte(contexto.slug, cierre, datos, clave),
        )
      }
      alCerrar={alCerrar}
    >
      <Campo
        id="importe"
        rotulo="Importe en USD"
        ayuda={ayudaDeImporte(importe, "") || undefined}
        error={invalido ?? de("importe")}
      >
        {(atributos) => (
          <input
            {...atributos}
            inputMode="decimal"
            autoComplete="off"
            value={importe}
            onChange={alCambiar(setImporte)}
          />
        )}
      </Campo>
      <Campo id="motivo" rotulo="Motivo" error={de("motivo")}>
        {(atributos) => (
          <textarea {...atributos} value={motivo} maxLength={500} onChange={alCambiar(setMotivo)} />
        )}
      </Campo>
    </Ventana>
  );
}

function Reofertar({ contexto, envio, alCerrar }: DeVentana) {
  const { slug, oferta } = contexto;
  const { ocupado, enviar, de, alCambiar, general } = usarEnvio(envio);
  const [referencia, setReferencia] = useState(otraReferencia(oferta.referencia).toUpperCase());
  const [operacion, setOperacion] = useState<Operacion>(oferta.operacion);
  const datos = { referencia, operacion };
  return (
    <Ventana
      titulo="Volver a ofrecer"
      texto={`Crea un borrador con otra referencia y los datos de la última versión aprobada. ${oferta.referencia.toUpperCase()} queda como está.`}
      boton="Crear borrador"
      ocupado={ocupado}
      apagado={!referencia.trim()}
      error={general}
      alConfirmar={() =>
        void enviar({ ...datos, version: oferta.version }, (clave) => volverAOfrecer(slug, oferta, datos, clave))
      }
      alCerrar={alCerrar}
    >
      <Campo id="referencia" rotulo="Referencia nueva" error={de("referencia")}>
        {(atributos) => (
          <input
            {...atributos}
            value={referencia}
            maxLength={40}
            autoComplete="off"
            onChange={alCambiar(setReferencia)}
          />
        )}
      </Campo>
      <Campo id="operacion" rotulo="Operación">
        {({ id }) => (
          <div id={id} className={`${p.seg} ${d.opciones}`} role="radiogroup" aria-label="Operación">
            {(["venta", "alquiler"] as const).map((o) => (
              <label key={o}>
                <input type="radio" name="operacion" checked={operacion === o} onChange={() => setOperacion(o)} />
                {o === "venta" ? "Venta" : "Alquiler"}
              </label>
            ))}
          </div>
        )}
      </Campo>
      <p className={d.nota}>El precio y el permiso del propietario no se copian.</p>
    </Ventana>
  );
}

/** Lleva las ventanas y el resultado de cada acción a todo el detalle. */
export function Operar({ children, ...contexto }: Contexto & { children: ReactNode }) {
  const router = useRouter();
  const [abierta, setAbierta] = useState<Abierta>();
  const [conflicto, setConflicto] = useState<Estado["conflicto"]>();
  const [listo, setListo] = useState<{ texto: string; vez: number }>();
  const intentos = useRef(new Map<Accion | "importe", Intentos>());
  const enDuda = useRef(false);
  const { slug, oferta } = contexto;
  const accion = typeof abierta === "string" ? abierta : abierta && "importe";

  const HECHO: Record<Accion | "importe", string> = {
    reservar: "Reservada",
    liberar: "Reserva liberada",
    cerrar: oferta.operacion === "venta" ? "Venta registrada" : "Alquiler registrado",
    importe: "Importe guardado",
    reofertar: "Borrador creado",
  };
  const alResponder = (r: Respuesta) => {
    enDuda.current = false;
    setAbierta(undefined);
    if (!accion) return;
    if (r.tipo === "hecho" && r.referencia) {
      router.push(`/panel/${slug}/propiedad/${r.referencia}?aviso=copiada`);
      return;
    }
    if (r.tipo === "hecho") setListo((antes) => ({ texto: HECHO[accion], vez: (antes?.vez ?? 0) + 1 }));
    else setConflicto(accion);
    router.refresh();
  };
  const alCerrar = () => {
    setAbierta(undefined);
    // Un pedido quedó sin confirmar: la página se vuelve a leer para mostrar si se hizo.
    if (enDuda.current) router.refresh();
    enDuda.current = false;
  };
  const envio: Envio = {
    intentos: () => {
      const clave = accion ?? "importe";
      const actual = intentos.current.get(clave) ?? crearIntentos();
      intentos.current.set(clave, actual);
      return actual;
    },
    alResponder,
    alDudar: () => {
      enDuda.current = true;
    },
  };
  const comunes = { contexto, envio, alCerrar };
  return (
    <ContextoDeOperar
      value={{
        ...contexto,
        conflicto,
        abrir: (ventana) => {
          setConflicto(undefined);
          setAbierta(ventana);
        },
      }}
    >
      {children}
      {abierta === "reservar" && <Reservar {...comunes} />}
      {abierta === "liberar" && <Liberar {...comunes} />}
      {abierta === "cerrar" && <Cerrar {...comunes} />}
      {abierta === "reofertar" && <Reofertar {...comunes} />}
      {typeof abierta === "object" && <Importe {...comunes} cierre={abierta.importe} vigente={abierta.vigente} />}
      {listo && (
        <p key={listo.vez} className={p.listo} role="status">
          {listo.texto}
        </p>
      )}
    </ContextoDeOperar>
  );
}

/** Otra persona llegó antes: no se hizo nada y la página ya muestra cómo quedó. */
export function AvisoDeConflicto({ siNo }: { siNo?: ReactNode }) {
  const { conflicto, oferta } = usarOperar();
  if (!conflicto) return siNo;
  if (conflicto === "reservar" && oferta.disponibilidad === "reservada") {
    return (
      <Aviso titulo="Otra persona la reservó antes">
        <p>Tu reserva no se hizo. Así quedó la propiedad.</p>
      </Aviso>
    );
  }
  return (
    <Aviso titulo="Otra persona cambió esta propiedad">
      <p>No se guardó nada. Así quedó: revisala y decidí de nuevo.</p>
    </Aviso>
  );
}

export function BotonDeImporte({ cierre, vigente }: { cierre: Sobre; vigente?: string }) {
  const { abrir } = usarOperar();
  return (
    <button
      type="button"
      className={`${p.btn} ${p.sec} ${d.boton}`}
      onClick={() => abrir({ importe: cierre, ...(vigente && { vigente }) })}
    >
      {vigente ? "Corregir importe" : "Cargar importe"}
    </button>
  );
}

export type Enlace = { texto: string; detalle: string; href: string; icono: "editar" | "aprobar" | "foto" };

/** Una sola acción va en un botón; más de una, en «Acciones». */
export function Acciones({ acciones, enlaces }: { acciones: readonly Accion[]; enlaces: readonly Enlace[] }) {
  const { abrir, oferta } = usarOperar();
  const desplegable = useRef<HTMLDetailsElement>(null);
  const venta = oferta.operacion === "venta";
  const reservada = oferta.disponibilidad === "reservada";
  const TEXTOS: Record<Accion, { texto: string; detalle: string; clase?: string | undefined }> = {
    reservar: { texto: "Reservar", detalle: "Deja de ofrecerse" },
    cerrar: {
      texto: venta ? "Registrar la venta" : "Registrar el alquiler",
      detalle: reservada
        ? "Termina la reserva y cierra la propiedad"
        : `Si ya se ${venta ? "vendió" : "alquiló"} y no estaba reservada`,
    },
    liberar: {
      texto: "Liberar la reserva",
      detalle: oferta.visibilidad === "oculta" ? "Sigue oculta" : "Vuelve a estar disponible",
      clase: d.peligro,
    },
    reofertar: { texto: "Volver a ofrecer", detalle: "Crea un borrador con otra referencia" },
  };
  const [unica] = acciones;
  const [enlace] = enlaces;
  if (acciones.length + enlaces.length === 0) return null;
  if (acciones.length + enlaces.length === 1) {
    if (unica) {
      return (
        <button type="button" className={p.btn} onClick={() => abrir(unica)}>
          {TEXTOS[unica].texto}
        </button>
      );
    }
    return (
      enlace && (
        <Link className={p.btn} href={enlace.href}>
          <Icono nombre={enlace.icono} /> {enlace.texto}
        </Link>
      )
    );
  }
  return (
    <details ref={desplegable} className={`${p.acciones} ${r.decidir}`}>
      <summary className={p.btn}>
        Acciones <Icono nombre="abajo" />
      </summary>
      <div className={`${p.desp} ${r.arriba}`}>
        {acciones.map((a) => (
          <button
            key={a}
            type="button"
            onClick={() => {
              if (desplegable.current) desplegable.current.open = false;
              abrir(a);
            }}
          >
            <b className={TEXTOS[a].clase}>{TEXTOS[a].texto}</b>
            <small>{TEXTOS[a].detalle}</small>
          </button>
        ))}
        {enlaces.map((e) => (
          <Link key={e.href} href={e.href}>
            <b>
              <Icono nombre={e.icono} /> {e.texto}
            </b>
            <small>{e.detalle}</small>
          </Link>
        ))}
      </div>
    </details>
  );
}
