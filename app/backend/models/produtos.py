from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import (
    SmallInteger,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
    Identity,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.backend.database import Base

if TYPE_CHECKING:
    from app.backend.models.categorias import Categoria


class Produto(Base):
    __tablename__ = "produtos"

    produto_id: Mapped[int] = mapped_column(
        SmallInteger, Identity(always=True), primary_key=True
    )
    categoria_id: Mapped[int] = mapped_column(
        SmallInteger,
        ForeignKey("categorias.categoria_id", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    produto_nome: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )
    produto_descricao: Mapped[str] = mapped_column(
        String(500), nullable=False
    )
    quantidade: Mapped[int] = mapped_column(
        SmallInteger,
        CheckConstraint("quantidade >= 0", name="chk_quantidade_nao_negativa"),
        nullable=False,
        default=0,
    )
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Relacionamento N:1 com Categoria
    categoria: Mapped["Categoria"] = relationship(
        "Categoria", back_populates="produtos"
    )

    def __repr__(self) -> str:
        return (
            f"<Produto(id={self.produto_id}, nome='{self.produto_nome}', "
            f"categoria_id={self.categoria_id}, quantidade={self.quantidade})>"
        )


# Alias para compatibilidade com plural
Produtos = Produto
