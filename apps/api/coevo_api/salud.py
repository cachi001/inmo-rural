"""Sondas operativas. Quedan fuera de `/api/v1` porque no son parte del contrato."""

from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Request, Response
from pydantic import BaseModel
from sqlalchemy import Engine

from coevo_comun.base import base_responde

router = APIRouter(prefix="/salud", tags=["salud"])


class Vivo(BaseModel):
    estado: Literal["vivo"] = "vivo"


class Listo(BaseModel):
    estado: Literal["listo"] = "listo"


def obtener_motor(request: Request) -> Engine:
    motor: Engine = request.app.state.motor
    return motor


@router.get("/vivo")
async def vivo(response: Response) -> Vivo:
    response.headers["Cache-Control"] = "no-store"
    return Vivo()


@router.get("/listo")
def listo(response: Response, motor: Annotated[Engine, Depends(obtener_motor)]) -> Listo:
    if not base_responde(motor):
        raise HTTPException(503, headers={"Cache-Control": "no-store"})
    response.headers["Cache-Control"] = "no-store"
    return Listo()
