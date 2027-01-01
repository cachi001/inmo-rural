"use client";

import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { useActualizacionPendiente } from "../cartera/useActualizacionPendiente";
import { useCorreccion } from "../cartera/correccion";
import { PasoCarga } from "../cartera/PasoCarga";
import type { Campos } from "../cartera/ficha";
import { confirmarGuardado } from "../cartera/GuardadoEnSesion";
import { Subidas } from "./Subidas";
import { crearIntentos, type Intentos } from "../comun/intento";
import { Aviso } from "../revision/Partes";
import { cambiarPermiso, guardarOrden } from "./acciones";
import {
  type AccionDePermiso,
  type Archivo,
  DETALLES,
  esperaPorFoto,
  ETIQUETAS,
  puedeAutorizar,
  puedeRevocar,
  type Respuesta,
  SIN_CONFIRMAR,
} from "./datos";
import f from "./fotos.module.css";
import { nombreDeFoto, type Nombres, recordarNombre } from "./nombres";
import { conciliarSeleccion, hacerPortada, MAXIMO_DE_FOTOS, mover, quitar, sumar } from "./orden";

/** Dónde se guardan los cambios. Sin destino la pantalla solo muestra y ordena. */
export type Destino = {
  slug: string;
  oferta: { version: number; referencia: string };
  revision: { id: string; estado: string };
  titulo: string;
  /** Vendida, alquilada o retirada: ya no se cambia. */
  cerrada: boolean;
};

export type Props = {
  corregir?: string | undefined;
  campos?: Campos;
  archivos: readonly Archivo[];
  /** Las elegidas para la ficha, en orden. La primera es la portada. */
  fotos: readonly string[];
  /** Solo el encargado autoriza o revoca; igual lo decide la API. */
  encargada: boolean;
  destino?: Destino;
};

const TONO: Record<Archivo["estado"], string | undefined> = {
  pendiente: p.rev,
  listo: p.rev,
  autorizado: p.ok,
  revocado: p.off,
  fallido: p.off,
};

type Pedido = { archivo: Archivo; accion: AccionDePermiso };

// El orden pertenece a esta oferta y membresía. Las subidas y sus claves, solo a su revisión.
function useSeleccion({ fotos, destino }: Props) {
  const revision = destino?.revision.id;
  const deLaApi = destino?.oferta.version ?? 0;
  const [vista, setVista] = useState({ revision, version: deLaApi });
  const [orden, setOrden] = useState(fotos);
  const [guardado, setGuardado] = useState(fotos);
  const [version, setVersion] = useState(deLaApi);
  const [conflicto, setConflicto] = useState(false);
  if (vista.version !== deLaApi || vista.revision !== revision) {
    setVista({ revision, version: deLaApi });
    setVersion(deLaApi);
    if (vista.revision !== revision || fotos.join() !== guardado.join()) {
      const nueva = conciliarSeleccion(orden, guardado, fotos, vista.revision !== revision);
      setOrden(nueva.orden);
      setConflicto(nueva.conflicto);
      setGuardado(fotos);
    }
  }
  return { orden, setOrden, guardado, setGuardado, version, setVersion, conflicto, setConflicto };
}

export function Fotos(props: Props) {
  const seleccion = useSeleccion(props);
  return <FotosDeRevision key={props.destino?.revision.id} {...props} seleccion={seleccion} />;
}

function FotosDeRevision({ corregir, archivos, encargada, destino, campos, seleccion }: Props & {
  seleccion: ReturnType<typeof useSeleccion>;
}) {
  const router = useRouter();
  const volver = useCorreccion(corregir);
  const intentos = useRef<Intentos>(undefined);
  const { orden, setOrden, guardado, setGuardado, version, setVersion, conflicto, setConflicto } = seleccion;
  const [subidas, setSubidas] = useState<readonly Archivo[]>([]);
  const [pedido, setPedido] = useState<Pedido>();
  const [nombres, setNombres] = useState<Nombres>(() => new Map());
  const [procesando, setOcupado] = useState(false);
  const [apertura, setApertura] = useState<"abriendo" | "demora">();
  const [recuperadas, setRecuperadas] = useState<readonly string[]>([]);
  const navegando = useRef(false);
  const guardando = useRef(false);
  const avisoApertura = useRef<HTMLDivElement>(null);
  const ocupado = procesando || Boolean(apertura);
  const [fallo, setFallo] = useState<string>();
  const [listo, setListo] = useState<string>();

  const editable = !destino || (destino.revision.estado === "borrador" && !destino.cerrada);
  const cambiado = orden.join() !== guardado.join();
  const conocidas = new Set(archivos.map((a) => a.id));
  const recientes = subidas.filter((a) => !conocidas.has(a.id));
  // Cuando llega la copia del servidor se retira el estado transitorio, incluso si luego la revocan.
  if (recientes.length !== subidas.length) setSubidas(recientes);
  const todos = [...archivos, ...recientes];
  const porId = new Map(todos.map((a) => [a.id, a]));
  const sinUsar = todos.filter((a) => !orden.includes(a.id));
  const hayRecibidas = sinUsar.some((a) => a.estado !== "fallido" && a.estado !== "revocado");
  const base = destino && `/panel/${destino.slug}/propiedad/${destino.oferta.referencia}`;

  const revision = base + "/revision";
  const navegar = (ruta: string) => {
    if (navegando.current) return;
    if (editable && ruta === revision) {
      navegando.current = true;
      setApertura("abriendo");
    }
    router.push(ruta);
  };

  // Si la lectura tarda, ofrecer una navegación directa. No repetir guardarOrden.
  useEffect(() => {
    if (!apertura) return;
    avisoApertura.current?.scrollIntoView({ block: "nearest" });
    if (apertura === "demora") return;
    const reloj = window.setTimeout(() => setApertura("demora"), 7000);
    return () => window.clearTimeout(reloj);
  }, [apertura]);

  const pendientes = todos.some((a) => esperaPorFoto(a.estado, encargada));
  const invalida = orden.some((id) => porId.get(id)?.estado !== "autorizado");
  useActualizacionPendiente(!!destino && editable && pendientes && !ocupado && !pedido && !conflicto);

  const terminar = (r: Respuesta, aviso: string): boolean => {
    if (r.tipo === "error") {
      setListo(undefined);
      if (!r.repetible) intentos.current?.cerrar();
      setFallo(r.mensaje);
      return false;
    }
    intentos.current?.cerrar();
    setFallo(undefined);
    setListo(aviso);
    return true;
  };

  const guardar = async (ruta?: string) => {
    if (invalida) {
      setFallo("Hay fotos que ya no están autorizadas. Quitalas de la ficha para guardar.");
      return;
    }
    if (!destino || ocupado || guardando.current || navegando.current) return;
    guardando.current = true;
    setOcupado(true);
    intentos.current ??= crearIntentos();
    let r: Respuesta;
    try {
      const { clave } = intentos.current.para(["fotos", version, orden]);
      r = await guardarOrden(destino.slug, destino.oferta.referencia, version, orden, clave);
    } catch {
      r = SIN_CONFIRMAR;
    } finally {
      guardando.current = false;
      setOcupado(false);
    }
    if (terminar(r, "Fotos guardadas")) {
      setGuardado(orden);
      if (base) confirmarGuardado(base);
      if (ruta) navegar(ruta);
      else router.refresh();
      if (r.tipo === "hecho" && r.version) setVersion(r.version);
    }
  };

  const confirmarPermiso = async (evidencia: string) => {
    if (!destino || !pedido || ocupado) return;
    setOcupado(true);
    intentos.current ??= crearIntentos();
    const { archivo, accion } = pedido;
    let r: Respuesta;
    try {
      const { clave } = intentos.current.para([accion, archivo.id, archivo.version, evidencia.trim()]);
      r = await cambiarPermiso(destino.slug, { id: archivo.id, version: archivo.version }, accion, evidencia, clave);
    } catch {
      r = SIN_CONFIRMAR;
    } finally {
      setOcupado(false);
    }
    if (terminar(r, accion === "autorizar" ? "Foto autorizada" : "Foto revocada")) {
      setPedido(undefined);
      router.refresh();
      if (accion === "revocar") {
        setOrden((antes) => quitar(antes, archivo.id));
        setGuardado((antes) => quitar(antes, archivo.id));
        // Una recién subida quedaba acá con su estado viejo, como si siguiera pendiente.
        setSubidas((antes) => antes.filter((a) => a.id !== archivo.id));
      }
    }
  };

  const vista = (archivo: Archivo | undefined, id: string, texto: string) => (
    <div className={f.ph}>
      {destino && archivo && (archivo.estado === "listo" || archivo.estado === "autorizado") ? (
        <img src={`/panel/${destino.slug}/fotos/${id}`} alt={texto} loading="lazy" />
      ) : (
        <Icono nombre="foto" />
      )}
    </div>
  );

  const nombreDe = (archivo: Archivo) => nombreDeFoto(nombres, archivo);
  const abrir = (accion: AccionDePermiso, archivo: Archivo) => {
    setFallo(undefined);
    setPedido({ archivo, accion });
  };
  const permisos = (archivo: Archivo) =>
    encargada && (
      <>
        {puedeAutorizar(archivo) && (
          <button type="button" disabled={ocupado || !destino} onClick={() => abrir("autorizar", archivo)}>
            Autorizar
          </button>
        )}
        {puedeRevocar(archivo) && (
          <button type="button" disabled={ocupado || !destino} onClick={() => abrir("revocar", archivo)}>
            Revocar
          </button>
        )}
      </>
    );

  const detalleSinAgregar = (archivo: Archivo) => {
    if (archivo.estado === "pendiente") return "Recibida · Procesando la copia privada.";
    if (archivo.estado === "listo" && encargada) return "Lista para autorizar cuando tengas la constancia del propietario.";
    if (archivo.estado === "autorizado") {
      if (guardado.includes(archivo.id)) return "Se quitará de la ficha al guardar.";
      if (!editable || orden.length >= MAXIMO_DE_FOTOS) return "No está en la ficha.";
      return "Ya podés agregarla. Todavía no está en la ficha.";
    }
    return DETALLES[archivo.estado];
  };

  const estado = (archivo: Archivo | undefined) =>
    archivo ? (
      <span className={`${p.st} ${TONO[archivo.estado]}`} title={DETALLES[archivo.estado]}>
        {ETIQUETAS[archivo.estado]}
      </span>
    ) : (
      <span className={`${p.st} ${p.off}`}>Sin datos</span>
    );

  const primera = orden[0];
  const portada = destino && primera && porId.get(primera)?.estado === "autorizado"
    ? "/panel/" + destino.slug + "/fotos/" + primera : undefined;

  const contenido = (
    <div className={f.galeria}>
      <h2>Fotos de la propiedad</h2>
      <p className={p.muted}>
        {destino && "Solo se muestran archivos de " + destino.oferta.referencia.toUpperCase() + ". "}
        Podés seguir sin fotos.
      </p>
      {!editable && (
        <Aviso titulo={destino?.cerrada ? "Ya no se puede cambiar" : "No se cambian las fotos de esta revisión"}>
          <p>{destino?.cerrada ? "La propiedad está vendida, alquilada o retirada." :
            "Para cambiar las fotos, primero necesitás un borrador editable en Datos."}</p>
        </Aviso>
      )}
      {conflicto && (
        <Aviso titulo="La selección cambió mientras editabas" tono="falla">
          <p>Tu orden sigue en pantalla. Elegí qué selección querés conservar antes de guardar.</p>
          <div className={f.botones}>
            <button type="button" onClick={() => { setOrden(guardado); setConflicto(false); }}>Usar la guardada</button>
            <button type="button" onClick={() => setConflicto(false)}>Conservar mi selección</button>
          </div>
        </Aviso>
      )}
      {fallo && !pedido && <Aviso titulo="No se completó" tono="falla"><p>{fallo}</p></Aviso>}
      {editable && (
        <Subidas slug={destino?.slug ?? ""} revision={destino?.revision.id ?? ""}
          ocupado={ocupado || !destino} alOcupar={setOcupado} actualizar={() => router.refresh()}
          alRecibir={(foto, nombre, recuperada) => {
            setSubidas((antes) => [...antes.filter((a) => a.id !== foto.id), foto]);
            setNombres((antes) => recordarNombre(antes, foto.id, nombre));
            if (recuperada) {
              setRecuperadas((antes) => [...antes.filter((id) => id !== foto.id), foto.id]);
              setListo(undefined);
            } else setListo("Foto recibida.");
          }} />
      )}
      {recuperadas.map((id) => {
        const foto = porId.get(id);
        if (!foto || (foto.estado !== "pendiente" && foto.estado !== "listo")) return null;
        return (
          <div role="status" className={f.recepcion} key={id}>
            <strong>{nombreDe(foto)} · Foto recibida</strong>
            <p>No hace falta volver a subirla. Cuando esté autorizada, agregala a la ficha.</p>
          </div>
        );
      })}
      <section className={f.seccion} aria-labelledby="en-la-ficha">
        <header><h3 id="en-la-ficha">En la ficha</h3><span>{orden.length} de {MAXIMO_DE_FOTOS} elegidas</span></header>
        {!orden.length && (
          <p>{!editable ? "Esta ficha no tiene fotos elegidas."
            : hayRecibidas ? "Subir una foto no la agrega a la ficha. Cuando esté autorizada, elegí «Agregar a la ficha»."
            : "Todavía no elegiste fotos. La primera que agregues será la portada."}</p>
        )}
        {orden.map((id, i) => {
          const archivo = porId.get(id);
          const titulo = i === 0 ? "Portada de la propiedad" : "Foto " + (i + 1) + " de la propiedad";
          return (
            <figure key={id} data-orden={id}>
              {vista(archivo, id, titulo)}
              <figcaption>
                <strong>{archivo ? nombreDe(archivo) : "Foto no disponible"}</strong>
                <div className={f.linea}>
                  {i === 0 && <b className={f.portada}>Portada</b>}
                  {estado(archivo)}
                </div>
                {archivo?.estado === "autorizado" && (
                  <small>{guardado[i] === id ? "Guardada en la ficha"
                    : guardado.includes(id) ? "Posición sin guardar" : "Foto elegida · Falta guardar"}</small>
                )}
              </figcaption>
              <div className={f.botones}>
                {editable && (
                  <>
                    {i > 0 && (
                      <>
                        <button type="button" disabled={ocupado} onClick={() => setOrden(hacerPortada(orden, id))}>Hacer portada</button>
                        <button type="button" disabled={ocupado} onClick={() => setOrden(mover(orden, id, -1))}>Subir posición</button>
                      </>
                    )}
                    {i + 1 < orden.length && (
                      <button type="button" disabled={ocupado} onClick={() => setOrden(mover(orden, id, 1))}>Bajar posición</button>
                    )}
                    <button type="button" disabled={ocupado} onClick={() => setOrden(quitar(orden, id))}>Quitar de la ficha</button>
                  </>
                )}
                {archivo && permisos(archivo)}
              </div>
            </figure>
          );
        })}
        {orden.length >= MAXIMO_DE_FOTOS && <p>Alcanzaste el máximo de 30. Quitá una para elegir otra.</p>}
      </section>
      <section className={f.seccion} aria-labelledby="sin-usar">
        <header>
          <h3 id="sin-usar">Sin agregar</h3>
          <span>{sinUsar.length} {sinUsar.length === 1 ? "archivo" : "archivos"}</span>
        </header>
        {sinUsar.map((archivo) => (
          <figure key={archivo.id}>
            {vista(archivo, archivo.id, nombreDe(archivo))}
            <figcaption>
              <strong>{nombreDe(archivo)}</strong>
              <div className={f.linea}>{estado(archivo)}</div>
              <small>{detalleSinAgregar(archivo)}</small>
            </figcaption>
            <div className={f.botones}>
              {editable && archivo.estado === "autorizado" && (
                <button type="button" disabled={ocupado || orden.length >= MAXIMO_DE_FOTOS}
                  onClick={() => setOrden(sumar(orden, archivo.id))}>Agregar a la ficha</button>
              )}
              {editable && archivo.estado === "fallido" && (
                <button type="button" disabled={ocupado} onClick={() => document.getElementById("elegir-archivos")?.click()}>
                  Elegir otra copia
                </button>
              )}
              {archivo.estado === "listo" && !encargada && (
                <details><summary>Cómo pedir permiso</summary>
                  <p>Pedile al encargado que revise {nombreDe(archivo)} en Fotos de {destino?.oferta.referencia.toUpperCase()}.</p>
                </details>
              )}
              {permisos(archivo)}
            </div>
          </figure>
        ))}
        <p>Una foto subida se agrega a la ficha después de autorizarla y elegirla. Quitarla de la ficha conserva su permiso.</p>
        <div className={f.botones}>
          {destino && <button type="button" disabled={ocupado} onClick={() => router.refresh()}>Actualizar estados</button>}
          {editable && cambiado && <button type="button" disabled={ocupado || conflicto} onClick={() => void guardar()}>Guardar fotos</button>}
        </div>
      </section>
      {!apertura && listo && <p className={p.listo} role="status">{listo}</p>}
      {apertura && (
        <div ref={avisoApertura} role="status" className={f.recepcion} data-espera={apertura === "demora" ? "" : undefined}>
          {apertura === "demora" ? (
            <>
              <strong>Revisión está tardando</strong>
              <p>El borrador está guardado. Podés abrir Revisión sin volver a guardar.</p>
              <a href={revision}>Abrir Revisión</a>
            </>
          ) : (
            <>
              <strong>Abriendo Revisión…</strong>
              <p>Los cambios están guardados en el borrador.</p>
            </>
          )}
        </div>
      )}
      {pedido && <Constancia key={pedido.archivo.id + pedido.accion} pedido={pedido}
        nombre={nombreDe(pedido.archivo)} ocupado={ocupado} error={fallo}
        cerrar={() => { setPedido(undefined); setFallo(undefined); }}
        confirmar={(texto) => void confirmarPermiso(texto)} />}
    </div>
  );
  if (!destino) return contenido;
  const cantidad = orden.length === 1 ? "1 foto" : `${orden.length} fotos`;
  const resumenFotos = !editable || (!cambiado && !orden.length) ? undefined
    : !cambiado ? `${cantidad} en la ficha`
    : !orden.length ? "Sin fotos · Falta guardar"
    : `${cantidad} ${orden.length === 1 ? "elegida" : "elegidas"} · Falta guardar`;
  return (
    <PasoCarga volver={volver} destino={destino} paso="Fotos" campos={campos} cambiado={cambiado}
      ocupado={ocupado} bloqueado={!editable} conflicto={conflicto} fallo={pedido ? undefined : fallo}
      guardar={(ruta) => void guardar(ruta)} portada={portada} navegar={navegar} apertura={apertura}
      resumenFotos={resumenFotos}
      continuar={orden.length || cambiado ? "Guardar y revisar" : hayRecibidas ? "Revisar sin fotos" : "Seguir sin fotos"}>
      {contenido}
    </PasoCarga>
  );
}

/** Cada apertura tiene su propio texto. Cancelar desmonta también la constancia. */
function Constancia({ pedido, nombre, ocupado, error, cerrar, confirmar }: {
  pedido: Pedido;
  nombre: string;
  ocupado: boolean;
  error: string | undefined;
  cerrar: () => void;
  confirmar: (texto: string) => void;
}) {
  const [texto, setTexto] = useState("");
  const dialogo = useRef<HTMLDialogElement>(null);
  useEffect(() => { dialogo.current?.showModal(); }, []);
  const autorizar = pedido.accion === "autorizar";
  return (
    <dialog className={f.evidencia} ref={dialogo} aria-labelledby="accion-foto"
      onCancel={(e) => { e.preventDefault(); if (!ocupado) cerrar(); }}>
      <h2 id="accion-foto">{autorizar ? "Autorizar" : "Revocar permiso de"} {nombre}</h2>
      {!autorizar && <p>Se quitará de todas las fichas que la usan. Para quitarla solo de esta ficha, cancelá y usá Quitar de la ficha.</p>}
      <label htmlFor="constancia">{autorizar ? "Constancia del permiso del propietario" : "Motivo de la revocación"} · Obligatorio</label>
      <textarea id="constancia" maxLength={500} disabled={ocupado} value={texto} onChange={(e) => setTexto(e.target.value)} />
      {error && <p role="alert">{error}</p>}
      <div className={f.botones}>
        <button type="button" disabled={ocupado} onClick={cerrar}>Cancelar</button>
        <button type="button" disabled={ocupado || !texto.trim()} onClick={() => confirmar(texto.trim())}>
          {autorizar ? "Confirmar autorización" : "Confirmar revocación"}
        </button>
      </div>
    </dialog>
  );
}
