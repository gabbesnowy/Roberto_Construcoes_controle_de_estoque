from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


# ==========================================
# Categoria Schemas
# ==========================================

class CategoriaBase(BaseModel):
    categoria_nome: str = Field(..., max_length=50, description="Nome da categoria")


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(BaseModel):
    categoria_nome: Optional[str] = Field(None, max_length=50, description="Nome da categoria")


class CategoriaResponse(CategoriaBase):
    categoria_id: int

    model_config = ConfigDict(from_attributes=True)


# ==========================================
# Produto Schemas
# ==========================================

class ProdutoBase(BaseModel):
    categoria_id: int
    produto_nome: str = Field(..., max_length=50, description="Nome do produto")
    produto_descricao: str = Field(..., max_length=500, description="Descrição detalhada do produto")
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


# ==========================================
# Administrador Schemas
# ==========================================

class AdministradorBase(BaseModel):
    administrador_nome: str = Field(..., max_length=30, description="Nome de usuário")


class AdministradorCreate(AdministradorBase):
    senha: str = Field(..., min_length=6, description="Senha em texto puro para hash")


class AdministradorResponse(AdministradorBase):
    administrador_id: int
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)
