"""Un intermediario que pierde una de las dos mitades de un pedido a la API.

En el puerto 9000 reenvía el pedido, espera la respuesta y la descarta. En el 9001 corta antes de
reenviar. Solo anota el código que respondió la API: ni rutas ni cabeceras.
"""

import asyncio

API = ("api", 8000)


async def leer_pedido(lector: asyncio.StreamReader) -> bytes:
    cabeceras = await lector.readuntil(b"\r\n\r\n")
    largo = 0
    for linea in cabeceras.lower().split(b"\r\n"):
        if linea.startswith(b"content-length:"):
            largo = int(linea.split(b":", 1)[1])
    return cabeceras + await lector.readexactly(largo)


async def perder_respuesta(lector: asyncio.StreamReader, escritor: asyncio.StreamWriter) -> None:
    pedido = await leer_pedido(lector)
    de_api, a_api = await asyncio.open_connection(*API)
    a_api.write(pedido.replace(b"\r\n\r\n", b"\r\nConnection: close\r\n\r\n", 1))
    respuesta = await de_api.read()
    print(f"descartada {respuesta.split(b' ', 2)[1].decode()}", flush=True)
    a_api.close()
    escritor.close()


async def perder_pedido(lector: asyncio.StreamReader, escritor: asyncio.StreamWriter) -> None:
    await leer_pedido(lector)
    print("cortado", flush=True)
    escritor.close()


async def main() -> None:
    await asyncio.start_server(perder_respuesta, "0.0.0.0", 9000)  # noqa: S104
    await asyncio.start_server(perder_pedido, "0.0.0.0", 9001)  # noqa: S104
    print("listo", flush=True)
    await asyncio.Event().wait()


asyncio.run(main())
