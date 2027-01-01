"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useRef, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { useCorreccion } from "../cartera/correccion";
import { PasoCarga } from "../cartera/PasoCarga";
import type { Campos } from "../cartera/ficha";
import { confirmarGuardado } from "../cartera/GuardadoEnSesion";
import ui from "../cartera/carga.module.css";
import { crearIntentos, type Intentos } from "../comun/intento";
import type { Acceso } from "../ingreso/consultarSesion";
import { Aviso } from "../revision/Partes";
import e from "../revision/revision.module.css";
import { guardarUbicacion } from "./acciones";
import {
  dichoDelTrazo,
  estaAbierto,
  ofrecidaDeLote,
  type Parcela,
  problemaDe,
  SIN_TRAZO,
  type Trazo,
} from "./contorno";
import {
  type Clave,
  CLAVES,
  demasiadoCerca,
  DETALLE_DEL_LOTE,
  diferencias,
  distancia,
  escribir,
  type Escrito,
  type Lugar,
  lugarDe,
  type Leida,
  type Marcas,
  marcasLeidas,
  mismaParcela,
  parcelaDe,
  type Precision,
  PRECISIONES,
  puntoDe,
  PUNTOS,
  type Resultado,
  SIN_CONFIRMAR,
} from "./datos";
import { Mapa, type Puntos } from "./Mapa";
import { Fraccion, type Lote, Pin, QueVeElVisitante } from "./Partes";
import u from "./ubicacion.module.css";

export type Props = {
  corregir?: string | undefined;
  campos?: Campos;
  portada?: string | undefined;
  slug: string;
  perfil: Acceso["perfil"];
  oferta: { id: string; version: number; referencia: string };
  revision: { id: string; estado: string };
  /** Vendida, alquilada o retirada: ya no se cambia. */
  cerrada: boolean;
  /** Hay una versión publicada: este borrador salió de ella. */
  publicada: boolean;
  titulo: string;
  paraje: string | undefined;
  lugar: Lugar;
  parcela?: Parcela | undefined;
  /** Lo que mide el contorno guardado. */
  area?: string | undefined;
  /** La superficie que se publica, para compararla con el dibujo. */
  superficie?: string | undefined;
  /** Solo si es un lote: es lo único que lleva fracción. */
  lote?: Lote;
  /** El propietario ya autorizó: cambiar lo que se ofrece obliga a pedirlo de nuevo. */
  conPermiso?: boolean;
  /** La clave pública de Esri; sin ella la vista satelital usa las fuentes abiertas. */
  claveDeImagen?: string | undefined;
};

type Conflicto = Extract<Resultado, { tipo: "conflicto" }>;

const PROBLEMAS = {
  cruza: "El borde se cruza consigo mismo. Mové una esquina o borralo y dibujalo de nuevo.",
  chico: "El contorno es demasiado chico. Mové las esquinas o borralo.",
  grande: "El contorno es demasiado grande. Mové las esquinas o borralo.",
} as const;

export function Ubicacion({
  corregir,
  slug,
  campos,
  portada,
  perfil,
  oferta,
  revision,
  cerrada,
  publicada,
  titulo,
  paraje,
  lugar,
  parcela,
  area,
  superficie = "No informada",
  lote,
  conPermiso = false,
  claveDeImagen,
}: Props) {
  const router = useRouter();
  const volver = useCorreccion(corregir);
  const intentos = useRef<Intentos>(undefined);
  const [guardado, setGuardado] = useState(() => marcasLeidas({ lugar, parcela, area }));
  const [marcas, setMarcas] = useState(guardado);
  const [version, setVersion] = useState(oferta.version);
  const [activo, setActivo] = useState<Clave | "contorno">(lote && lugar.punto_privado ? "contorno" : "privado");
  /** Puntos que ya se intentaron escribir: antes de eso no se marca el error. */
  const [revisados, setRevisados] = useState<readonly Clave[]>([]);
  const [zona, setZona] = useState(!!lugar.punto_publico);
  const [verPrivados, setVerPrivados] = useState(false);
  const privados = useRef<HTMLDetailsElement>(null);
  const despues = useRef<string | undefined>(undefined);
  const [conMapa, setConMapa] = useState(true);
  const [ocupado, setOcupado] = useState(false);
  const [fallo, setFallo] = useState<string>();
  const [conflicto, setConflicto] = useState<Conflicto>();
  const [listo, setListo] = useState(0);

  const encargado = perfil === "encargado";
  const exacta = lugar.precision === "exacta";
  const llegada = exacta && lugar.permitir_llegada ? lugar.entrada?.coordinates : undefined;
  const fijo = revision.estado !== "borrador" || cerrada || exacta;
  const base = `/panel/${slug}/propiedad/${oferta.referencia}`;
  const cambiado = JSON.stringify(marcas) !== JSON.stringify(guardado)
    || zona !== !!puntoDe(guardado.escrito.publico);
  const cerca = demasiadoCerca(marcas);
  const { trazo } = marcas;
  const abierto = estaAbierto(trazo);
  const problema = problemaDe(trazo);
  const sinTerminar = abierto || problema !== undefined;
  const impedido = Boolean(cerca) || sinTerminar;
  const dibujando = activo === "contorno" && !fijo && !ocupado;
  const puntos: Puntos = {};
  for (const clave of CLAVES) {
    const par = puntoDe(marcas.escrito[clave]);
    if (par) puntos[clave] = par;
  }

  const poner = (clave: Clave, escrito: Escrito) => {
    setFallo(undefined);
    setMarcas((antes) => ({
      ...antes,
      escrito: { ...antes.escrito, [clave]: escrito },
      // Otra entrada es otra verificación.
      confirmada: clave === "entrada" ? false : antes.confirmada,
    }));
  };

  /** Otro contorno es otra fracción: hay que volver a confirmarla. */
  const trazar = (hacer: (antes: Trazo) => Trazo) => {
    setFallo(undefined);
    setMarcas((antes) => ({ ...antes, trazo: { ...hacer(antes.trazo), fuente: "manual" }, fraccion: false }));
  };
  const cerrar = () => trazar((antes) => ({ ...antes, cerrado: true }));

  const tomar = (version: number, leida: Leida) => {
    const actuales = marcasLeidas(leida);
    setVersion(version);
    setGuardado(actuales);
    return actuales;
  };

  const guardar = async (sobre: number, contra: Marcas = guardado, ruta?: string) => {
    if (ocupado || fijo) return;
    if (!conflicto) despues.current = ruta;
    if (impedido) {
      if (sinTerminar && privados.current) privados.current.open = true;
      setFallo(cerca ? "Alejá la zona pública de las marcas privadas." : "Terminá el contorno o borralo para continuar.");
      return;
    }
    if (zona && !puntos.publico) {
      setFallo("Marcá una zona aproximada o elegí Solo el paraje para seguir sin mapa.");
      setRevisados(CLAVES);
      document.getElementById("publico-latitud")?.focus();
      return;
    }
    const armado = lugarDe(marcas);
    if ("errores" in armado) {
      setRevisados(CLAVES);
      if (privados.current) privados.current.open = true;
      const primero = armado.errores[0];
      if (primero) {
        setActivo(primero);
        requestAnimationFrame(() => document.getElementById(primero + "-latitud")?.focus());
      }
      return;
    }
    setFallo(undefined);
    setOcupado(true);
    intentos.current ??= crearIntentos();
    let r: Resultado;
    try {
      const datos = mismaParcela(contra, marcas) ? undefined : parcelaDe(marcas);
      const { clave, id } = intentos.current.para([sobre, armado.lugar, datos]);
      r = await guardarUbicacion(
        slug,
        { id: oferta.id, version: sobre },
        revision.id,
        armado.lugar,
        clave,
        datos && { datos, clave: id },
      );
    } catch {
      // Un corte de red: no se sabe si llegó, así que se reintenta con la misma clave.
      r = SIN_CONFIRMAR;
    } finally {
      setOcupado(false);
    }
    if (r.tipo === "error") {
      if (!r.repetible) intentos.current.cerrar();
      if (r.avance) {
        // Los puntos ya quedaron: lo que sigue a mano es el contorno o la confirmación.
        tomar(r.avance.version, r.avance);
        setConflicto(undefined);
        setFallo(`Los puntos se guardaron, pero el contorno y la confirmación no. ${r.mensaje}`);
      } else setFallo(r.mensaje);
      return;
    }
    intentos.current.cerrar();
    if (r.tipo === "conflicto") {
      setConflicto(r);
      return;
    }
    setMarcas(tomar(r.version, r));
    setConflicto(undefined);
    setZona(!!r.lugar.punto_publico);
    confirmarGuardado(base);
    setListo((antes) => antes + 1);
    if (despues.current) router.push(despues.current);
    else router.refresh();
  };

  const fila = (clave: Clave) => {
    const { nombre, marcado } = PUNTOS[clave];
    const detalle = exacta && clave === "entrada"
      ? llegada ? "Punto de llegada con permiso vigente" : "No se muestra al visitante"
      : PUNTOS[clave].detalle;
    const escrito = marcas.escrito[clave];
    const punto = puntos[clave];
    const elegido = clave === "publico" || activo === clave;
    const malEscrito = revisados.includes(clave) && puntoDe(escrito) === null;
    const campo = (cual: keyof Escrito, etiqueta: string, ejemplo: string) => (
      <div>
        <label htmlFor={`${clave}-${cual}`}>{etiqueta}</label>
        <input
          id={`${clave}-${cual}`}
          inputMode="text"
          autoComplete="off"
          placeholder={ejemplo}
          value={escrito[cual]}
          onChange={(evento) => poner(clave, { ...escrito, [cual]: evento.target.value })}
          {...(malEscrito && { "aria-invalid": true, "aria-describedby": `${clave}-error` })}
        />
      </div>
    );
    return (
      <div className={u.punto} key={clave}>
        {clave !== "publico" && <label className={u.elegir}>
          <input
            type="radio"
            name="punto"
            value={clave}
            checked={elegido && !fijo}
            disabled={fijo}
            onChange={() => setActivo(clave)}
          />
          <Pin clave={clave} />
          <span>
            <b>{nombre}</b>
            <small>{clave === "privado" && lote ? DETALLE_DEL_LOTE : detalle}</small>
          </span>
          <span className={`${p.st} ${punto ? p.ok : p.off}`}>{punto ? marcado : "Sin marcar"}</span>
        </label>}
        {elegido && !fijo && (
          <div
            className={u.coordenadas}
            onBlur={(evento) => {
              // Al pasar de latitud a longitud todavía no terminó de escribir.
              if (evento.currentTarget.contains(evento.relatedTarget)) return;
              setRevisados((antes) => [...antes, clave]);
            }}
          >
            {campo("latitud", "Latitud", "-37,32000")}
            {campo("longitud", "Longitud", "-59,13000")}
            {(escrito.latitud || escrito.longitud) && (
              <button type="button" className={u.enlace} onClick={() => {
                poner(clave, { latitud: "", longitud: "" });
                if (clave === "publico") setZona(false);
              }}>
                Quitar este punto
              </button>
            )}
          </div>
        )}
        {malEscrito && (
          <p className={u.error} id={`${clave}-error`} role="alert">
            Escribí las dos coordenadas, como -37,32000 y -59,13000.
          </p>
        )}
        {clave === "publico" && cerca && !fijo && (
          <p className={u.error} role="alert">
            Está a {distancia(cerca.metros)} {cerca.de === "privado" ? "del punto privado" : "de la entrada"}. Marcala a 1 km o
            más.
          </p>
        )}
        {clave === "entrada" &&
          punto &&
          (encargado ? (
            <label className={u.confirma}>
              <input
                type="checkbox"
                checked={marcas.confirmada}
                disabled={fijo}
                onChange={(evento) => setMarcas((antes) => ({ ...antes, confirmada: evento.target.checked }))}
              />
              <span>Verifiqué que se entra por acá</span>
            </label>
          ) : (
            <p className={`${p.muted} ${p.small} ${u.aparte}`}>
              {marcas.confirmada ? "Confirmada por el encargado." : "Sin confirmar. La confirma el encargado."}
            </p>
          ))}
      </div>
    );
  };

  const borrar = (
    <button type="button" className={`${p.btn} ${p.sec}`} onClick={() => trazar(() => SIN_TRAZO)}>
      Borrar contorno
    </button>
  );
  const cuantas = trazo.vertices.length;
  const filaDelContorno = () => {
    const [clase, estado] = problema
      ? [e.no, problema === "cruza" ? "Se cruza" : "No sirve"]
      : abierto
        ? [p.rev, "Sin cerrar"]
        : trazo.cerrado
          ? [p.ok, "Dibujado"]
          : [p.off, "Opcional"];
    let dicho: string | undefined;
    if (dibujando && !problema) {
      if (!conMapa) dicho = trazo.cerrado ? undefined : "Se dibuja sobre el mapa, cuando vuelva a estar disponible.";
      else if (trazo.entero) dicho = "Para cambiarlo, borralo y dibujalo de nuevo.";
      else if (trazo.cerrado) dicho = "Arrastrá una esquina para corregirlo.";
      else if (cuantas === 0) dicho = "Tocá cada esquina, siguiendo el borde.";
      else {
        dicho = `${cuantas} ${cuantas === 1 ? "esquina marcada" : "esquinas marcadas"}. ${
          cuantas < 3 ? "Hacen falta tres o más." : "Cerralo cuando termines."
        }`;
      }
    }
    return (
      <div className={u.punto}>
        <label className={u.elegir}>
          <input
            type="radio"
            name="punto"
            value="contorno"
            checked={dibujando}
            disabled={fijo}
            onChange={() => setActivo("contorno")}
          />
          <span className={`${u.pin} ${u.contorno}`} aria-hidden="true">
            D
          </span>
          <span>
            <b>Contorno</b>
            <small>{exacta ? "El borde de lo que se vende" : "El borde de lo que se vende. Solo lo ve el equipo"}</small>
          </span>
          <span className={`${p.st} ${clase}`}>{estado}</span>
        </label>
        {dicho && (
          <p className={u.dicho} aria-live="polite">
            {dicho}
          </p>
        )}
        {problema && !fijo && (
          <p className={u.error} role="alert">
            {PROBLEMAS[problema]}
          </p>
        )}
        {/* Sin mapa no están los botones de dibujo. */}
        {dibujando && !conMapa && (abierto || trazo.cerrado) && <p className={u.dicho}>{borrar}</p>}
      </div>
    );
  };

  let herramientas = null;
  if (dibujando && trazo.cerrado) herramientas = borrar;
  else if (dibujando && cuantas > 0) {
    herramientas = (
      <>
        <button type="button" className={p.btn} disabled={cuantas < 3} onClick={cerrar}>
          Cerrar contorno
        </button>
        <button
          type="button"
          className={`${p.btn} ${p.sec}`}
          onClick={() => trazar((antes) => ({ ...antes, vertices: antes.vertices.slice(0, -1) }))}
        >
          Deshacer
        </button>
      </>
    );
  }

  const guia = () => {
    if (activo !== "contorno") {
      return `Tocá el mapa para ${puntos[activo] ? "mover" : "marcar"}: ${PUNTOS[activo].nombre.toLowerCase()}`;
    }
    if (trazo.entero) return "El contorno está dibujado";
    if (trazo.cerrado) return "Arrastrá una esquina para corregir el contorno";
    if (cuantas > 2) return "Seguí marcando, o tocá la primera esquina para cerrar";
    return cuantas > 0 ? "Tocá la esquina siguiente" : "Tocá la primera esquina";
  };

  const notaDeLaFraccion = () => {
    const nota = (texto: string) => <p className={`${p.muted} ${p.small} ${u.bajo}`}>{texto}</p>;
    if (fijo) return null;
    if (!encargado) return nota("La confirma el encargado. Si cambia el contorno o la superficie, pedile que la confirme de nuevo.");
    const detalle = !lote?.ofrecida
      ? "Primero cargá la superficie ofrecida en Datos."
      : sinTerminar
        ? "Primero terminá el contorno, o borralo."
        : trazo.cerrado
          ? "Se publica esa medida, no la del dibujo."
          : "Se puede confirmar sin dibujar el contorno.";
    return (
      <>
        <label className={u.fraccion}>
          <input
            type="checkbox"
            checked={marcas.fraccion}
            disabled={!marcas.fraccion && (!lote?.ofrecida || sinTerminar)}
            onChange={(evento) => setMarcas((antes) => ({ ...antes, fraccion: evento.target.checked }))}
          />
          <span>
            Confirmo que se vende esta fracción{lote?.ofrecida && `, de ${ofrecidaDeLote(lote.ofrecida)}`}
            <small>{detalle}</small>
          </span>
        </label>
        {nota(
          conPermiso
            ? "El propietario ya dio permiso. Si cambiás el contorno o esta confirmación, hay que pedírselo de nuevo."
            : "Si cambia el contorno o la superficie, hay que confirmarla de nuevo.",
        )}
      </>
    );
  };

  const paraCambiarla = (
    <p>
      Para cambiarla, editá los datos y guardá el borrador: la ubicación se copia y ahí la corregís.{" "}
      <Link className={u.subrayado} href={`${base}/editar`}>
        Editar los datos
      </Link>
    </p>
  );
  let aviso = null;
  if (cerrada) {
    aviso = (
      <Aviso titulo="Ya no se puede cambiar">
        <p>La propiedad está vendida, alquilada o retirada.</p>
      </Aviso>
    );
  } else if (revision.estado === "en_revision") {
    aviso = (
      <Aviso titulo="Está en revisión">
        <p>No se puede cambiar hasta que se apruebe o se devuelva.</p>
      </Aviso>
    );
  } else if (revision.estado !== "borrador") {
    aviso = (
      <Aviso titulo={revision.estado === "rechazada" ? "La devolvieron" : "Es la versión publicada"}>{paraCambiarla}</Aviso>
    );
  } else if (exacta) {
    aviso = (
      <Aviso titulo="Es una ubicación exacta">
        <p>Se publica mientras el permiso del propietario esté vigente. No se cambia desde esta pantalla.</p>
      </Aviso>
    );
  } else if (publicada && encargado) {
    const confirmar = [
      !guardado.confirmada && puntoDe(guardado.escrito.entrada) && "la entrada",
      lote && !guardado.fraccion && "la fracción",
    ].filter(Boolean);
    if (confirmar.length > 0) {
      aviso = (
        <Aviso titulo="Copiada de la versión publicada" tono="bien">
          <p>
            Volvé a confirmar {confirmar.join(" y ")} si {confirmar.length > 1 ? "siguen siendo las mismas" : "sigue siendo la misma"}.
            Lo publicado no cambia hasta que se apruebe.
          </p>
        </Aviso>
      );
    }
  }

  const opciones = exacta ? { exacta: "Exacta" } : PRECISIONES;
  const siguiente = (ruta: string) => void guardar(version, guardado, ruta);
  return (
    <PasoCarga volver={volver} destino={{ slug, titulo, oferta, revision }} paso="Ubicación" campos={campos}
      cambiado={cambiado} ocupado={ocupado} bloqueado={fijo} conflicto={!!conflicto} fallo={fallo}
      guardar={siguiente} portada={portada ? "/panel/" + slug + "/fotos/" + portada : undefined}
      continuar={zona ? "Guardar y continuar" : "Seguir sin mapa"}>
      <h2>Ubicación de la propiedad</h2>
      <p className={p.muted}>Elegí qué ubicación querés que vean los interesados.</p>
      {aviso}
      {fallo && (
        <Aviso titulo="No se guardó" tono="falla">
          <p>{fallo}</p>
        </Aviso>
      )}
      {conflicto && (
        <div className={`${p.alerta} ${p.aviso}`} role="alert">
          <h2>
            <Icono nombre="alerta" /> Otra persona guardó cambios mientras editabas
          </h2>
          <p>Lo que marcaste sigue acá. Compará antes de guardar.</p>
          <table className={p.tabla}>
            <thead>
              <tr>
                <th>Dato</th>
                <th>Guardado ahora</th>
                <th>Lo tuyo</th>
              </tr>
            </thead>
            <tbody>
              {diferencias(marcasLeidas(conflicto), marcas).map((d) => (
                <tr key={d.campo}>
                  <td>{d.campo}</td>
                  <td data-rotulo="Guardado ahora">{d.guardado}</td>
                  <td data-rotulo="Lo tuyo">{d.mio}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <details className={p.acciones}>
            <summary className={p.btn}>
              <Icono nombre="guardar" /> Elegir qué guardar <Icono nombre="abajo" />
            </summary>
            <div className={p.desp}>
              <button
                type="button"
                disabled={ocupado || impedido}
                onClick={() => void guardar(conflicto.version, marcasLeidas(conflicto))}
              >
                <b>
                  <Icono nombre="tilde" /> Guardar lo mío
                </b>
                <small>
                  {cerca
                    ? "Primero alejá la zona para el público"
                    : sinTerminar
                      ? "Primero terminá el contorno, o borralo"
                      : "Reemplaza lo que guardó la otra persona"}
                </small>
              </button>
              <button
                type="button"
                disabled={ocupado}
                onClick={() => {
                  setMarcas(tomar(conflicto.version, conflicto));
                  setZona(!!conflicto.lugar.punto_publico);
                  setConflicto(undefined);
                  setFallo(undefined);
                  router.refresh();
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
      <fieldset className={u.guiada} disabled={ocupado} aria-label="Ubicación">
        {lote && (
          <section id="fraccion" tabIndex={-1} className={u.lote}>
            <strong>Fracción del lote · Obligatoria para enviar</strong>
            <Fraccion lote={lote} dibujo={dichoDelTrazo(trazo)} confirmada={marcas.fraccion}>
              {notaDeLaFraccion()}
            </Fraccion>
          </section>
        )}
        <div className={u.paraje}>
          <Icono nombre="lugar" />
          <div><small>Paraje o zona · Obligatorio para enviar</small><b>{paraje || "Por completar en Datos"}</b></div>
          <Link href={base + "/editar"}>{fijo ? "Ver datos" : "Editar"}</Link>
        </div>
        {!exacta && <fieldset disabled={fijo}>
          <legend>Mapa público <small>Opcional</small></legend>
          <div className={ui.opciones}>
            <label>
              <input type="radio" name="zona" checked={!zona} onChange={() => {
                setZona(false);
                poner("publico", { latitud: "", longitud: "" });
              }} />
              Solo el paraje
            </label>
            <label>
              <input type="radio" name="zona" checked={zona} onChange={() => {
                setZona(true);
                setFallo(undefined);
              }} />
              Zona aproximada
            </label>
          </div>
        </fieldset>}
        {zona && !exacta && (
          <div className={u.publica}>
            <Mapa puntos={puntos.publico ? { publico: puntos.publico } : {}} limites={false}
              sinMapa="Podés escribir las coordenadas de la zona pública."
              {...(!fijo && !ocupado && {
                guia: "Tocá el mapa para marcar la zona aproximada",
                alTocar: (par) => poner("publico", escribir(par)),
              })} />
            <p className={p.muted}>Marcá una zona a 1 km o más de la entrada y del punto privado.</p>
            {fila("publico")}
            <div className={u.zona}>
              <label htmlFor="precision">Cómo se describe la zona</label>
              <select
                id="precision"
                value={marcas.precision}
                disabled={fijo}
                onChange={(evento) =>
                  setMarcas((antes) => ({ ...antes, precision: evento.target.value as Precision }))
                }
              >
                {Object.entries(opciones).map(([valor, texto]) => (
                  <option key={valor} value={valor}>
                    {texto}
                  </option>
                ))}
              </select>
            </div>
          </div>
        )}
        {exacta && (
          <div className={u.publica}>
            <h2>Ubicación que ve el visitante</h2>
            {(lugar.punto_publico || llegada) && (
              <Mapa
                chico
                puntos={{
                  ...(lugar.punto_publico && { publico: lugar.punto_publico.coordinates }),
                  ...(llegada && { entrada: llegada }),
                }}
                nombres={{ publico: "Punto público", entrada: "Entrada" }}
                sinMapa="La ubicación exacta está guardada."
              />
            )}
            <p className={p.muted}>
              {llegada
                ? "Con permiso vigente, el visitante también puede ver la entrada como punto de llegada."
                : "La entrada no se muestra al visitante."}{" "}
              El punto privado solo lo ve el equipo.
            </p>
          </div>
        )}
        {exacta && trazo.cerrado && (
          <p>El contorno se publica en el recorrido 3D mientras el permiso del propietario esté vigente.</p>
        )}
        {!exacta && (
          <QueVeElVisitante
            conContorno={trazo.cerrado}
            paraje={paraje}
            precision={marcas.precision}
            conZona={Boolean(puntos.publico) && marcas.precision !== "exacta"}
          />
        )}
        <details ref={privados} className={ui.detalles} onToggle={(e) => setVerPrivados(e.currentTarget.open)}>
          <summary><Icono nombre="candado" /> {exacta ? "Entrada y punto privado" : "Datos privados del equipo"} <Icono nombre="abajo" /></summary>
          <p className={p.muted}>{exacta
            ? "La entrada confirmada es obligatoria para una ubicación exacta. El punto privado es opcional."
            : "El punto privado y la entrada son opcionales. Solo los ve el equipo."}</p>
          <fieldset className={u.puntos}>
            <legend>{exacta ? "Puntos guardados" : <>En el mapa privado <small>Opcional</small></>}</legend>
            <p className={p.muted}>{fijo ? "Así quedó guardado." : "Elegí qué marcar y tocá el mapa o escribí las coordenadas."}</p>
            {fila("privado")}
            {fila("entrada")}
            {filaDelContorno()}
          </fieldset>
          <Mapa
            visible={verPrivados}
            puntos={{ ...(puntos.privado && { privado: puntos.privado }), ...(puntos.entrada && { entrada: puntos.entrada }) }}
            limites={!dibujando}
            dibujo={{
              trazo,
              ...(dibujando && {
                editar: {
                  mover: (esquina, par) =>
                    trazar((antes) => ({ ...antes, vertices: antes.vertices.map((v, i) => (i === esquina ? par : v)) })),
                  cerrar,
                },
              }),
            }}
            herramientas={herramientas}
            satelite={{ clave: claveDeImagen }}
            sinMapa={
              fijo
                ? "Los puntos están guardados."
                : lote
                  ? "Podés escribir las coordenadas de cada punto, confirmar la fracción y guardar igual."
                  : "Podés escribir las coordenadas de cada punto y guardar igual."
            }
            alCambiar={setConMapa}
            {...(!fijo && !ocupado && {
              guia: guia(),
              alTocar: (par) => {
                if (activo !== "contorno") poner(activo, escribir(par));
                else if (!trazo.cerrado) trazar((antes) => ({ ...antes, vertices: [...antes.vertices, par] }));
              },
            })}
          />
          {!lote && trazo.cerrado && (
            <div className={p.box}>
              <h2>Superficies</h2>
              <div className={e.kv}>
                <span>Superficie ofrecida</span>
                <b>{superficie}</b>
              </div>
              <div className={e.kv}>
                <span>Medida del dibujo</span>
                <b>{dichoDelTrazo(trazo)}</b>
              </div>
              <p className={`${p.muted} ${p.small} ${u.nota}`}>
                Se publica la ofrecida. La del dibujo es solo para controlar.
              </p>
            </div>
          )}
        </details>
        {!fijo && !conflicto && (
          <button type="button" className={u.enlace} disabled={ocupado || impedido || !cambiado}
            onClick={() => void guardar(version)}>
            <Icono nombre="guardar" /> {ocupado ? "Guardando…" : "Guardar ubicación"}
          </button>
        )}
      </fieldset>
      {listo > 0 && <p key={listo} className={p.listo} role="status">Ubicación guardada</p>}
    </PasoCarga>
  );
}
