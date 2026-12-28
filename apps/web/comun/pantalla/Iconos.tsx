/** Los dibujos del panel, como en la maqueta. */
function Icono({ children }: { children: React.ReactNode }) {
  return (
    <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
      {children}
    </svg>
  );
}

export const Puntos = () => (
  <Icono>
    <path d="M12 5h.01M12 12h.01M12 19h.01" strokeWidth="3.6" />
  </Icono>
);
export const Lupa = () => (
  <Icono>
    <circle cx="11" cy="11" r="7" />
    <path d="m20 20-3.5-3.5" />
  </Icono>
);
export const Embudo = () => (
  <Icono>
    <path d="M4 6h16M7 12h10M10 18h4" />
  </Icono>
);
export const Rayas = () => (
  <Icono>
    <path d="M4 7h16M4 12h16M9 17h11" />
  </Icono>
);
export const Cruz = () => (
  <Icono>
    <path d="M6 6l12 12M18 6 6 18" />
  </Icono>
);
