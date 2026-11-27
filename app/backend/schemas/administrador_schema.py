from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AdministradorBase(BaseModel):
    administrador_nome: str = Field(
        ..., min_length=1, max_length=30, description="Nome de usuário"
    )


class AdministradorCreate(AdministradorBase):
    senha: str = Field(
        ..., min_length=6, max_length=72, description="Senha em texto puro para hash"
    )

class AdministradorUpdate(BaseModel):
    administrador_nome: str | None = Field(default=None, min_length=1, max_length=30)
    senha: str | None = Field(default=None, min_length=6, max_length=72)


class AdministradorLogin(AdministradorBase):
    senha: str = Field(..., min_length=6, max_length=72)


class AdministradorResponse(AdministradorBase):
    administrador_id: int
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
