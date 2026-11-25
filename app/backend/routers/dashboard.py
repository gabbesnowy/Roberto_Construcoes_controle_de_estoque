from typing import Annotated

from fastapi import APIRouter, Depends, Query
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.backend import services
from app.backend.database import get_db
from app.backend.schemas.produto_schema import ProdutoResponse

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

DbSession = Annotated[Session, Depends(get_db)]


class DashboardAlertasResponse(BaseModel):
    regra: str
    total_alertas: int
    produtos: list[ProdutoResponse]


@router.get("/alertas", response_model=DashboardAlertasResponse)
def alertas(db: DbSession, max_itens: int = Query(50, ge=1, le=100)):
    # Reaproveita a regra do dashboard HTML
    return DashboardAlertasResponse(regra="quantidade <= quantidade_minima", total_alertas=services.contar_alertas(db), 
    produtos=services.obter_alertas(db, max_itens=max_itens))
