from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    SmallInteger,
    BigInteger,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.backend.database import Base

if TYPE_CHECKING:
    from app.backend.models.categorias import Categorias


class Produtos(Base):
    __tablename__ = "produtos"

    produto_id: Mapped[int] = mapped_column(
        SmallInteger, Identity(always=True), primary_key=True
    )
    categoria_id: Mapped[int] = mapped_column(
        SmallInteger,
        ForeignKey("categorias.categoria_id", ondelete="RESTRICT", onupdate="CASCADE"),
        nullable=False,
    )
    produto_nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    produto_descricao: Mapped[str] = mapped_column(String(500), nullable=False)
    quantidade: Mapped[int] = mapped_column(
        SmallInteger,
        CheckConstraint("quantidade >= 0", name="chk_quantidade_nao_negativa"),
        nullable=False,
        default=0,
    )
    criado_em: Mapped[DateTime | None] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    categoria: Mapped["Categorias"] = relationship(lazy="selectin")


# Alias para importação no singular caso necessário
Produto = Produtos
