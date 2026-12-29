"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useRef, useState } from "react";

import { Icono } from "../cartera/Icono";
import p from "../cartera/panel.module.css";
import { Pasos } from "../cartera/Pasos";
import { crearIntentos, type Intentos } from "../comun/intento";
import type { Acceso } from "../ingreso/consultarSesion";
import { Aviso } from "../revision/Partes";
import { guardarUbicacion } from "./acciones";
import {
  type Clave,
  CLAVES,
  demasiadoCerca,
  diferencias,
  distancia,
  escribir,
  type Escrito,
  type Lugar,
  lugarDe,
  marcasDe,
  type Precision,
  PRECISIONES,
  puntoDe,
  PUNTOS,
  type Resultado,
  SIN_CONFIRMAR,
} from "./datos";
import { Mapa, type Puntos } from "./Mapa";
import { Pin, QueVeElVisitante } from "./Partes";
import u from "./ubicacion.module.css";

export type Props = {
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
};

type Conflicto = Extract<Resultado, { tipo: "conflicto" }>;

export function Ubicacion({ slug, perfil, oferta, revision, cerrada, publicada, titulo, paraje, lugar }: Props) {
  const router = useRouter();
  const intentos = useRef<Intentos>(undefined);
  const [guardado, setGuardado] = useState(() => marcasDe(lugar));
  const [marcas, setMarcas] = useState(guardado);
  const [version, setVersion] = useState(oferta.version);
  const [activo, setActivo] = useState<Clave>("privado");
  /** Puntos que ya se intentaron escribir: antes de eso no se marca el error. */
  const [revisados, setRevisados] = useState<readonly Clave[]>([]);
  const [conMapa, setConMapa] = useState(true);
  const [ocupado, setOcupado] = useState(false);
  const [fallo, setFallo] = useState<string>();
  const [conflicto, setConflicto] = useState<Conflicto>();
  const [listo, setListo] = useState(0);

  const encargado = perfil === "encargado";
  const exacta = lugar.precision === "exacta";
  const fijo = revision.estado !== "borrador" || cerrada || exacta;
  const base = `/panel/${slug}/propiedad/${oferta.referencia}`;
  const cambiado = JSON.stringify(marcas) !== JSON.stringify(guardado);
  const cerca = demasiadoCerca(marcas);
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

  const guardar = async (sobre: number) => {
    if (ocupado) return;
    const armado = lugarDe(marcas);
    if ("errores" in armado) {
      setRevisados(CLAVES);
      setActivo(armado.errores[0] ?? activo);
      return;
    }
    setFallo(undefined);
    setOcupado(true);
    intentos.current ??= crearIntentos();
    let r: Resultado;
    try {
      const { clave } = intentos.current.para([sobre, armado.lugar]);
      r = await guardarUbicacion(slug, { id: oferta.id, version: sobre }, revision.id, armado.lugar, clave);
    } catch {
      // Un corte de red: no se sabe si llegó, así que se reintenta con la misma clave.
      r = SIN_CONFIRMAR;
    } finally {
      setOcupado(false);
    }
    if (r.tipo === "error") {
      if (!r.repetible) intentos.current.cerrar();
      setFallo(r.mensaje);
      return;
    }
    intentos.current.cerrar();
    if (r.tipo === "conflicto") {
      setConflicto(r);
      return;
    }
    const actuales = marcasDe(r.lugar);
    setVersion(r.version);
    setGuardado(actuales);
    setMarcas(actuales);
    setConflicto(undefined);
    setListo((antes) => antes + 1);
    router.refresh();
  };

  const fila = (clave: Clave) => {
    const { nombre, detalle, marcado } = PUNTOS[clave];
    const escrito = marcas.escrito[clave];
    const punto = puntos[clave];
    const elegido = activo === clave;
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
        <label className={u.elegir}>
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
            <small>{detalle}</small>
          </span>
          <span className={`${p.st} ${punto ? p.ok : p.off}`}>{punto ? marcado : "Sin marcar"}</span>
        </label>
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
              <button type="button" className={u.enlace} onClick={() => poner(clave, { latitud: "", longitud: "" })}>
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
            más{conMapa ? ", fuera del círculo" : ""}.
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
        <p>Todavía no se puede publicar ni cambiar desde esta pantalla.</p>
      </Aviso>
    );
  } else if (publicada && encargado && !guardado.confirmada && puntoDe(guardado.escrito.entrada)) {
    aviso = (
      <Aviso titulo="Copiada de la versión publicada" tono="bien">
        <p>
          Volvé a confirmar la entrada si sigue siendo la misma. Lo publicado no cambia hasta que se apruebe.
        </p>
      </Aviso>
    );
  }

  const opciones = exacta ? { exacta: "Exacta" } : PRECISIONES;
  return (
    <>
      <Link className={p.back} href={base}>
        <Icono nombre="volver" /> Volver a {titulo}
      </Link>
      <div className={p.head}>
        <div>
          <h1>Ubicación</h1>
          <p className={p.muted}>{titulo}</p>
        </div>
        <div className={p.row}>
          {!fijo && !conflicto && (
            <button
              type="button"
              className={p.btn}
              disabled={ocupado || Boolean(cerca)}
              onClick={() => void guardar(version)}
            >
              <Icono nombre="guardar" /> {ocupado ? "Guardando…" : "Guardar ubicación"}
            </button>
          )}
        </div>
      </div>
      <Pasos actual="Ubicación" base={base} cambiado={cambiado} />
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
                <th>Punto</th>
                <th>Guardado ahora</th>
                <th>Lo tuyo</th>
              </tr>
            </thead>
            <tbody>
              {diferencias(marcasDe(conflicto.lugar), marcas).map((d) => (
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
              <button type="button" disabled={ocupado || Boolean(cerca)} onClick={() => void guardar(conflicto.version)}>
                <b>
                  <Icono nombre="tilde" /> Guardar lo mío
                </b>
                <small>{cerca ? "Primero alejá la zona para el público" : "Reemplaza lo que guardó la otra persona"}</small>
              </button>
              <button
                type="button"
                disabled={ocupado}
                onClick={() => {
                  const actuales = marcasDe(conflicto.lugar);
                  setGuardado(actuales);
                  setMarcas(actuales);
                  setVersion(conflicto.version);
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
      <div className={u.columnas}>
        <Mapa
          puntos={puntos}
          limites
          sinMapa={fijo ? "Los puntos están guardados." : "Podés escribir las coordenadas de cada punto y guardar igual."}
          alCambiar={setConMapa}
          {...(!fijo && {
            guia: `Tocá el mapa para ${puntos[activo] ? "mover" : "marcar"}: ${PUNTOS[activo].nombre.toLowerCase()}`,
            alTocar: (par) => poner(activo, escribir(par)),
          })}
        />
        <div>
          <div className={p.box}>
            <fieldset className={u.puntos}>
              <legend>Puntos</legend>
              <p className={`${p.muted} ${p.small} ${u.intro}`}>
                {fijo
                  ? "Así quedaron guardados."
                  : conMapa
                    ? "Elegí uno y marcalo en el mapa."
                    : "Elegí uno y escribí sus coordenadas."}
              </p>
              {CLAVES.map(fila)}
            </fieldset>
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
          <QueVeElVisitante
            paraje={paraje}
            precision={marcas.precision}
            conZona={Boolean(puntos.publico) && marcas.precision !== "exacta"}
          />
        </div>
      </div>
      {listo > 0 && (
        <p key={listo} className={p.listo} role="status">
          Ubicación guardada
        </p>
      )}
    </>
  );
}
