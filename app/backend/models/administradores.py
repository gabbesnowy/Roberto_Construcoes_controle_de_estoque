from sqlalchemy import SmallInteger, String, DateTime, Identity, func
from sqlalchemy.orm import Mapped, mapped_column

from app.backend.database import Base


class Administradores(Base):
    __tablename__ = "administradores"

    administrador_id: Mapped[int] = mapped_column(
        SmallInteger, Identity(always=True), primary_key=True
    )
    administrador_nome: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    senha_hash: Mapped[str] = mapped_column(String(300), unique=False, nullable=False)
    criado_em: Mapped[DateTime | None] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


# Alias para importação no singular caso necessário
Administrador = Administradores
