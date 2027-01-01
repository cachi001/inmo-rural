"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { type FormEvent, useEffect, useRef, useState, useTransition } from "react";

import { cargarPropiedad, guardarBorrador } from "./acciones";
import {
  armarEdicion,
  type Campos,
  diferencias,
  type Errores,
  type Extras,
  type Loteo,
  SIN_CONFIRMAR,
  TIPOS,
} from "./ficha";
import { Icono } from "./Icono";
import type { Creado, Resultado } from "./guardado";
import { CamposDeCarga } from "./CamposDeCarga";
import { confirmarGuardado, GuardadoEnSesion } from "./GuardadoEnSesion";
import { SalidaDelEditor } from "./SalidaDelEditor";
import { VistaPrevia } from "./VistaPrevia";
import ui from "./carga.module.css";
import estilos from "./panel.module.css";
import { useCorreccion } from "./correccion";
import { IndicadorDeCarga } from "./PasoCarga";

type Conflicto = Extract<Resultado, { tipo: "conflicto" }>;
type Destino = { id: string; version: number };

export function Editor({
  corregir,
  slug,
  inicial,
  extras,
  loteos = [],
  fraccionConfirmada = false,
  esBorrador = true,
  oferta,
}: {
  slug: string;
  inicial: Campos;
  corregir?: string | undefined;
  extras: Extras;
  /** Los loteos ya cargados, para el alta de un lote. */
  loteos?: readonly Loteo[];
  /** Cambiar la superficie anula esa confirmación. */
  fraccionConfirmada?: boolean;
  esBorrador?: boolean;
  /** Sin oferta es un alta. */
  oferta?: Destino;
}) {
  const router = useRouter();
  const volver = useCorreccion(corregir);
  const [campos, setCampos] = useState(inicial);
  const [base, setBase] = useState(extras);
  const [destino, setDestino] = useState(oferta);
  const [errores, setErrores] = useState<Errores>({});
  const [fallo, setFallo] = useState<string>();
  const [conflicto, setConflicto] = useState<Conflicto>();
  const [creado, setCreado] = useState<Creado>();
  /** Lo que está guardado: cambia si se descarta lo propio ante un conflicto. */
  const [guardado, setGuardado] = useState(inicial);
  const [guardando, empezar] = useTransition();
  const claves = useRef(new Map<string, string>());
  /** Lo enviado sin respuesta: si ya está guardado, el conflicto es con uno mismo. */
  const sinConfirmar = useRef<Campos[]>([]);

  const [parte, elegirParte] = useState(!!inicial.loteo);
  const [intento, setIntento] = useState(0);
  const formulario = useRef<HTMLFormElement>(null);
  const siguiente = useRef<string | undefined>(undefined);
  const nueva = !destino;
  const cartera = "/panel/" + slug;
  const propiedad = cartera + "/propiedad/" + campos.referencia.trim().toLowerCase();
  const siguientePaso = volver ? "/revision" : oferta ? "/ubicacion" : "/editar";
  const lote = campos.tipo === "lote";
  const cambiado = JSON.stringify(campos) !== JSON.stringify(guardado) || (nueva && parte !== !!guardado.loteo);

  // El foco solo se mueve al intentar guardar, nunca mientras se escribe o al salir de un campo.
  useEffect(() => {
    if (!intento) return;
    const campo = formulario.current?.querySelector<HTMLElement>('[aria-invalid="true"]:not(:disabled), [data-problema]');
    campo?.focus();
  }, [intento]);

  /** La misma intención lleva la misma clave; si cambia el contenido, cambia la clave. */
  const clave = (...intencion: unknown[]): string => {
    const firma = JSON.stringify(intencion);
    const anterior = claves.current.get(firma);
    if (anterior) return anterior;
    const otra = crypto.randomUUID();
    claves.current.set(firma, otra);
    return otra;
  };

  const cambiar = (valores: Partial<Campos>) => {
    setCampos((antes) => ({ ...antes, ...valores }));
    setErrores((antes) =>
      Object.fromEntries(Object.entries(antes).filter(([campo]) =>
        !(campo in valores) && !(campo === "importe" && valores.modo),
      )),
    );
    setFallo(undefined);
  };

  /** Al salir de un campo se avisa solo lo que está mal escrito en ese campo. */
  const revisar = (campo: keyof Errores) => {
    if (!campos[campo].trim()) return;
    const armada = armarEdicion(campos, base);
    setErrores((antes) => ({ ...antes, [campo]: "errores" in armada ? armada.errores[campo] : undefined }));
  };

  const enviar = (en: Destino | undefined, extrasDeEnvio: Extras) => {
    const armada = armarEdicion(campos, extrasDeEnvio);
    const invalidos: Errores = "errores" in armada ? armada.errores : {};
    if (nueva && lote && parte && !campos.loteo) invalidos.loteo = "Elegí un loteo o cargá uno nuevo.";
    if ("errores" in armada || invalidos.loteo) {
      setErrores(invalidos);
      setIntento((i) => i + 1);
      return;
    }
    setErrores({});
    setFallo(undefined);
    empezar(async () => {
      try {
        let resultado: Resultado;
        if (en) {
          resultado = await guardarBorrador(slug, en, campos, extrasDeEnvio, clave(en, armada.edicion));
        } else {
          const bien = [
            campos.referencia.trim().toLowerCase(),
            campos.tipo,
            ...(lote && campos.loteo ? [campos.loteo, campos.loteo_nombre.trim(), campos.numero_lote.trim()] : []),
          ];
          resultado = await cargarPropiedad(slug, campos, {
            loteo: clave("loteo", campos.loteo_nombre.trim()),
            bien: clave("bien", bien),
            oferta: clave("oferta", bien, campos.operacion),
            borrador: clave("borrador", bien, campos.operacion, armada.edicion),
          });
        }
        // Un guardado propio cuya respuesta se perdió no es «otra persona»: se sigue sobre él.
        if (resultado.tipo === "conflicto") {
          const { campos: guardado, ofertaId, version, extras: extrasNuevos } = resultado;
          if (sinConfirmar.current.some((enviado) => diferencias(guardado, enviado).length === 0)) {
            const sobre = { id: ofertaId, version };
            setDestino(sobre);
            resultado = await guardarBorrador(slug, sobre, campos, extrasNuevos, clave(sobre, armada.edicion));
          }
        }
        if (resultado.tipo === "guardado") {
          const ruta = cartera + "/propiedad/" + resultado.referencia;
          confirmarGuardado(ruta);
          setGuardado(campos);
          const ir = siguiente.current ?? ruta + siguientePaso;
          if (oferta) router.push(ir);
          else router.replace(ir);
        } else if (resultado.tipo === "conflicto") {
          setDestino({ id: resultado.ofertaId, version: resultado.version });
          setConflicto(resultado);
          setIntento((i) => i + 1);
        } else if (resultado.tipo === "invalido") {
          setErrores(resultado.errores);
          setIntento((i) => i + 1);
        } else {
          sinConfirmar.current.push(campos);
          setFallo(resultado.mensaje);
          setIntento((i) => i + 1);
          setCreado((antes) => resultado.creado ?? antes);
        }
      } catch {
        sinConfirmar.current.push(campos);
        setFallo(SIN_CONFIRMAR);
        setIntento((i) => i + 1);
      }
    });
  };

  const guardar = (ruta?: string) => {
    if (guardando || conflicto) return;
    // Un PUT, incluso idéntico, cambia la versión y deja sin efecto el pedido de difusión.
    // Las altas, las revisiones sin borrador y los intentos inciertos sí requieren confirmar.
    if (oferta && esBorrador && !cambiado && sinConfirmar.current.length === 0) {
      router.push(ruta ?? propiedad + siguientePaso);
      return;
    }
    siguiente.current = ruta;
    enviar(destino, base);
  };

  const alEnviar = (evento: FormEvent) => {
    evento.preventDefault();
    guardar();
  };

  const titulo = campos.nombre.trim() || TIPOS[campos.tipo] + " en " + campos.operacion;
  const estado = creado && nueva ? "Alta incompleta" : nueva ? "Sin guardar" : esBorrador ? "Borrador" : "Edición";
  return (
    <form ref={formulario} className={ui.carga} onSubmit={alEnviar} noValidate>
      <SalidaDelEditor cambiado={cambiado || !!conflicto || !!creado} guardando={guardando}
        conflicto={!!conflicto} guardar={guardar} descartar={(ruta) => router.push(ruta)} />
      <div className={ui.cabecera}>
        <Link href={cartera}><Icono nombre="volver" /> Propiedades</Link>
        {!nueva && <button type="button" disabled={guardando || !!conflicto} onClick={() => guardar(cartera)}>
          <Icono nombre="guardar" /> Guardar y salir
        </button>}
      </div>
      <div className={ui.titulo}>
        <h1>{nueva ? "Nueva propiedad" : titulo}</h1>
        <span className={ui.estado}>{estado}</span>
        <span className={ui.avance} role="status">
          {guardando ? "Guardando…" : fallo ? "Guardado sin confirmar" : !nueva && (
            cambiado ? "Cambios sin guardar" : <GuardadoEnSesion ruta={propiedad} />
          )}
        </span>
      </div>
      <IndicadorDeCarga base={nueva ? undefined : propiedad} actual="Datos" />
      {fallo && (
        <div className={`${estilos.alerta} ${estilos.falla}`} data-problema tabIndex={-1} role="alert">
          <h2>
            <Icono nombre="alerta" /> Revisá el guardado
          </h2>
          <p>{fallo}</p>
        </div>
      )}
      {conflicto && (
        <div className={`${estilos.alerta} ${estilos.aviso}`} data-problema tabIndex={-1} role="alert">
          <h2>
            <Icono nombre="alerta" /> Otra persona guardó cambios mientras editabas
          </h2>
          <p>Lo que escribiste sigue acá. Compará antes de guardar.</p>
          <table className={estilos.tabla}>
            <thead>
              <tr>
                <th>Campo</th>
                <th>Guardado ahora</th>
                <th>Lo tuyo</th>
              </tr>
            </thead>
            <tbody>
              {diferencias(conflicto.campos, campos).map((d) => (
                <tr key={d.campo}>
                  <td>{d.campo}</td>
                  <td data-rotulo="Guardado ahora">{d.guardado}</td>
                  <td data-rotulo="Lo tuyo">{d.mio}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <details className={estilos.acciones}>
            <summary className={estilos.btn}>
              <Icono nombre="guardar" /> Elegir qué guardar <Icono nombre="abajo" />
            </summary>
            <div className={estilos.desp}>
              <button
                type="button"
                disabled={guardando}
                onClick={() => {
                  setBase(conflicto.extras);
                  setConflicto(undefined);
                  enviar({ id: conflicto.ofertaId, version: conflicto.version }, conflicto.extras);
                }}
              >
                <b>
                  <Icono nombre="tilde" /> Guardar lo mío
                </b>
                <small>Reemplaza lo que guardó la otra persona</small>
              </button>
              <button
                type="button"
                disabled={guardando}
                onClick={() => {
                  setCampos(conflicto.campos);
                  setGuardado(conflicto.campos);
                  sinConfirmar.current = [];
                  setCreado(undefined);
                  setBase(conflicto.extras);
                  setErrores({});
                  setConflicto(undefined);
                }}
              >
                <b>
                  <Icono nombre="deshacer" /> Quedarme con lo guardado
                </b>
                <small>Descarta mis cambios</small>
              </button>
            </div>
          </details>
        </div>
      )}
      <div className={ui.columnas}>
        <section className={ui.ficha}>
          <fieldset className={ui.formulario} disabled={guardando || !!conflicto} aria-label="Datos de la propiedad">
            <CamposDeCarga
              campos={campos} errores={errores} cambiar={cambiar} revisar={revisar}
              alta={nueva} identidadFija={!nueva || !!creado} operacionFija={!nueva || creado === "oferta"}
              parte={parte} elegirParte={elegirParte} loteos={loteos}
              fraccion={fraccionConfirmada ? guardado.ofrecida : undefined}
            />
          </fieldset>
          <div className={ui.acciones}>
            {nueva
              ? <button type="button" className={ui.secundario} disabled={guardando || !!conflicto}
                  onClick={() => guardar(cartera)}>Guardar y salir</button>
              : <Link className={ui.secundario} href={propiedad}><Icono nombre="volver" /> Atrás</Link>}
            <button type="submit" className={ui.primario} disabled={guardando || !!conflicto}>
              {guardando ? "Guardando…" : nueva ? "Crear borrador y seguir" : volver ? "Guardar y volver a revisión" : "Guardar y continuar"}
              <Icono nombre="seguir" />
            </button>
          </div>
        </section>
        <VistaPrevia campos={campos} propiedad={nueva ? undefined : propiedad} borrador={nueva || esBorrador} />
      </div>
    </form>
  );
}
