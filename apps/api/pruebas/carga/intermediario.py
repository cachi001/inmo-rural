"""Un intermediario entre el sistema y el almacén real, para perder o retener una respuesta.

Reenvía los bytes sin tocarlos: así la firma de cada pedido sigue valiendo. El almacén recibe el
pedido completo y lo cumple; lo que falla es que quien lo hizo se entere.
"""

import select
import socket
from collections.abc import Callable
from threading import Event, Thread
from types import TracebackType
from typing import Self
from urllib.parse import urlsplit

# Recibe la primera línea del pedido, por ejemplo `PUT /cubeta/clave HTTP/1.1`.
Eleccion = Callable[[str], bool]

BLOQUE = 65536


def guardar_una(nombre: str) -> Eleccion:
    """Elige los pedidos que guardan un objeto llamado así: `original` o `copia`."""
    return lambda linea: linea.startswith("PUT ") and linea.split(" ")[1].endswith(f"/{nombre}")


class Intermediario:
    """Escucha en un puerto propio mientras dura el `with`."""

    def __init__(self, destino: str) -> None:
        partes = urlsplit(destino)
        self._destino = (partes.hostname or "", partes.port or 80)
        self._escucha = socket.create_server(("127.0.0.1", 0))
        self.url = f"http://127.0.0.1:{self._escucha.getsockname()[1]}"
        self.perder: Eleccion | None = None
        self.perdidas = 0
        self.retener: Eleccion | None = None
        # Avisa que el almacén ya contestó y la respuesta quedó retenida.
        self.retenida = Event()
        self.soltar = Event()

    def __enter__(self) -> Self:
        Thread(target=self._aceptar, daemon=True).start()
        return self

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        error: BaseException | None,
        rastro: TracebackType | None,
    ) -> None:
        self.soltar.set()
        self._escucha.close()

    def _aceptar(self) -> None:
        while True:
            try:
                cliente, _ = self._escucha.accept()
            except OSError:
                return  # Se cerró al salir del `with`.
            Thread(target=self._atender, args=(cliente,), daemon=True).start()

    def _atender(self, cliente: socket.socket) -> None:
        try:
            with cliente, socket.create_connection(self._destino, timeout=20) as almacen:
                self._pasar(cliente, almacen)
        except OSError:
            pass  # Uno de los dos cortó: el otro lo nota por su cuenta.

    def _pasar(self, cliente: socket.socket, almacen: socket.socket) -> None:
        linea, empieza = "", True
        while True:
            listos, _, _ = select.select([cliente, almacen], [], [])
            if almacen in listos:
                datos = almacen.recv(BLOQUE)
                if not datos:
                    return
                # Con `100 Continue` el almacén pide el contenido: todavía no es la respuesta.
                if not datos.startswith(b"HTTP/1.1 100"):
                    if not empieza and not self._entregar(linea):
                        return
                    empieza = True
                cliente.sendall(datos)
            if cliente in listos:
                datos = cliente.recv(BLOQUE)
                if not datos:
                    return
                if empieza:
                    linea = datos.split(b"\r\n", 1)[0].decode("latin-1")
                    empieza = False
                almacen.sendall(datos)

    def _entregar(self, linea: str) -> bool:
        """Con la respuesta del almacén en la mano, decide si le llega a quien la pidió."""
        if self.retener and self.retener(linea):
            self.retener = None
            self.retenida.set()
            self.soltar.wait()
        if self.perder and self.perder(linea):
            self.perdidas += 1
            return False
        return True
