from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.backend.schemas.categorias_schema import CategoriaResponse


class ProdutoBase(BaseModel):
    categoria_id: int
    produto_nome: str = Field(
        ..., min_length=1, max_length=50, description="Nome do produto"
    )
    produto_descricao: str = Field(
        ..., min_length=1, max_length=500, description="Descrição detalhada do produto"
    )
    quantidade: int = Field(
        ...,
        ge=0,
        le=2147483647,
        description="Quantidade em estoque (não negativa)",
    )
    quantidade_minima: int = Field(
        5,
        ge=0,
        le=2147483647,
        description="Alerta quando quantidade <= quantidade_minima",
    )


class ProdutoCreate(ProdutoBase):
    pass


class ProdutoUpdate(BaseModel):
    categoria_id: int | None = None
    produto_nome: str | None = Field(None, min_length=1, max_length=50)
    produto_descricao: str | None = Field(None, min_length=1, max_length=500)
    quantidade: int | None = Field(None, ge=0, le=2147483647)
    quantidade_minima: int | None = Field(None, ge=0, le=2147483647)


class ProdutoResponse(ProdutoBase):
    produto_id: int
    criado_em: datetime
    categoria: CategoriaResponse | None = None

    model_config = ConfigDict(from_attributes=True)


class ProdutoLimiteUpdate(BaseModel):
    # Schema exclusivo do PATCH que altera apenas o minimo do produto
    quantidade_minima: int = Field(..., ge=0, le=2147483647)
