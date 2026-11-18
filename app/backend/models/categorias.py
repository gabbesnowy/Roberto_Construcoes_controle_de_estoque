from typing import List, TYPE_CHECKING
from sqlalchemy import SmallInteger, String, Identity
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.backend.database import Base

if TYPE_CHECKING:
    from app.backend.models.produtos import Produto


class Categoria(Base):
    __tablename__ = "categorias"

    categoria_id: Mapped[int] = mapped_column(
        SmallInteger, Identity(always=True), primary_key=True
    )
    categoria_nome: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )

    # Relacionamento 1:N com Produtos
    produtos: Mapped[List["Produto"]] = relationship(
        "Produto", back_populates="categoria"
    )

    def __repr__(self) -> str:
        return f"<Categoria(id={self.categoria_id}, nome='{self.categoria_nome}')>"


# Alias para compatibilidade com plural
Categorias = Categoria
