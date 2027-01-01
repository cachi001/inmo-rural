"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { type ReactNode, type RefObject, useEffect, useRef, useState, useTransition } from "react";

import { IndicadorDeCarga } from "../cartera/PasoCarga";
import { GuardadoEnSesion } from "../cartera/GuardadoEnSesion";
import { type Campos, CAMPOS_VACIOS } from "../cartera/ficha";
import { VistaPrevia } from "../cartera/VistaPrevia";
import ui from "../cartera/carga.module.css";
import { Pendientes, porCorregir, ResumenFinal } from "./ResumenFinal";
import s from "./final.module.css";
import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { useActualizacionPendiente } from "../cartera/useActualizacionPendiente";
import { dia } from "../comun/fechas";
import { crearIntentos, type Intentos } from "../comun/intento";
import type { Acceso } from "../ingreso/consultarSesion";
import { decidirRevision, guardarPermiso } from "./acciones";
import { type Accion, hoy, type Permiso, type Respuesta } from "./datos";
import { Aviso, Estado } from "./Partes";
import e from "./revision.module.css";

export type Props = {
  campos?: Campos;
  fotos?: readonly string[];
  solicitado?: boolean;
  desfasada?: boolean;
  slug: string;
  perfil: Acceso["perfil"];
  oferta: { id: string; version: number; referencia: string; cerrada?: boolean; oculta?: boolean; reservada?: boolean };
  revision: { id: string; estado: string; autorizacion?: Permiso };
  titulo: string;
  subtitulo: string;
  /** Sin faltantes, la regla RN08 no respondió. */
  faltantes: readonly string[] | undefined;
  devolucion?: { quien: string; motivo?: string };
  /** Si la revisión tiene una zona marcada en el mapa. */
  zona?: boolean;
  /** Un lote se publica con la fracción confirmada (C-15). */
  lote?: boolean;
  datos: ReactNode;
  historial: ReactNode;
};

type Hoja = "devolver" | "tomar";
const LISTO: Partial<Record<Accion, string>> = {
  pedir_difusion: "Pedido registrado en la bandeja del encargado",
  enviar: "Enviada a revisión",
  rechazar: "Ficha devuelta para corregir",
  reemplazar_borrador: "Borrador tomado",
};

/** Ventana del motivo: centrada en la computadora y desde abajo en el celular. */
function VentanaDeMotivo({
  titulo,
  texto,
  boton,
  peligro,
  ocupado,
  error,
  motivo,
  alEscribir,
  alConfirmar,
  alCerrar,
}: {
  titulo: string;
  texto: string;
  boton: string;
  peligro?: true;
  ocupado: boolean;
  error: string | undefined;
  motivo: string;
  alEscribir: (texto: string) => void;
  alConfirmar: () => void;
  alCerrar: () => void;
}) {
  const ventana = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const actual = ventana.current;
    if (actual && !actual.open) {
      if (typeof actual.showModal === "function") actual.showModal();
      else actual.setAttribute("open", "");
    }
  }, []);
  return (
    <dialog
      ref={ventana}
      className={e.hoja}
      aria-labelledby="titulo-hoja"
      onCancel={(evento) => {
        evento.preventDefault();
        if (!ocupado) alCerrar();
      }}
    >
      <form
        onSubmit={(evento) => {
          evento.preventDefault();
          alConfirmar();
        }}
      >
        <h2 id="titulo-hoja">{titulo}</h2>
        <p className={`${p.muted} ${p.small}`}>{texto}</p>
        <div className={e.campo}>
          <label htmlFor="motivo">Motivo · Obligatorio</label>
          <textarea
            id="motivo"
            value={motivo}
            maxLength={500}
            required
            aria-invalid={error ? true : undefined}
            aria-describedby={error ? "error-hoja" : undefined}
            onChange={(evento) => alEscribir(evento.target.value)}
          />
          {error && (
            <p id="error-hoja" className={e.error} role="alert">
              {error}
            </p>
          )}
        </div>
        <div className={e.pie}>
          <button type="button" className={`${p.btn} ${p.sec}`} disabled={ocupado} onClick={alCerrar}>
            Cancelar
          </button>
          <button type="submit" className={`${p.btn} ${peligro ? e.peligro : ""}`} disabled={ocupado}>
            {ocupado ? "Un momento…" : boton}
          </button>
        </div>
      </form>
    </dialog>
  );
}

function FormularioDePermiso({
  ocupado,
  error,
  alGuardar,
  alCancelar,
}: {
  ocupado: boolean;
  error: string | undefined;
  alGuardar: (permiso: { decision: Permiso["decision"]; evidencia: string; fecha: string }) => void;
  alCancelar?: () => void;
}) {
  const [decision, setDecision] = useState<Permiso["decision"]>("autorizada");
  const [evidencia, setEvidencia] = useState("");
  const [fecha, setFecha] = useState(hoy);
  return (
    <form
      className={`${p.box} ${e.permiso}`}
      onSubmit={(evento) => {
        evento.preventDefault();
        alGuardar({ decision, evidencia, fecha });
      }}
    >
      <h2>Permiso del propietario</h2>
      <p className={`${p.muted} ${p.small} ${e.aparte}`}>
        Sin permiso no se puede publicar. Si después se cambian los datos, el contorno o la fracción, hay que
        confirmarlo de nuevo.
      </p>
      <fieldset className={p.seg} aria-label="Decisión del propietario">
        {(
          [
            ["autorizada", "Autoriza publicar"],
            ["bloqueada", "No autoriza"],
          ] as const
        ).map(([valor, texto]) => (
          <label key={valor}>
            <input
              type="radio"
              name="decision"
              value={valor}
              checked={decision === valor}
              onChange={() => setDecision(valor)}
            />
            {texto}
          </label>
        ))}
      </fieldset>
      <div className={p.field}>
        <label htmlFor="evidencia">Constancia · Obligatoria</label>
        <input
          id="evidencia"
          value={evidencia}
          maxLength={500}
          required
          placeholder="Ej. Folio 17 firmado"
          onChange={(evento) => setEvidencia(evento.target.value)}
        />
      </div>
      <div className={p.field}>
        <label htmlFor="fecha">Fecha de confirmación · Obligatoria</label>
        <input
          id="fecha"
          type="date"
          value={fecha}
          max={hoy()}
          required
          onChange={(evento) => setFecha(evento.target.value)}
        />
      </div>
      {decision === "bloqueada" && (
        <p className={`${p.muted} ${p.small} ${e.aparte}`}>
          Si no autoriza, esta revisión no se va a poder publicar ni cambiar de decisión.
        </p>
      )}
      {error && (
        <p className={`${e.error} ${e.aparte}`} role="alert">
          {error}
        </p>
      )}
      <div className={p.row}>
        <button type="submit" className={`${p.btn} ${p.sec} ${e.ancho}`} disabled={ocupado}>
          {ocupado ? "Guardando…" : "Guardar permiso"}
        </button>
        {alCancelar && (
          <button type="button" className={`${p.btn} ${p.sec} ${e.ancho}`} disabled={ocupado} onClick={alCancelar}>
            Cancelar
          </button>
        )}
      </div>
    </form>
  );
}

function PermisoDado({
  permiso,
  alCambiar,
}: {
  permiso: Permiso;
  alCambiar?: () => void;
}) {
  const si = permiso.decision === "autorizada";
  return (
    <div className={p.box}>
      <h2>Permiso del propietario</h2>
      <ul className={e.chk}>
        <li>
          <span>Autoriza publicar</span>
          <Estado tono={si ? "ok" : "no"}>{si ? "Sí" : "No"}</Estado>
        </li>
      </ul>
      <p className={`${p.muted} ${p.small}`}>
        {permiso.evidencia} · {dia(permiso.confirmada_en)}
      </p>
      {alCambiar && (
        <button type="button" className={`${p.btn} ${p.sec} ${e.ancho} ${e.nota}`} onClick={alCambiar}>
          Corregir el permiso
        </button>
      )}
    </div>
  );
}

export function Revision(props: Props) {
  // Al confirmar, cambia la versión de la oferta y se reinician los formularios.
  // Solo la intención de enfocar el resultado de este envío sobrevive a ese cambio.
  const envioPropio = useRef(false);
  const router = useRouter();
  const releyendo = useRef(false);
  const cruzada = props.desfasada && props.perfil === "vendedor" && !props.oferta.cerrada
    && props.revision.estado === "borrador" && props.revision.autorizacion?.decision === "autorizada";
  useEffect(() => {
    // El permiso se puede registrar entre dos lecturas. Una sola consulta nueva,
    // sin enviar ni habilitar nada hasta que la ficha completa sea consistente.
    if (cruzada && !releyendo.current) router.refresh();
    releyendo.current = Boolean(cruzada);
  }, [cruzada, router]);
  return <VersionDeRevision key={props.oferta.version} {...props} envioPropio={envioPropio} />;
}

function VersionDeRevision(props: Props & { envioPropio: RefObject<boolean> }) {
  const { slug, perfil, oferta, revision, faltantes } = props;
  const router = useRouter();
  const intentos = useRef<Intentos>(undefined);
  const [procesando, setOcupado] = useState(false);
  const [actualizando, actualizar] = useTransition();
  const ocupado = procesando || actualizando;
  const [hoja, setHoja] = useState<Hoja>();
  const [motivo, setMotivo] = useState("");
  const [respuesta, setRespuesta] = useState<Respuesta>();
  const [errorDePermiso, setErrorDePermiso] = useState<string>();
  const [cambiando, setCambiando] = useState(false);
  const [listo, setListo] = useState<{ texto: string; vez: number }>();

  const encargado = perfil === "encargado";
  const participa = perfil !== "colaborador";
  const faltan = faltantes === undefined || faltantes.length > 0;
  const permiso = revision.autorizacion;
  const autorizada = permiso?.decision === "autorizada";
  const bloqueada = permiso?.decision === "bloqueada";
  const base = `/panel/${slug}/propiedad/${oferta.referencia}`;
  const borrador = revision.estado === "borrador";
  const enviada = revision.estado === "en_revision";
  const editable = borrador && !oferta.cerrada;
  const solicitado = editable && !permiso && !!props.solicitado;
  const pendientes = porCorregir(faltantes ?? [], encargado);
  const pasos = faltantes ? pendientes.map((p) => p.paso) : ["Datos", "Ubicación", "Fotos"];
  const corregible = pendientes.find((p) => p.destino)?.destino;
  const fotos = props.fotos ?? [];
  const campos = props.campos ?? { ...CAMPOS_VACIOS, nombre: props.titulo, referencia: oferta.referencia };
  const permisoAbierto = useRef<HTMLDivElement>(null);
  const alerta = useRef<HTMLDivElement>(null);
  const resultado = useRef<HTMLHeadingElement>(null);
  const { envioPropio } = props;
  useEffect(() => {
    if (!enviada || !envioPropio.current || !resultado.current) return;
    envioPropio.current = false;
    if (window.matchMedia("(max-width: 899px)").matches) {
      resultado.current.focus({ preventScroll: true });
      resultado.current.scrollIntoView({ block: "start" });
    }
  }, [enviada, envioPropio]);
  useEffect(() => {
    if (respuesta && !hoja) alerta.current?.scrollIntoView({ block: "center" });
  }, [respuesta, hoja]);
  useEffect(() => {
    if (cambiando) permisoAbierto.current?.querySelector<HTMLInputElement>('input[name="decision"]:checked')?.focus();
  }, [cambiando]);
  const editar = `/panel/${slug}/propiedad/${oferta.referencia}/editar`;

  /** Repite la clave mientras el pedido no se resolvió; si cambia lo que se manda, usa otra. */
  const enviando = useRef(false);
  const enviar = async (cuerpo: unknown, pedir: (clave: string) => Promise<Respuesta>): Promise<Respuesta> => {
    enviando.current = true;
    intentos.current ??= crearIntentos();
    setOcupado(true);
    let r: Respuesta;
    try {
      r = await pedir(intentos.current.para(cuerpo).clave);
    } catch {
      // Un corte de red: no se sabe si llegó, así que se reintenta con la misma clave.
      r = { tipo: "error", mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.", repetible: true };
    } finally {
      enviando.current = false;
      setOcupado(false);
    }
    const pendiente = r.tipo === "sin_servicio" || (r.tipo === "error" && r.repetible);
    if (!pendiente) intentos.current.cerrar();
    return r;
  };

  const terminar = (texto: string) => {
    setListo((antes) => ({ texto, vez: (antes?.vez ?? 0) + 1 }));
    setRespuesta(undefined);
    setHoja(undefined);
    setMotivo("");
    setCambiando(false);
    actualizar(() => router.refresh());
  };

  const decidir = async (accion: Accion) => {
    if (ocupado || enviando.current) return;
    const texto = accion === "rechazar" || accion === "reemplazar_borrador" ? motivo : "";
    const cuerpo = { accion, texto, revision: revision.id, version: oferta.version };
    envioPropio.current = accion === "enviar";
    const r = await enviar(cuerpo, (clave) =>
      decidirRevision(slug, { id: oferta.id, version: oferta.version }, revision.id, accion, texto, clave),
    );
    if (r.tipo !== "hecho") {
      envioPropio.current = false;
      setRespuesta(r);
      if (r.tipo !== "error") setHoja(undefined);
      return;
    }

    terminar(LISTO[accion] ?? "Cambios aprobados");
  };

  const darPermiso = async (datos: { decision: Permiso["decision"]; evidencia: string; fecha: string }) => {
    if (ocupado || enviando.current) return;
    setErrorDePermiso(undefined);
    const r = await enviar({ ...datos, revision: revision.id, version: oferta.version }, (clave) =>
      guardarPermiso(slug, { id: oferta.id, version: oferta.version }, revision.id, datos, clave),
    );
    if (r.tipo === "hecho") terminar("Permiso guardado");
    else if (r.tipo === "error") setErrorDePermiso(r.mensaje);
    else setRespuesta(r);
  };

  const recargar = () => {
    setCambiando(false);
    actualizar(() => { setRespuesta(undefined); router.refresh(); });
  };

  const sinServicio = respuesta?.tipo === "sin_servicio" || faltantes === undefined;
  const conflicto = respuesta?.tipo === "conflicto";
  useActualizacionPendiente(solicitado && !encargado && !ocupado && !cambiando && !hoja && !conflicto);
  const volver = <Link className={ui.secundario} href={base + "/fotos"}><Icono nombre="volver" /> Atrás</Link>;
  const registrar = () => { setErrorDePermiso(undefined); setCambiando(true); };
  const abrirHoja = (tipo: Hoja) => {
    setMotivo("");
    setRespuesta(undefined);
    setHoja(tipo);
  };
  let acciones: ReactNode = null;
  if (conflicto || sinServicio) {
    acciones = <button type="button" className={ui.primario} disabled={ocupado} onClick={recargar}>
      {conflicto ? "Volver a cargar" : "Reintentar"}
    </button>;
  } else if (oferta.cerrada) {
    acciones = <Link className={ui.secundario} href={"/panel/" + slug}>Volver a Propiedades</Link>;
  } else if (enviada && encargado) {
    acciones = (
      <>
        <button type="button" disabled={ocupado} className={ui.secundario} onClick={() => abrirHoja("devolver")}>
          Devolver
        </button>
        <button type="button" className={ui.primario} disabled={faltan || !autorizada || ocupado}
          onClick={() => void decidir("aprobar")}>
          {oferta.oculta || oferta.reservada ? "Aprobar cambios" : "Aprobar y publicar"} <Icono nombre="tilde" />
        </button>
      </>
    );
  } else if (editable && !cambiando) {
    acciones = (
      <>
        {volver}
        {corregible ? (
          <Link href={base + corregible} className={ui.primario}>Resolver pendiente <Icono nombre="seguir" /></Link>
        ) : faltan || !participa || bloqueada || (solicitado && !encargado) ? (
          <button type="button" className={ui.secundario} disabled={ocupado} onClick={recargar}>Actualizar estado</button>
        ) : autorizada ? (
          <button type="button" className={ui.primario} disabled={ocupado} onClick={() => void decidir("enviar")}>
            {ocupado ? "Enviando…" : "Enviar a revisión"} <Icono nombre="seguir" />
          </button>
        ) : encargado ? (
          <button type="button" className={ui.primario} disabled={ocupado} onClick={registrar}>
            Registrar permiso <Icono nombre="candado" />
          </button>
        ) : (
          <button type="button" className={ui.primario} disabled={ocupado} onClick={() => void decidir("pedir_difusion")}>
            {ocupado ? "Pidiendo…" : "Pedir permiso"} <Icono nombre="seguir" />
          </button>
        )}
      </>
    );
  } else if (revision.estado === "rechazada" && participa) {
    acciones = <Link className={ui.primario} href={editar + "?corregir=datos"}>Corregir datos</Link>;
  } else if (!cambiando) {
    acciones = (
      <>
        <Link className={ui.secundario} href={"/panel/" + slug}>Volver a Propiedades</Link>
        {revision.estado === "aprobada" && participa && <Link className={ui.primario} href={editar}>Editar</Link>}
        {enviada && <button type="button" className={ui.primario} disabled={ocupado} onClick={recargar}>Actualizar estado</button>}
      </>
    );
  }

  const avisos: ReactNode[] = [];
  if (respuesta?.tipo === "conflicto") {
    avisos.push(
      <Aviso key="conflicto" titulo="Otra persona cambió esta propiedad">
        <p>No se guardó nada. Volvé a cargar para ver cómo quedó y decidir de nuevo.</p>
      </Aviso>,
    );
  } else if (respuesta?.tipo === "sin_servicio" || faltantes === undefined) {
    avisos.push(
      <Aviso key="servicio" titulo="No pudimos comprobar los datos">
        <p>Sin comprobar. Esperá unos segundos y volvé a intentar. Si el cambio ya se había hecho, no se repite.</p>
      </Aviso>,
    );
  } else if (respuesta?.tipo === "error" && !hoja) {
    avisos.push(
      <Aviso key="error" titulo="No se hizo el cambio" tono="falla">
        <p>{respuesta.mensaje}</p>
      </Aviso>,
    );
  }
  if (oferta.reservada && revision.estado !== "aprobada") {
    avisos.push(
      <Aviso key="reservada" titulo="Está reservada">
        <p>
          {encargado
            ? "Se actualizan los datos y sigue reservada. No se vuelve a ofrecer hasta que liberes la reserva."
            : "Podés corregir los datos. No se vuelve a ofrecer hasta que el encargado libere la reserva."}
        </p>
      </Aviso>,
    );
  }
  if (revision.estado === "borrador" && permiso?.decision === "bloqueada") {
    avisos.push(
      <Aviso key="bloqueada" titulo="El propietario no autorizó">
        <p>
          {encargado
            ? "Esta revisión no se puede enviar ni publicar. Para volver a pedir el permiso, tomá el borrador."
            : "Esta revisión no se puede enviar ni publicar. Si el propietario cambia de idea, avisale al encargado."}
        </p>
      </Aviso>,
    );
  }
  if (revision.estado === "en_revision" && encargado && !autorizada) {
    avisos.push(
      bloqueada ? (
        <Aviso key="sin-permiso" titulo="El propietario no autorizó">
          <p>No se puede aprobar. Devolvela con el motivo.</p>
        </Aviso>
      ) : (
        <Aviso key="sin-permiso" titulo="Falta el permiso del propietario">
          <p>
            Se envió sin permiso, y ya no se puede agregar. Devolvela: cuando se corrijan los datos y se guarde el
            borrador, ahí se da el permiso y se vuelve a enviar.
          </p>
        </Aviso>
      ),
    );
  }
  if (revision.estado === "en_revision" && !encargado) {
    avisos.push(
      <Aviso key="enviada" titulo="Enviada a revisión" tono="bien">
        <p>Mientras la revisan no se puede editar. Si la devuelven, vas a ver el motivo acá.</p>
      </Aviso>,
    );
  }
  if (revision.estado === "rechazada") {
    avisos.push(
      <Aviso key="devuelta" titulo={`La devolvió ${props.devolucion?.quien ?? "el encargado"}`}>
        {props.devolucion?.motivo && <p>«{props.devolucion.motivo}»</p>}
        <p>Para darle el permiso o enviarla otra vez, corregí los datos y guardá el borrador.</p>
      </Aviso>,
    );
  }
  if (revision.estado === "aprobada") {
    avisos.push(
      <Aviso key="publicada" titulo={oferta.oculta ? "Aprobada, pero oculta" : "Publicada"} tono="bien">
        <p>Si se edita, lo publicado no cambia hasta que se apruebe la versión nueva.</p>
      </Aviso>,
    );
  }

  const puedeRegistrar = encargado && editable && !bloqueada && !faltan && !sinServicio && !conflicto;
  const estado = borrador ? "Borrador" : enviada ? "En revisión" : revision.estado === "rechazada"
    ? "Devuelta" : oferta.oculta ? "Oculta" : "Publicada";
  const titulo = borrador ? "Revisá la ficha" : enviada ? "Ficha en revisión" : "Ficha " + estado.toLowerCase();
  const detallePermiso = bloqueada ? "El propietario no autorizó" : autorizada ? "Registrado por el encargado"
    : solicitado ? "Esperando al encargado" : "Falta el permiso del propietario";
  const guia = guiaDeEnvio();
  function guiaDeEnvio() {
    if (!participa) return "Podés preparar la ficha. El vendedor o el encargado se ocupan del envío.";
    if (bloqueada) return undefined;
    if (autorizada) return "Enviar la ficha la deja en revisión. El encargado decide si se publica.";
    if (encargado) return "Registrá la autorización del propietario para esta versión antes de enviarla.";
    if (solicitado) return "El pedido ya está en la bandeja del encargado. Cuando registre el permiso, podés enviar la ficha.";
    return "Pedí el permiso al encargado. La ficha queda en borrador hasta que lo registre.";
  }
  return (
    <>
      <div className={ui.carga}>
        <div className={ui.cabecera}>
          <Link href={"/panel/" + slug}><Icono nombre="volver" /> Propiedades</Link>
          {editable && !cambiando && <Link href={"/panel/" + slug}><Icono nombre="guardar" /> Guardar y salir</Link>}
        </div>
        <div className={ui.titulo}>
          <h1>{props.titulo}</h1>
          <span className={ui.estado}>{estado}</span>
          {editable && <span className={ui.avance}><GuardadoEnSesion ruta={base} /></span>}
        </div>
        <IndicadorDeCarga actual="Revisión" base={editable ? base : undefined} pendientes={pasos} />
        <div className={ui.columnas}>
          <div>
            <section className={ui.ficha} aria-busy={ocupado}>
              <h2 ref={resultado} tabIndex={enviada ? -1 : undefined}>{titulo}</h2>
              <p className={p.muted}>{oferta.cerrada ? "Esta propiedad ya no admite cambios." :
                borrador ? "Comprobá los datos y los permisos antes de enviar." :
                enviada ? "El encargado puede aprobarla o devolverla para hacer cambios." : props.subtitulo}</p>
              <div ref={alerta} aria-live="polite">
                {avisos.length > 0 && <div className={e.avisos}>{avisos}</div>}
              </div>
              {editable && pendientes.length > 0 && <Pendientes base={base} items={pendientes} />}
              {enviada && faltantes?.length ? (
                <p className={s.nota}>Hay datos pendientes. Devolvé la ficha para corregir {pendientes.map((p) => p.texto.toLowerCase()).join(", ")}.</p>
              ) : null}
              <ResumenFinal campos={campos} base={base} editar={editable && !cambiando} pendientes={pasos}
                fotos={fotos.length} zona={props.zona} permiso={detallePermiso} autorizada={autorizada} />
              {editable && !faltan && guia && !cambiando && !conflicto && !sinServicio && (
                <p className={s.nota}><Icono nombre="candado" />{guia}</p>
              )}
              {puedeRegistrar && (
                <div ref={permisoAbierto} hidden={!cambiando}>
                  <FormularioDePermiso key={String(cambiando) + revision.id + oferta.version}
                    ocupado={ocupado} error={errorDePermiso}
                    alGuardar={(datos) => void darPermiso(datos)}
                    alCancelar={() => { setCambiando(false); setErrorDePermiso(undefined); }} />
                </div>
              )}
              {acciones && (
                <div className={editable && !cambiando ? `${ui.acciones} ${ui.avanceMovil}` : ui.acciones}>
                  {acciones}
                </div>
              )}
            </section>
            {(props.datos || props.historial || permiso || (editable && encargado)) && (
              <details className={s.detalles}>
                <summary>Detalle e historial de la ficha <Icono nombre="abajo" /></summary>
                {props.datos}
                {permiso && <PermisoDado permiso={permiso} {...(puedeRegistrar && { alCambiar: registrar })} />}
                {props.historial}
                {editable && encargado && !cambiando && (
                  <button type="button" className={ui.secundario} disabled={ocupado || conflicto} onClick={() => abrirHoja("tomar")}>
                    Tomar el borrador
                  </button>
                )}
              </details>
            )}
          </div>
          <VistaPrevia campos={campos} propiedad={base} borrador={borrador} paso="Revisión"
            portada={fotos[0] ? "/panel/" + slug + "/fotos/" + fotos[0] : undefined}
            comprobacion={{ completa: !faltan, permiso: autorizada, fotos: fotos.length }} />
        </div>
      </div>
      {hoja === "devolver" && (
        <VentanaDeMotivo
          titulo="Devolver a borrador"
          texto="Quien la envió va a ver tu motivo. Lo publicado no cambia."
          boton="Devolver"
          peligro
          ocupado={ocupado}
          error={respuesta?.tipo === "error" ? respuesta.mensaje : undefined}
          motivo={motivo}
          alEscribir={setMotivo}
          alConfirmar={() => void decidir("rechazar")}
          alCerrar={() => {
            setHoja(undefined);
            setMotivo("");
            setRespuesta(undefined);
          }}
        />
      )}
      {hoja === "tomar" && (
        <VentanaDeMotivo
          titulo="Tomar el borrador"
          texto="El borrador actual queda guardado y cerrado. Seguís con una copia a tu nombre; el permiso hay que darlo de nuevo."
          boton="Tomar el borrador"
          ocupado={ocupado}
          error={respuesta?.tipo === "error" ? respuesta.mensaje : undefined}
          motivo={motivo}
          alEscribir={setMotivo}
          alConfirmar={() => void decidir("reemplazar_borrador")}
          alCerrar={() => {
            setHoja(undefined);
            setMotivo("");
            setRespuesta(undefined);
          }}
        />
      )}
      {listo && (
        <p key={listo.vez} className={p.listo} role="status">
          {listo.texto}
        </p>
      )}
    </>
  );
}
