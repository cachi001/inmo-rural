import estilos from "./panel.module.css";

const TRAZOS = {
  propiedades: ["M3 11 12 4l9 7", "M5 10v10h14V10", "M10 20v-6h4v6"],
  inmobiliaria: ["M4 4a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v17H4Z", "M15 9h5v12h-5M8 7h3M8 11h3M8 15h3"],
  perfil: ["M12 4a4 4 0 1 0 0 8a4 4 0 1 0 0-8Z", "M4 21a8 8 0 0 1 16 0"],
  salir: ["M10 4H5v16h5M14 8l4 4-4 4M18 12H9"],
  flecha: ["m8 10 4-4 4 4M8 14l4 4 4-4"],
} as const;

export function Icono({ nombre }: { nombre: keyof typeof TRAZOS }) {
  return (
    <svg className={estilos.ic} viewBox="0 0 24 24" aria-hidden="true">
      {TRAZOS[nombre].map((d) => (
        <path key={d} d={d} />
      ))}
    </svg>
  );
}
