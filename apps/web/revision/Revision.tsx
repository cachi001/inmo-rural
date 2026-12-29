"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { type ReactNode, useEffect, useRef, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { dia } from "../comun/fechas";
import { crearIntentos, type Intentos } from "../comun/intento";
import type { Acceso } from "../ingreso/consultarSesion";
import { decidirRevision, guardarPermiso } from "./acciones";
import { type Accion, antesDePublicar, FRACCION, hoy, type Permiso, queCompletar, type Respuesta } from "./datos";
import { AntesDePublicar, Aviso, Estado } from "./Partes";
import e from "./revision.module.css";

export type Props = {
  slug: string;
  perfil: Acceso["perfil"];
  oferta: { id: string; version: number; referencia: string; oculta?: boolean; reservada?: boolean };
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
  enviar: "Enviada a revisión",
  rechazar: "Devuelta a borrador",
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
          <label htmlFor="motivo">Motivo</label>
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

function Desplegable({
  titulo,
  opciones,
}: {
  titulo: string;
  opciones: { texto: string; detalle: string; apagada?: boolean; hacer: () => void }[];
}) {
  const desplegable = useRef<HTMLDetailsElement>(null);
  return (
    <details ref={desplegable} className={`${p.acciones} ${e.decidir}`}>
      <summary className={p.btn}>
        {titulo} <Icono nombre="abajo" />
      </summary>
      <div className={`${p.desp} ${e.desp} ${e.arriba}`}>
        {opciones.map((o) => (
          <button
            key={o.texto}
            type="button"
            disabled={o.apagada}
            onClick={() => {
              if (desplegable.current) desplegable.current.open = false;
              o.hacer();
            }}
          >
            <b>{o.texto}</b>
            <small>{o.detalle}</small>
          </button>
        ))}
      </div>
    </details>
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
        <label htmlFor="evidencia">Constancia</label>
        <input
          id="evidencia"
          value={evidencia}
          maxLength={500}
          required
          placeholder="Por ejemplo, folio 17 firmado por el propietario"
          onChange={(evento) => setEvidencia(evento.target.value)}
        />
      </div>
      <div className={p.field}>
        <label htmlFor="fecha">Fecha en que se confirmó</label>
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
  const { slug, perfil, oferta, revision, faltantes } = props;
  const router = useRouter();
  const intentos = useRef<Intentos>(undefined);
  const [ocupado, setOcupado] = useState(false);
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
  const sinFraccion = faltantes?.includes(FRACCION) ?? false;
  const enDatos = faltantes?.filter((f) => f !== FRACCION) ?? [];
  const editar = `/panel/${slug}/propiedad/${oferta.referencia}/editar`;

  /** Repite la clave mientras el pedido no se resolvió; si cambia lo que se manda, usa otra. */
  const enviar = async (cuerpo: unknown, pedir: (clave: string) => Promise<Respuesta>): Promise<Respuesta> => {
    intentos.current ??= crearIntentos();
    setOcupado(true);
    let r: Respuesta;
    try {
      r = await pedir(intentos.current.para(cuerpo).clave);
    } catch {
      // Un corte de red: no se sabe si llegó, así que se reintenta con la misma clave.
      r = { tipo: "error", mensaje: "No pudimos confirmar el cambio. Reintentá: no se va a repetir.", repetible: true };
    } finally {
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
    router.refresh();
  };

  const decidir = async (accion: Accion) => {
    if (ocupado) return;
    const texto = accion === "rechazar" || accion === "reemplazar_borrador" ? motivo : "";
    const cuerpo = { accion, texto, revision: revision.id, version: oferta.version };
    const r = await enviar(cuerpo, (clave) =>
      decidirRevision(slug, { id: oferta.id, version: oferta.version }, revision.id, accion, texto, clave),
    );
    if (r.tipo !== "hecho") {
      setRespuesta(r);
      if (r.tipo !== "error") setHoja(undefined);
      return;
    }
    if (accion === "aprobar") {
      const aviso = oferta.reservada ? "reservada" : oferta.oculta ? "aprobada" : "publicada";
      router.push(`/panel/${slug}/propiedad/${oferta.referencia}?aviso=${aviso}`);
      return;
    }
    terminar(LISTO[accion] ?? "Listo");
  };

  const darPermiso = async (datos: { decision: Permiso["decision"]; evidencia: string; fecha: string }) => {
    if (ocupado) return;
    setErrorDePermiso(undefined);
    const r = await enviar({ ...datos, revision: revision.id, version: oferta.version }, (clave) =>
      guardarPermiso(slug, { id: oferta.id, version: oferta.version }, revision.id, datos, clave),
    );
    if (r.tipo === "hecho") terminar("Permiso guardado");
    else if (r.tipo === "error") setErrorDePermiso(r.mensaje);
    else setRespuesta(r);
  };

  const recargar = () => {
    setRespuesta(undefined);
    router.refresh();
  };

  let acciones: ReactNode = null;
  if (respuesta?.tipo === "conflicto") {
    acciones = (
      <button type="button" className={p.btn} onClick={recargar}>
        Volver a cargar
      </button>
    );
  } else if (respuesta?.tipo === "sin_servicio" || faltantes === undefined) {
    acciones = (
      <button type="button" className={p.btn} onClick={recargar}>
        Reintentar
      </button>
    );
  } else if (revision.estado === "en_revision" && encargado) {
    acciones = (
      <Desplegable
        titulo="Decidir"
        opciones={[
          {
            texto: "Aprobar y publicar",
            detalle: faltan
              ? "Faltan datos"
              : autorizada
                ? oferta.reservada
                  ? "Se actualizan los datos y sigue reservada"
                  : "Queda publicada con estos datos"
                : "Falta el permiso del propietario",
            apagada: faltan || !autorizada || ocupado,
            hacer: () => void decidir("aprobar"),
          },
          {
            texto: "Devolver",
            detalle: autorizada || bloqueada ? "Vuelve a borrador con tu motivo" : "Vuelve a borrador; el permiso se da al corregirla",
            apagada: ocupado,
            hacer: () => {
              setRespuesta(undefined);
              setHoja("devolver");
            },
          },
        ]}
      />
    );
  } else if (revision.estado === "en_revision" && participa) {
    acciones = <span className={`${p.muted} ${p.small}`}>La aprueba el encargado</span>;
  } else if (revision.estado === "borrador" && encargado) {
    acciones = (
      <Desplegable
        titulo="Acciones"
        opciones={[
          {
            texto: "Enviar a revisión",
            detalle: bloqueada
              ? "El propietario no autorizó"
              : faltan
                ? sinFraccion && enDatos.length === 0
                  ? "Falta confirmar la fracción"
                  : "Completá lo que falta"
                : "Después la aprobás vos",
            apagada: faltan || bloqueada || ocupado,
            hacer: () => void decidir("enviar"),
          },
          {
            texto: "Tomar el borrador",
            detalle: "Cerrás este borrador y seguís con una copia a tu nombre",
            apagada: ocupado,
            hacer: () => {
              setRespuesta(undefined);
              setHoja("tomar");
            },
          },
        ]}
      />
    );
  } else if (revision.estado === "borrador" && participa) {
    acciones = (
      <button
        type="button"
        className={p.btn}
        disabled={faltan || bloqueada || ocupado}
        title={bloqueada ? "El propietario no autorizó" : faltan ? "Completá lo que falta" : undefined}
        onClick={() => void decidir("enviar")}
      >
        {ocupado ? "Enviando…" : "Enviar a revisión"}
      </button>
    );
  } else if (revision.estado === "rechazada" && participa) {
    acciones = (
      <Link className={p.btn} href={editar}>
        Corregir datos
      </Link>
    );
  } else if (revision.estado === "aprobada" && participa) {
    acciones = (
      <Link className={p.btn} href={editar}>
        <Icono nombre="editar" /> Editar
      </Link>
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
        <p>Esperá unos segundos y volvé a intentar. Si el cambio ya se había hecho, no se repite.</p>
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
            ? "Podés aprobar los cambios. No se vuelve a ofrecer hasta que liberes la reserva."
            : "Podés corregir los datos. No se vuelve a ofrecer hasta que el encargado libere la reserva."}
        </p>
      </Aviso>,
    );
  }
  if (sinFraccion && revision.estado === "borrador" && participa) {
    avisos.push(
      <Aviso key="fraccion" titulo="Falta confirmar la fracción">
        <p>
          {encargado
            ? permiso
              ? "Confirmá en Ubicación qué se vende y su superficie. Al hacerlo hay que dar de nuevo el permiso del propietario."
              : "Confirmá en Ubicación qué se vende y su superficie. Después das el permiso del propietario."
            : "La confirma el encargado en Ubicación. Avisale: sin eso no se puede enviar."}
        </p>
        {encargado && (
          <p>
            <Link
              className={`${p.btn} ${p.sec}`}
              href={`/panel/${slug}/propiedad/${oferta.referencia}/ubicacion`}
            >
              Ir a Ubicación
            </Link>
          </p>
        )}
      </Aviso>,
    );
  }
  if (enDatos.length > 0 && revision.estado === "borrador" && participa) {
    avisos.push(
      <Aviso key="faltan" titulo="Faltan datos para enviar">
        <p>Completá {queCompletar(enDatos)}.</p>
        <p>
          <Link className={`${p.btn} ${p.sec}`} href={editar}>
            Completar datos
          </Link>
        </p>
      </Aviso>,
    );
  } else if (!sinFraccion && revision.estado === "borrador" && participa && !encargado && !permiso) {
    avisos.push(
      <Aviso key="permiso" titulo="Falta el permiso del propietario">
        <p>
          Lo da el encargado sobre este borrador. Si la enviás sin permiso, no se va a poder aprobar: pedíselo
          antes.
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

  const puedeDarPermiso = encargado && revision.estado === "borrador" && permiso?.decision !== "bloqueada";
  let cajaDePermiso: ReactNode = null;
  if (puedeDarPermiso && !permiso && sinFraccion) {
    cajaDePermiso = (
      <div className={p.box}>
        <h2>Permiso del propietario</h2>
        <p className={`${p.muted} ${p.small}`}>
          Se da después de confirmar la fracción: confirmarla más tarde lo anula.
        </p>
      </div>
    );
  } else if (puedeDarPermiso && (!permiso || cambiando)) {
    cajaDePermiso = (
      <FormularioDePermiso
        ocupado={ocupado}
        error={errorDePermiso}
        alGuardar={(datos) => void darPermiso(datos)}
        {...(cambiando && { alCancelar: () => setCambiando(false) })}
      />
    );
  } else if (permiso) {
    cajaDePermiso = (
      <PermisoDado permiso={permiso} {...(puedeDarPermiso && { alCambiar: () => setCambiando(true) })} />
    );
  }

  return (
    <>
      <Link className={p.back} href={`/panel/${slug}/propiedad/${oferta.referencia}`}>
        <Icono nombre="volver" /> Volver a {props.titulo}
      </Link>
      <div className={p.head}>
        <div>
          <h1>Revisión</h1>
          <p className={p.muted}>{props.subtitulo}</p>
        </div>
        <div className={p.row}>{acciones}</div>
      </div>
      <div className={`${p.cols} ${e.columnas}`}>
        <div>
          {avisos.length > 0 && <div className={e.avisos}>{avisos}</div>}
          {props.datos}
        </div>
        <div>
          <AntesDePublicar filas={faltantes ? antesDePublicar(faltantes, permiso, props.zona, props.lote) : undefined} />
          {cajaDePermiso}
          {props.historial}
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
