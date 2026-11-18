from sqlalchemy import (
    SmallInteger,
    String,
    DateTime,
    Identity,
    ForeignKey,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.backend.database import Base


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


# Alias para importação no singular caso necessário
Produto = Produtos
