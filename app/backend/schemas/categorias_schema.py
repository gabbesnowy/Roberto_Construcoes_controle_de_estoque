from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class CategoriaBase(BaseModel):
    categoria_nome: str = Field(..., max_length=50, description="Nome da categoria")


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(BaseModel):
    categoria_nome: Optional[str] = Field(None, max_length=50, description="Nome da categoria")


class CategoriaResponse(CategoriaBase):
    categoria_id: int

    model_config = ConfigDict(from_attributes=True)