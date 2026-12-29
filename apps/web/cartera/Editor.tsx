"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { type FormEvent, useRef, useState, useTransition } from "react";

import { cargarPropiedad, guardarBorrador } from "./acciones";
import {
  armarEdicion,
  type Campos,
  diferencias,
  type Errores,
  type Extras,
  type Loteo,
  LOTEO_NUEVO,
  OPERACIONES,
  SIMBOLO,
  SIN_CONFIRMAR,
  superficieDe,
  TIPOS,
  TIPOS_DEL_FORMULARIO,
  unidadDe,
} from "./ficha";
import { Icono } from "./Icono";
import type { Creado, Resultado } from "./guardado";
import { leerImporte, leerSuperficie, mostrarImporte, totalPorHectarea } from "./lectura";
import estilos from "./panel.module.css";
import { Pasos } from "./Pasos";

type Conflicto = Extract<Resultado, { tipo: "conflicto" }>;
type Destino = { id: string; version: number };
type CampoDeTexto = Exclude<keyof Campos, "tipo" | "loteo" | "operacion" | "modo" | "moneda" | "base">;

const MODOS = [
  ["pendiente", "Pendiente"],
  ["consultar", "A consultar"],
  ["informado", "Informado"],
] as const;
const BASES = [
  ["total", "Precio total"],
  ["ha", "Por hectárea"],
] as const;

export function Editor({
  slug,
  inicial,
  extras,
  loteos = [],
  fraccionConfirmada = false,
  oferta,
}: {
  slug: string;
  inicial: Campos;
  extras: Extras;
  /** Los loteos ya cargados, para el alta de un lote. */
  loteos?: readonly Loteo[];
  /** Cambiar la superficie anula esa confirmación. */
  fraccionConfirmada?: boolean;
  /** Sin oferta es un alta. */
  oferta?: Destino;
}) {
  const router = useRouter();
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

  const nueva = !oferta;
  const propiedad = `/panel/${slug}/propiedad/${inicial.referencia.toLowerCase()}`;
  const cambiado = JSON.stringify(campos) !== JSON.stringify(guardado);
  const casa = campos.tipo === "casa";
  const lote = campos.tipo === "lote";
  const unidad = unidadDe(campos.tipo);

  /** La misma intención lleva la misma clave; si cambia el contenido, cambia la clave. */
  const clave = (...intencion: unknown[]): string => {
    const firma = JSON.stringify(intencion);
    const anterior = claves.current.get(firma);
    if (anterior) return anterior;
    const otra = crypto.randomUUID();
    claves.current.set(firma, otra);
    return otra;
  };

  const poner = <C extends keyof Campos>(campo: C, valor: Campos[C]) => {
    setCampos((antes) => ({ ...antes, [campo]: valor }));
    setErrores((antes) => ({ ...antes, [campo]: undefined }));
  };

  /** Al salir de un campo se avisa solo lo que está mal escrito en ese campo. */
  const revisar = (campo: keyof Errores) => {
    if (!campos[campo].trim()) return;
    const armada = armarEdicion(campos, base);
    setErrores((antes) => ({ ...antes, [campo]: "errores" in armada ? armada.errores[campo] : undefined }));
  };

  const enviar = (en: Destino | undefined, extrasDeEnvio: Extras) => {
    const armada = armarEdicion(campos, extrasDeEnvio);
    if ("errores" in armada) {
      setErrores(armada.errores);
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
          router.push(`/panel/${slug}/propiedad/${resultado.referencia}`);
        } else if (resultado.tipo === "conflicto") {
          setDestino({ id: resultado.ofertaId, version: resultado.version });
          setConflicto(resultado);
        } else if (resultado.tipo === "invalido") {
          setErrores(resultado.errores);
        } else {
          sinConfirmar.current.push(campos);
          setFallo(resultado.mensaje);
          setCreado((antes) => resultado.creado ?? antes);
        }
      } catch {
        sinConfirmar.current.push(campos);
        setFallo(SIN_CONFIRMAR);
      }
    });
  };

  const alEnviar = (evento: FormEvent) => {
    evento.preventDefault();
    if (!guardando && !conflicto) enviar(destino, base);
  };

  const texto = (
    campo: CampoDeTexto,
    etiqueta: string,
    extra: { maxLength?: number; inputMode?: "decimal"; disabled?: boolean; placeholder?: string } = {},
  ) => {
    const error = errores[campo as keyof Errores];
    const numerico = campo === "ofrecida" || campo === "cubierta" || campo === "terreno" || campo === "importe";
    return (
      <div className={estilos.field}>
        <label htmlFor={campo}>{etiqueta}</label>
        <input
          id={campo}
          value={campos[campo]}
          onChange={(e) => poner(campo, campo === "referencia" ? e.target.value.toUpperCase() : e.target.value)}
          {...(numerico && { onBlur: () => revisar(campo) })}
          {...(error && { "aria-invalid": true, "aria-describedby": `${campo}-error` })}
          {...extra}
        />
        {error && (
          <p className={estilos.err} id={`${campo}-error`} role="alert">
            <Icono nombre="alerta" />
            {error}
          </p>
        )}
      </div>
    );
  };

  const opciones = <V extends string>(
    nombre: "modo" | "base",
    lista: readonly (readonly [V, string])[],
    elegido: string,
    elegir: (valor: V) => void,
  ) => (
    <div className={estilos.seg} role="radiogroup" aria-label={nombre === "modo" ? "Precio" : "El importe es"}>
      {lista.map(([valor, etiqueta]) => (
        <label key={valor}>
          <input type="radio" name={nombre} checked={elegido === valor} onChange={() => elegir(valor)} />
          {etiqueta}
        </label>
      ))}
    </div>
  );

  const leido = () => {
    const importe = leerImporte(campos.importe);
    if (importe === null) return null;
    const monto = `${campos.moneda} ${mostrarImporte(importe, true)}`;
    if (casa || campos.base === "total") {
      return (
        <p className={estilos.leido}>
          Se lee <b>{monto}</b>, precio total.
        </p>
      );
    }
    const area = leerSuperficie(campos.ofrecida, unidad);
    return (
      <p className={estilos.leido}>
        Se lee <b>{monto} por hectárea</b>.
        <br />
        {area ? (
          <>
            Total por {superficieDe(campos.tipo, area)}:{" "}
            <b>
              {campos.moneda} {mostrarImporte(totalPorHectarea(importe, area), true)}
            </b>
          </>
        ) : (
          "Total: pendiente, falta la superficie ofrecida."
        )}
      </p>
    );
  };

  const suLoteo = () => {
    if (!nueva) {
      if (!inicial.numero_lote) return null;
      return (
        <div className={estilos.loteo}>
          <div className={estilos.grid2}>
            {texto("loteo_nombre", "Loteo", { disabled: true })}
            {texto("numero_lote", "Número de lote", { disabled: true })}
          </div>
          <p className={estilos.leido}>No se cambian después de cargarlo.</p>
        </div>
      );
    }
    const fijo = !!destino || !!creado;
    const elegir = (loteo: string) => poner("loteo", loteo);
    return (
      <div className={estilos.loteo}>
        <fieldset className={estilos.seg} aria-label="A qué pertenece" disabled={fijo}>
          <label>
            <input type="radio" name="loteo" checked={!campos.loteo} onChange={() => elegir("")} />
            Lote suelto
          </label>
          <label>
            <input
              type="radio"
              name="loteo"
              checked={!!campos.loteo}
              onChange={() => elegir(loteos[0]?.id ?? LOTEO_NUEVO)}
            />
            Parte de un loteo
          </label>
        </fieldset>
        {campos.loteo ? (
          <div className={estilos.grid2}>
            <div className={estilos.field}>
              <label htmlFor="loteo">Loteo</label>
              <select id="loteo" value={campos.loteo} disabled={fijo} onChange={(e) => elegir(e.target.value)}>
                {loteos.map(({ id, nombre }) => (
                  <option key={id} value={id}>
                    {nombre}
                  </option>
                ))}
                <option value={LOTEO_NUEVO}>+ Cargar un loteo nuevo</option>
              </select>
            </div>
            {texto("numero_lote", "Número de lote", { maxLength: 80, disabled: fijo })}
            {campos.loteo === LOTEO_NUEVO && (
              <div className={estilos.entero}>
                {texto("loteo_nombre", "Nombre del loteo", { maxLength: 80, disabled: fijo })}
                <p className={estilos.leido}>Solo agrupa los lotes. No se publica ni lleva cuenta de cuántos quedan.</p>
              </div>
            )}
          </div>
        ) : (
          <p className={`${estilos.leido} ${estilos.pegado}`}>No pertenece a ningún loteo.</p>
        )}
      </div>
    );
  };

  const nombre = inicial.nombre || "Sin nombre";
  return (
    <form onSubmit={alEnviar} noValidate>
      <Link
        className={estilos.back}
        href={nueva ? `/panel/${slug}` : propiedad}
      >
        <Icono nombre="volver" /> Volver a {nueva ? "Propiedades" : nombre}
      </Link>
      <div className={estilos.head}>
        <div>
          <h1>{nueva ? "Nueva propiedad" : "Editar datos"}</h1>
          <p className={estilos.muted}>{nueva ? "Se guarda como borrador" : nombre}</p>
        </div>
        <div className={estilos.row}>
          {!conflicto && (
            <button type="submit" className={estilos.btn} disabled={guardando}>
              <Icono nombre="guardar" /> Guardar borrador
            </button>
          )}
        </div>
      </div>
      <Pasos actual="Datos" base={nueva ? undefined : propiedad} cambiado={cambiado} />
      {fallo && (
        <div className={`${estilos.alerta} ${estilos.falla}`} role="alert">
          <h2>
            <Icono nombre="alerta" /> No se guardó
          </h2>
          <p>{fallo}</p>
        </div>
      )}
      {conflicto && (
        <div className={`${estilos.alerta} ${estilos.aviso}`} role="alert">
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
      <div className={estilos.cols}>
        <div className={estilos.box}>
          <h2>
            <Icono nombre="datos" /> Datos
          </h2>
          <div className={estilos.grid2}>
            {texto("nombre", "Nombre", { maxLength: 80 })}
            {texto("referencia", "Referencia", { maxLength: 40, disabled: !!destino || !!creado })}
            <div className={estilos.field}>
              <label htmlFor="tipo">Tipo</label>
              <select
                id="tipo"
                value={campos.tipo}
                disabled={!!destino || !!creado}
                onChange={(e) => poner("tipo", e.target.value as Campos["tipo"])}
              >
                {TIPOS_DEL_FORMULARIO.map((tipo) => (
                  <option key={tipo} value={tipo}>
                    {TIPOS[tipo]}
                  </option>
                ))}
              </select>
            </div>
            <div className={estilos.field}>
              <label htmlFor="operacion">Operación</label>
              <select
                id="operacion"
                value={campos.operacion}
                disabled={!!destino || creado === "oferta"}
                onChange={(e) => poner("operacion", e.target.value as Campos["operacion"])}
              >
                {Object.entries(OPERACIONES).map(([valor, etiqueta]) => (
                  <option key={valor} value={valor}>
                    {etiqueta}
                  </option>
                ))}
              </select>
            </div>
            {lote && suLoteo()}
            {texto("paraje", "Paraje", { maxLength: 80 })}
            <div />
            {casa ? (
              <>
                {texto("cubierta", "Superficie cubierta (m²)", { inputMode: "decimal" })}
                {texto("terreno", "Superficie del terreno (m², opcional)", { inputMode: "decimal" })}
              </>
            ) : (
              <>
                {texto("ofrecida", `Superficie ofrecida (${SIMBOLO[unidad]})`, { inputMode: "decimal" })}
                <div />
                {fraccionConfirmada && (
                  <p className={`${estilos.leido} ${estilos.entero}`}>
                    La fracción está confirmada con {guardado.ofrecida} m². Si cambiás la superficie, hay que confirmarla
                    de nuevo.
                  </p>
                )}
              </>
            )}
            {texto("uso_actual", "Uso actual", { maxLength: 200 })}
            {texto("acceso", "Acceso", { maxLength: 200 })}
            {texto("agua", "Agua", { maxLength: 200 })}
            {texto("mejoras", "Mejoras", { maxLength: 200 })}
          </div>
          <div className={estilos.field}>
            <label htmlFor="descripcion">Descripción pública</label>
            <textarea
              id="descripcion"
              maxLength={2000}
              value={campos.descripcion}
              onChange={(e) => poner("descripcion", e.target.value)}
            />
          </div>
        </div>
        <div className={estilos.box}>
          <h2>
            <Icono nombre="precio" /> Precio
          </h2>
          {opciones("modo", MODOS, campos.modo, (modo) => poner("modo", modo))}
          {campos.modo === "informado" ? (
            <>
              <div className={estilos.field}>
                <label htmlFor="moneda">Moneda</label>
                <select
                  id="moneda"
                  value={campos.moneda}
                  onChange={(e) => poner("moneda", e.target.value as Campos["moneda"])}
                >
                  <option>USD</option>
                  <option>ARS</option>
                </select>
              </div>
              {texto("importe", "Importe", { inputMode: "decimal" })}
              {!casa && opciones("base", BASES, campos.base, (b) => poner("base", b))}
              {leido()}
            </>
          ) : (
            <p className={`${estilos.muted} ${estilos.small} ${estilos.field}`}>
              {campos.modo === "pendiente" ? "Sin precio todavía. Se puede guardar igual." : "Se muestra «A consultar»."}
            </p>
          )}
          {texto("financiacion", "Financiación", { maxLength: 200, placeholder: "Solo si la hay" })}
        </div>
      </div>
    </form>
  );
}
