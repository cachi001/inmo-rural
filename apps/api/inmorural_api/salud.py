"""Sondas operativas. Quedan fuera de `/api/v1` porque no son parte del contrato."""

from typing import Literal

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel

from inmorural_api.db.grupos import Sonda
from inmorural_comun.base import base_responde

router = APIRouter(prefix="/salud", tags=["salud"])


class Vivo(BaseModel):
    estado: Literal["vivo"] = "vivo"


class Listo(BaseModel):
    estado: Literal["listo"] = "listo"


@router.get("/vivo")
async def vivo(response: Response) -> Vivo:
    response.headers["Cache-Control"] = "no-store"
    return Vivo()


@router.get("/listo")
def listo(response: Response, motor: Sonda) -> Listo:
    if not base_responde(motor):
        raise HTTPException(503, headers={"Cache-Control": "no-store"})
    response.headers["Cache-Control"] = "no-store"
    return Listo()
