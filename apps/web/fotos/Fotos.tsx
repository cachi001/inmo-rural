"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useRef, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { Pasos } from "../cartera/Pasos";
import { crearIntentos, type Intentos } from "../comun/intento";
import { Aviso } from "../revision/Partes";
import { cambiarPermiso, guardarOrden } from "./acciones";
import {
  type AccionDePermiso,
  type Archivo,
  DETALLES,
  ETIQUETAS,
  LIMITE_DE_BYTES,
  puedeAutorizar,
  puedeRevocar,
  type Respuesta,
  SIN_CONFIRMAR,
  TIPOS_ADMITIDOS,
} from "./datos";
import f from "./fotos.module.css";
import { hacerPortada, MAXIMO_DE_FOTOS, mover, quitar, sumar } from "./orden";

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

export function Fotos({ archivos, fotos, encargada, destino }: Props) {
  const router = useRouter();
  const intentos = useRef<Intentos>(undefined);
  const [orden, setOrden] = useState<readonly string[]>(fotos);
  const [guardado, setGuardado] = useState<readonly string[]>(fotos);
  const [version, setVersion] = useState(destino?.oferta.version ?? 0);
  const [subidas, setSubidas] = useState<readonly Archivo[]>([]);
  const [pedido, setPedido] = useState<Pedido>();
  const [evidencia, setEvidencia] = useState("");
  const [ocupado, setOcupado] = useState(false);
  const [fallo, setFallo] = useState<string>();
  const [listo, setListo] = useState<string>();

  // La API cambió la oferta (revocar lo hace): se toma su versión sin perder el orden sin guardar.
  // Si las fotos guardadas ya no son las que se creía, se muestran las de la API.
  const deLaApi = destino?.oferta.version ?? 0;
  const [versionVista, setVersionVista] = useState(deLaApi);
  if (versionVista !== deLaApi) {
    setVersionVista(deLaApi);
    setVersion(deLaApi);
    if (fotos.join() !== guardado.join()) {
      setOrden(fotos);
      setGuardado(fotos);
    }
  }

  const editable = !destino || (destino.revision.estado === "borrador" && !destino.cerrada);
  const cambiado = orden.join() !== guardado.join();
  const todos = [...archivos, ...subidas.filter((s) => !archivos.some((a) => a.id === s.id))];
  const porId = new Map(todos.map((a) => [a.id, a]));
  const sinUsar = todos.filter((a) => !orden.includes(a.id));
  const base = destino && `/panel/${destino.slug}/propiedad/${destino.oferta.referencia}`;

  const terminar = (r: Respuesta, aviso: string): boolean => {
    if (r.tipo === "error") {
      if (!r.repetible) intentos.current?.cerrar();
      setFallo(r.mensaje);
      return false;
    }
    intentos.current?.cerrar();
    setFallo(undefined);
    setListo(aviso);
    router.refresh();
    return true;
  };

  const guardar = async () => {
    if (!destino || ocupado) return;
    setOcupado(true);
    intentos.current ??= crearIntentos();
    let r: Respuesta;
    try {
      const { clave } = intentos.current.para(["fotos", version, orden]);
      r = await guardarOrden(destino.slug, destino.oferta.referencia, version, orden, clave);
    } catch {
      r = SIN_CONFIRMAR;
    } finally {
      setOcupado(false);
    }
    if (terminar(r, "Fotos guardadas")) {
      setGuardado(orden);
      if (r.tipo === "hecho" && r.version) setVersion(r.version);
    }
  };

  const confirmarPermiso = async () => {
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
      setEvidencia("");
      if (accion === "revocar") {
        setOrden((antes) => quitar(antes, archivo.id));
        setGuardado((antes) => quitar(antes, archivo.id));
        // Una recién subida quedaba acá con su estado viejo, como si siguiera pendiente.
        setSubidas((antes) => antes.filter((a) => a.id !== archivo.id));
      }
    }
  };

  const subirArchivos = async (lista: FileList | null) => {
    if (!destino || !lista || ocupado) return;
    setOcupado(true);
    setFallo(undefined);
    let cuantas = 0;
    for (const archivo of Array.from(lista)) {
      if (!TIPOS_ADMITIDOS.split(",").includes(archivo.type)) {
        setFallo("Solo se aceptan fotos JPEG o PNG.");
        continue;
      }
      if (archivo.size > LIMITE_DE_BYTES) {
        setFallo("Una foto pesa más de 10 MB. Exportala más liviana.");
        continue;
      }
      try {
        const r = await fetch(`/panel/${destino.slug}/fotos`, {
          method: "POST",
          headers: { "Content-Type": archivo.type, "X-Revision-Id": destino.revision.id, "Idempotency-Key": crypto.randomUUID() },
          body: archivo,
        });
        const cuerpo: unknown = await r.json();
        if (r.status === 201) {
          setSubidas((antes) => [...antes, cuerpo as Archivo]);
          cuantas += 1;
        } else {
          const mensaje = typeof cuerpo === "object" && cuerpo && "mensaje" in cuerpo ? String(cuerpo.mensaje) : undefined;
          setFallo(mensaje ?? "No pudimos subir una foto. Volvé a intentar.");
        }
      } catch {
        setFallo("No pudimos subir una foto. Revisá la conexión y volvé a intentar.");
      }
    }
    setOcupado(false);
    if (cuantas > 0) {
      setListo(cuantas === 1 ? "Foto subida" : `${cuantas} fotos subidas`);
      router.refresh();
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

  const permisos = (archivo: Archivo) =>
    encargada && (
      <>
        {puedeAutorizar(archivo) && (
          <button type="button" disabled={ocupado || !destino} onClick={() => setPedido({ archivo, accion: "autorizar" })}>
            Autorizar
          </button>
        )}
        {puedeRevocar(archivo) && (
          <button type="button" disabled={ocupado || !destino} onClick={() => setPedido({ archivo, accion: "revocar" })}>
            Revocar
          </button>
        )}
      </>
    );

  const estado = (archivo: Archivo | undefined) =>
    archivo ? (
      <span className={`${p.st} ${TONO[archivo.estado]}`} title={DETALLES[archivo.estado]}>
        {ETIQUETAS[archivo.estado]}
      </span>
    ) : (
      <span className={`${p.st} ${p.off}`}>Sin datos</span>
    );

  const formulario = (archivo: Archivo) =>
    pedido?.archivo.id === archivo.id && (
      <div className={f.evidencia}>
        <label htmlFor={`evidencia-${archivo.id}`}>
          {pedido.accion === "autorizar" ? "Constancia del permiso del propietario" : "Por qué se da de baja"}
        </label>
        <textarea
          id={`evidencia-${archivo.id}`}
          maxLength={500}
          value={evidencia}
          onChange={(evento) => setEvidencia(evento.target.value)}
        />
        <div className={f.botones}>
          <button type="button" disabled={ocupado || !evidencia.trim()} onClick={() => void confirmarPermiso()}>
            Confirmar
          </button>
          <button type="button" disabled={ocupado} onClick={() => setPedido(undefined)}>
            Cancelar
          </button>
        </div>
      </div>
    );

  return (
    <>
      {destino && base && (
        <>
          <Link className={p.back} href={base}>
            <Icono nombre="volver" /> Volver a {destino.titulo}
          </Link>
          <div className={p.head}>
            <div>
              <h1>Fotos</h1>
              <p className={p.muted}>
                {destino.titulo} · {orden.length} de {MAXIMO_DE_FOTOS}
              </p>
            </div>
            <div className={p.row}>
              <button type="button" className={`${p.btn} ${p.sec}`} disabled={ocupado} onClick={() => router.refresh()}>
                Actualizar estados
              </button>
              {editable && (
                <button type="button" className={p.btn} disabled={ocupado || !cambiado} onClick={() => void guardar()}>
                  <Icono nombre="guardar" /> {ocupado ? "Guardando…" : "Guardar fotos"}
                </button>
              )}
            </div>
          </div>
          <Pasos actual="Fotos" base={base} cambiado={cambiado} />
        </>
      )}
      {!editable && (
        <Aviso titulo={destino?.cerrada ? "Ya no se puede cambiar" : "No se cambian las fotos de esta revisión"}>
          <p>
            {destino?.cerrada
              ? "La propiedad está vendida, alquilada o retirada."
              : "Para cambiarlas, editá los datos y guardá el borrador: las fotos se copian y ahí las cambiás."}
          </p>
        </Aviso>
      )}
      {fallo && (
        <Aviso titulo="No se completó" tono="falla">
          <p>{fallo}</p>
        </Aviso>
      )}

      <section className={f.seccion} aria-labelledby="en-la-ficha">
        <h2 id="en-la-ficha">En la ficha, en este orden</h2>
        <div className={f.fotos}>
          <label className={f.drop}>
            <b>+ Elegí tus fotos</b>
            <span className={`${p.muted} ${p.small}`}>JPG o PNG, hasta 10 MB. La primera es la portada.</span>
            <input
              type="file"
              accept={TIPOS_ADMITIDOS}
              multiple
              disabled={!editable || ocupado}
              onChange={(evento) => {
                void subirArchivos(evento.target.files);
                evento.target.value = "";
              }}
            />
          </label>
          {orden.map((id, i) => {
            const archivo = porId.get(id);
            const texto = i === 0 ? "Portada de la propiedad" : `Foto ${i + 1} de la propiedad`;
            return (
              <figure key={id} data-orden={id}>
                {vista(archivo, id, texto)}
                <figcaption>
                  <div className={f.linea}>
                    {i === 0 ? <span className={f.portada}>Portada</span> : <span>Foto {i + 1}</span>}
                    {estado(archivo)}
                  </div>
                  <div className={f.botones}>
                    {editable && (
                      <>
                        <button type="button" aria-label="Antes" disabled={i === 0} onClick={() => setOrden(mover(orden, id, -1))}>
                          ←
                        </button>
                        <button
                          type="button"
                          aria-label="Después"
                          disabled={i === orden.length - 1}
                          onClick={() => setOrden(mover(orden, id, 1))}
                        >
                          →
                        </button>
                        {i > 0 && (
                          <button type="button" onClick={() => setOrden(hacerPortada(orden, id))}>
                            Primera
                          </button>
                        )}
                        <button type="button" onClick={() => setOrden(quitar(orden, id))}>
                          Quitar
                        </button>
                      </>
                    )}
                    {archivo && permisos(archivo)}
                  </div>
                  {archivo && formulario(archivo)}
                </figcaption>
              </figure>
            );
          })}
        </div>
      </section>

      {sinUsar.length > 0 && (
        <section className={f.seccion} aria-labelledby="sin-usar">
          <h2 id="sin-usar">Cargadas y sin usar</h2>
          <p className={`${p.muted} ${p.small}`}>
            Solo se suman las autorizadas. Las nuevas tardan unos segundos en quedar listas.
          </p>
          <div className={f.fotos}>
            {sinUsar.map((archivo) => (
              <figure key={archivo.id}>
                {vista(archivo, archivo.id, "Foto cargada en la inmobiliaria")}
                <figcaption>
                  <div className={f.linea}>
                    {estado(archivo)}
                  </div>
                  <div className={f.botones}>
                    {editable && archivo.estado === "autorizado" && (
                      <button
                        type="button"
                        disabled={orden.length >= MAXIMO_DE_FOTOS}
                        onClick={() => setOrden(sumar(orden, archivo.id))}
                      >
                        Usar
                      </button>
                    )}
                    {permisos(archivo)}
                  </div>
                  {formulario(archivo)}
                </figcaption>
              </figure>
            ))}
          </div>
        </section>
      )}
      {listo && (
        <p key={listo} className={p.listo} role="status">
          {listo}
        </p>
      )}
    </>
  );
}
