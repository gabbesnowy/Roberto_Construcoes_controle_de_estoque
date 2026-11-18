from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

from app.backend.schemas.categorias_schema import CategoriaResponse

# Essas descrições são estranhas, mudar quando deploy
class ProdutoBase(BaseModel):
    categoria_id: int
    produto_nome: str = Field(..., max_length=50, description="Nome do produto")
    produto_descricao: str = Field(..., max_length=500,
                                    description="Descrição detalhada do produto")
    quantidade: int = Field(..., ge=0, description="Quantidade em estoque (não negativa)")

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoUpdate(BaseModel):
    categoria_id: Optional[int] = None
    produto_nome: Optional[str] = Field(None, max_length=50)
    produto_descricao: Optional[str] = Field(None, max_length=500)
    quantidade: Optional[int] = Field(None, ge=0)

class ProdutoResponse(ProdutoBase):
    produto_id: int
    criado_em: datetime
    categoria: Optional[CategoriaResponse] = None

    model_config = ConfigDict(from_attributes=True)