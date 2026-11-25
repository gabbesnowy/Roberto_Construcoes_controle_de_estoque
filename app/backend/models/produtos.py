from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    Integer,
    String,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.backend.database import Base

if TYPE_CHECKING:
    from app.backend.models.categorias import Categorias


class Produtos(Base):
    __tablename__ = "produtos"

    # Chave primaria modificada de SMALLINT para INTEGER
    produto_id: Mapped[int] = mapped_column(
        Integer, Identity(always=True), primary_key=True
    )

    # FK acompanha o tipo da pk de categorias
    categoria_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("categorias.categoria_id", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )

    produto_nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    produto_descricao: Mapped[str] = mapped_column(String(500), nullable=False)

    # Estoque atual, nunca negativo
    quantidade: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint("quantidade >= 0", name="chk_quantidade_nao_negativa"),
        nullable=False,
    )

    # Limite editavel pelo usuario, alerta quando quantidade <= quantidade_minima
    quantidade_minima: Mapped[int] = mapped_column(
        Integer,
        CheckConstraint(
            "quantidade_minima >= 0",
            name="chk_quantidade_minima_nao_negativa",
        ),
        default=5,
        server_default=text("5"),
        nullable=False,
    )

    criado_em: Mapped[DateTime | None] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    categoria: Mapped["Categorias"] = relationship(lazy="selectin")


# Alias para importacao no singular caso necessario
Produto = Produtos
