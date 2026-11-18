from datetime import datetime
from sqlalchemy import SmallInteger, String, DateTime, Identity, func
from sqlalchemy.orm import Mapped, mapped_column

from app.backend.database import Base


class Administrador(Base):
    __tablename__ = "administradores"

    administrador_id: Mapped[int] = mapped_column(
        SmallInteger, Identity(always=True), primary_key=True
    )
    administrador_nome: Mapped[str] = mapped_column(
        String(30), unique=True, nullable=False
    )
    senha_hash: Mapped[str] = mapped_column(
        String(300), nullable=False
    )
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return f"<Administrador(id={self.administrador_id}, nome='{self.administrador_nome}')>"


# Alias para compatibilidade caso importem como Administradores
Administradores = Administrador
