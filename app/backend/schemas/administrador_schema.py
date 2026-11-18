from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class AdministradorBase(BaseModel):
    administrador_nome: str = Field(..., max_length=30, description="Nome de usuário")


class AdministradorCreate(AdministradorBase): 
    senha: str = Field(..., min_length=6, description="Senha em texto puro para hash") #?


class AdministradorResponse(AdministradorBase):
    administrador_id: int
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)