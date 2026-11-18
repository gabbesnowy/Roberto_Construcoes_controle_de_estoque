from sqlalchemy import SmallInteger, String, Identity
from sqlalchemy.orm import Mapped, mapped_column

from app.backend.database import Base


class Categorias(Base):
    __tablename__ = "categorias"

    categoria_id: Mapped[int] = mapped_column(
        SmallInteger, Identity(always=True), primary_key=True
    )
    categoria_nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)


# Alias para importação no singular caso necessário
Categoria = Categorias
