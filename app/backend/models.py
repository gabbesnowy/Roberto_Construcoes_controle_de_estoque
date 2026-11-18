from datetime import datetime
from typing import List, Optional
from sqlalchemy import (
    SmallInteger,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.backend.database import Base


class Administrador(Base):
    __tablename__ = "administradores"

    administrador_id: Mapped[int] = mapped_column(
        SmallInteger, primary_key=True, autoincrement=True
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


class Categoria(Base):
    __tablename__ = "categorias"

    categoria_id: Mapped[int] = mapped_column(
        SmallInteger, primary_key=True, autoincrement=True
    )
    categoria_nome: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )

    # Relacionamento 1:N com Produtos
    produtos: Mapped[List["Produto"]] = relationship(
        "Produto", back_populates="categoria", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Categoria(id={self.categoria_id}, nome='{self.categoria_nome}')>"


class Produto(Base):
    __tablename__ = "produtos"

    produto_id: Mapped[int] = mapped_column(
        SmallInteger, primary_key=True, autoincrement=True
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
