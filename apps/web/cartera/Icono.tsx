import estilos from "./panel.module.css";

const TRAZOS = {
  seguir: ["M5 12h14m-6-6 6 6-6 6"],
  campo: ["M6 16v5M5 16a3 3 0 0 1-1-6 3 3 0 0 1 6 0 3 3 0 0 1-1 6Z", "M12 6l3-4 5 8h-2l4 7h-9m3 0v4"],
  lote: ["m2 16 10-5 10 5-10 5Z", "M12 14V2l7 3-7 3M7 14l10 5M7 19l10-5"],
  candado: ["M5 10h14v11H5ZM8 10V7a4 4 0 0 1 8 0v3M12 15v1"],
  vista: ["M2 12q10-16 20 0-10 16-20 0Z", "M9 12a3 3 0 1 0 6 0 3 3 0 1 0-6 0"],
  propiedades: ["M3 11 12 4l9 7", "M5 10v10h14V10", "M10 20v-6h4v6"],
  inmobiliaria: ["M4 4a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v17H4Z", "M15 9h5v12h-5M8 7h3M8 11h3M8 15h3"],
  usuarios: ["M9 5a3.5 3.5 0 1 0 0 7a3.5 3.5 0 1 0 0-7Z", "M2.5 20a6.5 6.5 0 0 1 13 0", "M16 5.5a3.5 3.5 0 0 1 0 6.5M18 14a6.5 6.5 0 0 1 3.5 6"],
  perfil: ["M12 4a4 4 0 1 0 0 8a4 4 0 1 0 0-8Z", "M4 21a8 8 0 0 1 16 0"],
  salir: ["M10 4H5v16h5M14 8l4 4-4 4M18 12H9"],
  foto: ["M4 7h4l2-3h4l2 3h4v13H4Z", "M12 10a3.5 3.5 0 1 0 0 7a3.5 3.5 0 1 0 0-7Z"],
  abajo: ["m6 9 6 6 6-6"],
  flecha: ["m8 10 4-4 4 4M8 14l4 4 4-4"],
  mas: ["M12 5v14M5 12h14"],
  menu: ["M4 7h16M4 12h16M4 17h16"],
  volver: ["M19 12H5M11 18l-6-6 6-6"],
  editar: ["M4 20h4L19 9l-4-4L4 16Z", "m13.5 6.5 4 4"],
  guardar: ["M5 4h11l3 3v13H5Z", "M8 4v5h7V4M8 20v-6h8v6"],
  datos: ["M6 3h9l4 4v14H6Z", "M9 11h7M9 15h7M9 7h3"],
  lugar: ["M12 21s7-6.2 7-11.5a7 7 0 1 0-14 0C5 14.800 12 21 12 21Z", "M12 7a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5Z"],
  superficie: ["M4 4h16v16H4Z", "M4 9h4M4 14h4M9 20v-4M14 20v-4"],
  precio: ["M3 12V4h8l10 10-8 8Z", "M7.5 8h.01"],
  operacion: ["M4 9h14l-4-4M20 15H6l4 4"],
  agua: ["M12 3s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11Z"],
  camino: ["M8 3 4 21M16 3l4 18M12 5v2M12 11v2M12 17v2"],
  mejoras: ["m12 3 2.7 5.6 6.1.8-4.5 4.2 1.2 6-5.500-3-5.500 3 1.200-6L3.200 9.400l6.100-.8Z"],
  buscar: ["M11 4a7 7 0 1 0 0 14a7 7 0 1 0 0-14Z", "m16 16 4 4"],
  reloj: ["M12 2a10 10 0 1 0 0 20 10 10 0 1 0 0-20", "M12 6v6l4 2"],
  alerta: ["M12 3 2 20h20Z", "M12 10v4M12 17h.01"],
  tilde: ["m5 12 5 5 9-10"],
  aprobar: ["m9 11 3 3 8-8", "M20 12v7a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h11"],
  deshacer: ["M9 7 4 12l5 5", "M4 12h10a6 6 0 0 1 6 6"],
  canales: ["M4 10v4h4l7 4V6l-7 4Z", "M18 9a4 4 0 0 1 0 6"],
  respuesta: ["M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"],
} as const;

export type NombreDeIcono = keyof typeof TRAZOS;

export function Icono({ nombre }: { nombre: NombreDeIcono }) {
  return (
    <svg className={estilos.ic} viewBox="0 0 24 24" aria-hidden="true">
      {TRAZOS[nombre].map((d) => (
        <path key={d} d={d} />
      ))}
    </svg>
  );
}
