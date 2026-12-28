export function BotonReintentar({
  consultando,
  alReintentar,
}: {
  consultando: boolean;
  alReintentar: () => void;
}) {
  return (
    <button
      className="btn primary"
      type="button"
      disabled={consultando}
      onClick={alReintentar}
    >
      {consultando ? "Consultando…" : "Volver a intentar"}
    </button>
  );
}
