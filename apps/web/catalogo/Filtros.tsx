import { clases } from "../comun/clases";
import e from "./catalogo.module.css";
import { type Busqueda, direccion, hayErrores, LARGO_DE_ZONA } from "./busqueda";

function Opciones({ de }: { de: Record<string, string> }) {
  return Object.entries(de).map(([valor, texto]) => (
    <option key={valor} value={valor}>
      {texto}
    </option>
  ));
}

function Error({ id, texto }: { id: string; texto: string | undefined }) {
  return (
    texto && (
      <p id={id} className={e.error}>
        {texto}
      </p>
    )
  );
}

/** Un formulario común: funciona sin JavaScript y la búsqueda queda en la dirección, para compartirla. */
export function Filtros({ slug, busqueda }: { slug: string; busqueda: Busqueda }) {
  const { campos, errores, puestos, mapa } = busqueda;
  const estado = (campo: keyof typeof errores) =>
    errores[campo]
      ? { className: e.mal, "aria-invalid": true as const, "aria-describedby": `error-${campo}` }
      : {};
  return (
    <details className={e.filtros} open={hayErrores(errores)}>
      <summary>Filtros{puestos > 0 && ` (${puestos})`}</summary>
      <form action={`/${slug}`} method="get">
        <label className={clases(e.campo, e.tres)}>
          <span>Tipo</span>
          <select name="tipo" defaultValue={campos.tipo}>
            <Opciones de={{ "": "Todos", campo: "Campo", casa: "Casa", lote: "Lote" }} />
          </select>
        </label>
        <label className={clases(e.campo, e.tres)}>
          <span>Operación</span>
          <select name="operacion" defaultValue={campos.operacion}>
            <Opciones de={{ "": "Todas", venta: "Venta", alquiler: "Alquiler" }} />
          </select>
        </label>
        <div className={clases(e.campo, e.zona)}>
          <label htmlFor="zona">Zona</label>
          <input
            id="zona"
            name="zona"
            defaultValue={campos.zona}
            maxLength={LARGO_DE_ZONA}
            placeholder="Paraje, partido o localidad"
            {...estado("zona")}
          />
          <Error id="error-zona" texto={errores.zona} />
        </div>
        <fieldset className={clases(e.campo, e.siete)}>
          <legend>Superficie</legend>
          <div className={e.superficie}>
            <select name="medida" aria-label="Qué superficie" defaultValue={campos.medida}>
              <Opciones de={{ ofrecida: "Ofrecida", cubierta: "Cubierta", terreno: "Del terreno" }} />
            </select>
            <select name="contar" aria-label="Cómo contar el mínimo" defaultValue={campos.contar}>
              <Opciones de={{ desde: "Desde", mas: "Más de" }} />
            </select>
            <input
              name="min"
              inputMode="decimal"
              autoComplete="off"
              aria-label="Superficie mínima"
              placeholder="Mínimo"
              defaultValue={campos.min}
              {...estado("min")}
            />
            <input
              name="max"
              inputMode="decimal"
              autoComplete="off"
              aria-label="Superficie máxima"
              placeholder="Hasta"
              defaultValue={campos.max}
              {...estado("max")}
            />
            <select name="unidad" aria-label="Unidad de superficie" defaultValue={campos.unidad}>
              <Opciones de={{ ha: "ha", m2: "m²" }} />
            </select>
          </div>
          <Error id="error-min" texto={errores.min} />
          <Error id="error-max" texto={errores.max} />
        </fieldset>
        <fieldset className={clases(e.campo, e.cinco)}>
          <legend>Precio máximo</legend>
          <div className={e.precioMaximo}>
            <select name="moneda" aria-label="Moneda" defaultValue={campos.moneda}>
              <Opciones de={{ USD: "USD", ARS: "ARS" }} />
            </select>
            <input
              name="total"
              inputMode="decimal"
              autoComplete="off"
              aria-label="Precio total máximo"
              placeholder="Total"
              defaultValue={campos.total}
              {...estado("total")}
            />
            <input
              name="hectarea"
              inputMode="decimal"
              autoComplete="off"
              aria-label="Precio máximo por hectárea"
              placeholder="Por hectárea"
              defaultValue={campos.hectarea}
              {...estado("hectarea")}
            />
          </div>
          <Error id="error-total" texto={errores.total} />
          <Error id="error-hectarea" texto={errores.hectarea} />
        </fieldset>
        {mapa && <input type="hidden" name="mapa" value="1" />}
        <div className={e.acciones}>
          <button type="submit" className={e.boton}>
            Buscar
          </button>
          {puestos > 0 && (
            <a className={clases(e.boton, e.segundo)} href={direccion(slug, { mapa })}>
              Limpiar filtros
            </a>
          )}
        </div>
      </form>
    </details>
  );
}
