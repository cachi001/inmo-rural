import {
  type Campos, type Errores, type Loteo, LOTEO_NUEVO, OPERACIONES,
  SIMBOLO, TIPOS, TIPOS_DEL_FORMULARIO, unidadDe,
} from "./ficha";
import { Icono } from "./Icono";
import { mostrarSuperficie } from "./lectura";
import { lecturaDe } from "./VistaPrevia";
import ui from "./carga.module.css";
import estilos from "./panel.module.css";

type Texto = Exclude<keyof Campos, "tipo" | "loteo" | "operacion" | "modo" | "moneda" | "base">;
type Props = {
  campos: Campos;
  errores: Errores;
  cambiar: (valores: Partial<Campos>) => void;
  revisar: (campo: keyof Errores) => void;
  alta: boolean;
  identidadFija: boolean;
  operacionFija: boolean;
  parte: boolean;
  elegirParte: (valor: boolean) => void;
  loteos: readonly Loteo[];
  fraccion: string | undefined;
};

const GUARDAR = "Obligatorio para guardar";
const ENVIAR = "Obligatorio para enviar";
const OPCIONAL = "Opcional";
const MODOS = { pendiente: "Pendiente", consultar: "A consultar", informado: "Informado" } as const;

export function CamposDeCarga({
  campos, errores, cambiar, revisar, alta, identidadFija, operacionFija, parte, elegirParte, loteos, fraccion,
}: Props) {
  const casa = campos.tipo === "casa";
  const lote = campos.tipo === "lote";
  const otro = campos.tipo === "departamento" || campos.tipo === "local";
  const requisito = otro ? OPCIONAL : ENVIAR;

  const texto = (campo: Texto, etiqueta: string, condicion: string, maxLength?: number, placeholder?: string) => {
    const error = errores[campo as keyof Errores];
    const numero = campo === "ofrecida" || campo === "cubierta" || campo === "terreno" || campo === "importe";
    const fijo = identidadFija && (campo === "referencia" || campo === "numero_lote" || campo === "loteo_nombre");
    return (
      <div>
        <label htmlFor={campo}>{etiqueta} <small>{fijo ? "Fijo" : condicion}</small></label>
        <input
          id={campo} value={campos[campo]} maxLength={maxLength} placeholder={placeholder}
          required={condicion === GUARDAR && !fijo} disabled={fijo}
          inputMode={numero ? "decimal" : "text"}
          onChange={(e) => cambiar({ [campo]: campo === "referencia" ? e.target.value.toUpperCase() : e.target.value })}
          onBlur={() => { if (numero) revisar(campo); }}
          aria-invalid={!!error}
          aria-describedby={error ? campo + "-error" : campo === "referencia" ? "formato" : undefined}
        />
        {error && <p id={campo + "-error"} className={estilos.err} role="alert">{error}</p>}
        {campo === "referencia" && <p id="formato">Hasta 40 caracteres. Usá letras, números o guiones.</p>}
      </div>
    );
  };

  const tipoDePropiedad = (tipo: Campos["tipo"]) => (
    <label key={tipo}>
      <input type="radio" name="tipo" value={tipo} checked={campos.tipo === tipo}
        onChange={() => {
          elegirParte(false);
          cambiar({ tipo, loteo: "", numero_lote: "", loteo_nombre: "" });
        }}
      />
      {!["departamento", "local"].includes(tipo) && (
        <Icono nombre={tipo === "campo" ? "campo" : tipo === "lote" ? "lote" : "propiedades"} />
      )}
      {TIPOS[tipo]}
    </label>
  );

  const aviso = <p className={ui.nota}>Por ahora solo podés guardar este tipo como borrador.</p>;
  if (alta) return (
    <>
      <div>
        <h2>Identificá la propiedad</h2>
        <p>{lote && parte ? "Completá también el loteo y el número de lote." : "Con estos tres datos ya podés guardar un borrador."}</p>
      </div>
      {texto("referencia", "Referencia", GUARDAR, 40, "Ej. CA-014")}
      <fieldset disabled={identidadFija}>
        <legend>Tipo de propiedad <small>{GUARDAR}</small></legend>
        <div className={ui.opciones + " " + ui.tipos}>
          {TIPOS_DEL_FORMULARIO.slice(0, 3).map(tipoDePropiedad)}
        </div>
        <details className={ui.otros} open={otro || undefined}>
          <summary>Otros tipos · Solo borrador{otro && " · " + TIPOS[campos.tipo]}</summary>
          <div className={ui.opciones}>{TIPOS_DEL_FORMULARIO.slice(3).map(tipoDePropiedad)}</div>
        </details>
        {otro && aviso}
      </fieldset>
      {lote && (
        <fieldset className={ui.grupo} disabled={identidadFija}>
          <legend>A qué pertenece <small>{GUARDAR}</small></legend>
          <div className={ui.opciones}>
            <label>
              <input type="radio" name="pertenencia" checked={!parte} onChange={() => {
                elegirParte(false);
                cambiar({ loteo: "", numero_lote: "", loteo_nombre: "" });
              }} /> Lote suelto
            </label>
            <label>
              <input type="radio" name="pertenencia" checked={parte} onChange={() => elegirParte(true)} /> Parte de un loteo
            </label>
          </div>
          {parte && (
            <div className={ui.dos}>
              <div>
                <label htmlFor="loteo">Loteo <small>{GUARDAR}</small></label>
                <select id="loteo" value={campos.loteo} required
                  aria-invalid={!!errores.loteo} aria-describedby={errores.loteo ? "loteo-error" : undefined}
                  onChange={(e) => cambiar({ loteo: e.target.value, loteo_nombre: "" })}>
                  <option value="">Elegí un loteo</option>
                  {loteos.map(({ id, nombre }) => <option key={id} value={id}>{nombre}</option>)}
                  <option value={LOTEO_NUEVO}>+ Cargar un loteo nuevo</option>
                </select>
                {errores.loteo && <p className={estilos.err} id="loteo-error" role="alert">{errores.loteo}</p>}
              </div>
              {texto("numero_lote", "Número de lote", GUARDAR, 80)}
              {campos.loteo === LOTEO_NUEVO && texto("loteo_nombre", "Nombre del loteo", GUARDAR, 80)}
            </div>
          )}
        </fieldset>
      )}
      <fieldset disabled={operacionFija}>
        <legend>Operación <small>{GUARDAR}</small></legend>
        <div className={ui.opciones}>
          {(["venta", "alquiler"] as const).map((operacion) => (
            <label key={operacion}>
              <input type="radio" name="operacion" checked={campos.operacion === operacion} onChange={() => cambiar({ operacion })} />
              {OPERACIONES[operacion]}
            </label>
          ))}
        </div>
      </fieldset>
      <p className={ui.nota}>
        <Icono nombre="candado" />
        Al guardar, la referencia, el tipo y la operación quedan fijos.{lote && " La pertenencia al loteo y el número también."} Revisalos antes de seguir.
      </p>
    </>
  );

  const { area, valor, porHa, total } = lecturaDe(campos);
  const cambiarUnidad = (base: Campos["base"]) => {
    if (campos.importe.trim() && !window.confirm("Al cambiar la unidad, vas a tener que escribir el importe de nuevo. ¿Querés seguir?")) return;
    cambiar({ base, importe: "" });
  };
  return (
    <>
      <div>
        <h2>Datos de la propiedad</h2>
        {otro ? aviso : <p>Podés guardar aunque todavía falten datos para enviar.</p>}
      </div>
      {lote && campos.numero_lote && (
        <div>
          <div className={ui.dos}>
            {texto("loteo_nombre", "Loteo", GUARDAR)}
            {texto("numero_lote", "Número de lote", GUARDAR)}
          </div>
          <p>No se cambian después de cargarlo.</p>
        </div>
      )}
      <div className={ui.dos}>
        {texto("nombre", "Nombre", requisito, 80, "Ej. Campo Los Aromos")}
        {texto("paraje", "Paraje o zona", requisito, 80, "Ej. Las Acacias, Tandil")}
        {casa ? (
          <>
            {texto("cubierta", "Superficie cubierta (m²)", ENVIAR)}
            {texto("terreno", "Superficie del terreno (m²)", OPCIONAL)}
          </>
        ) : (
          <>
            {texto("ofrecida", "Superficie ofrecida (" + SIMBOLO[unidadDe(campos.tipo)] + ")", requisito)}
            {area && !lote && <p className={ui.equivalencia}><Icono nombre="lote" /> Equivale a <b>{mostrarSuperficie(area, "m2")} m²</b></p>}
          </>
        )}
      </div>
      {fraccion && <p className={ui.nota}>La fracción está confirmada con {fraccion} m². Si cambiás la superficie, hay que confirmarla de nuevo.</p>}
      <fieldset className={ui.grupo}>
        <legend>Precio <small>{requisito}</small></legend>
        <div className={ui.opciones}>
          {(["pendiente", "consultar", "informado"] as const).map((modo) => (
            <label key={modo}>
              <input type="radio" name="modo" checked={campos.modo === modo} onChange={() => cambiar({ modo })} />
              {MODOS[modo]}
            </label>
          ))}
        </div>
        {campos.modo === "informado" ? (
          <>
            <div className={ui.importes}>
              <div>
                <label htmlFor="moneda">Moneda <small>Obligatoria</small></label>
                <select id="moneda" required value={campos.moneda} onChange={(e) => cambiar({ moneda: e.target.value as Campos["moneda"] })}>
                  <option>USD</option><option>ARS</option>
                </select>
              </div>
              {texto("importe", casa ? "Importe total" : "Importe", GUARDAR)}
              {!casa && (
                <div>
                  <label htmlFor="base">Unidad de precio <small>Obligatoria</small></label>
                  <select id="base" required value={campos.base} onChange={(e) => cambiarUnidad(e.target.value as Campos["base"])}>
                    <option value="total">Precio total</option>
                    <option value="ha">Por hectárea</option>
                  </select>
                </div>
              )}
            </div>
            {valor && (
              <p className={ui.calculo} aria-live="polite">
                {porHa && (area ? mostrarSuperficie(area, "ha") + " ha × " + valor : valor + " por ha")}
                <b>{total ? total + " en total" : area
                  ? "El total es menor a un centavo. Se muestra solo el precio por hectárea."
                  : "Falta la superficie para calcular el total"}</b>
              </p>
            )}
          </>
        ) : <p>{campos.modo === "pendiente" ? "Podés guardar sin precio y completarlo después." : "El precio se muestra como «A consultar»."}</p>}
      </fieldset>
      <details className={ui.detalles}>
        <summary>Más detalles <small>Opcional</small> <Icono nombre="abajo" /></summary>
        <div className={ui.dos}>
          {texto("uso_actual", "Uso actual", OPCIONAL, 200)}
          {texto("acceso", "Acceso", OPCIONAL, 200)}
          {texto("agua", "Agua", OPCIONAL, 200)}
          {texto("mejoras", "Mejoras", OPCIONAL, 200)}
          {texto("financiacion", "Financiación", OPCIONAL, 200)}
        </div>
        <label htmlFor="descripcion">Descripción pública <small>{OPCIONAL}</small></label>
        <textarea id="descripcion" maxLength={2000} value={campos.descripcion}
          onChange={(e) => cambiar({ descripcion: e.target.value })} />
      </details>
    </>
  );
}
