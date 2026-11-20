from pydantic import BaseModel, ConfigDict, Field


class CategoriaBase(BaseModel):
    categoria_nome: str = Field(
        ..., min_length=1, max_length=50, description="Nome da categoria"
    )


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaUpdate(BaseModel):
    categoria_nome: str | None = Field(
        None, min_length=1, max_length=50, description="Nome da categoria"
    )


class CategoriaResponse(CategoriaBase):
    categoria_id: int

    model_config = ConfigDict(from_attributes=True)
