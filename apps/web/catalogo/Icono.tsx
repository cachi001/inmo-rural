const trazos = {
  buscar: "M20 20l-5-5 M17 10a7 7 0 1 1-14 0a7 7 0 1 1 14 0",
  lugar: "M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 0 1 16 0 M15 10a3 3 0 1 1-6 0a3 3 0 1 1 6 0",
  mapa: "M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2z M9 3v16M15 5v16",
  filtro: "M3 6h5m4 0h9 M3 17h10m4 0h4M12 6a2 2 0 1 1-4 0a2 2 0 1 1 4 0M17 17a2 2 0 1 1-4 0a2 2 0 1 1 4 0",
  foto: "M3 4h18v16H3z M3 17l5-6 5 5 3-4 5 6 M15 8h.01",
  chat: "M4 16a9 9 0 1 1 4 4l-5 1z M8 10h8 M8 14h5",
  lista: "M4 6h16M4 12h16M4 18h16",
  ampliar: "M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5",
  check: "M5 12l5 5 10-11",
};

export function Icono({ de }: { de: keyof typeof trazos }) {
  return (
    <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none"
      stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
      <path d={trazos[de]} />
    </svg>
  );
}
