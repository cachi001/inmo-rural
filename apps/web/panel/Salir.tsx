import { SignOutButton } from "@clerk/nextjs";

export function Salir({ className }: { className: string | undefined }) {
  return (
    <SignOutButton redirectUrl="/ingresar">
      <button type="button" className={className}>
        Cerrar sesión
      </button>
    </SignOutButton>
  );
}
