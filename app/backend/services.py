from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.backend.models import Produtos

MAX_ALERTAS_PADRAO = 50


def obter_alertas(db: Session, max_itens: int = MAX_ALERTAS_PADRAO) -> list[Produtos]:
# Produtos cujo estoque está no limite ou abaixo do mínimo.
    return list(
        db.scalars(
            select(Produtos)
            .where(Produtos.quantidade <= Produtos.quantidade_minima)
            .order_by(Produtos.quantidade.asc(), Produtos.produto_nome.asc())
            .limit(max_itens)
        )
    )


def contar_alertas(db: Session) -> int:
    return (
        db.scalar(
            select(func.count())
            .select_from(Produtos)
            .where(Produtos.quantidade <= Produtos.quantidade_minima)
        )
        or 0
    )


def atualizar_quantidade_minima(db: Session, produto_id: int, valor: int) -> Produtos | None:
    # Retorna None quando o produto não existe
    if valor < 0:
        raise ValueError("Quantidade mínima não pode ser negativa.")

    produto = db.get(Produtos, produto_id)
    if produto is None:
        return None

    produto.quantidade_minima = valor
    db.commit()
    db.refresh(produto)
    return produto

def obter_produtos(db: Session) -> list[Produtos]:
    return list(
        db.scalars(
            select(Produtos).order_by(
                Produtos.quantidade.asc(),
                Produtos.produto_nome.asc(),
            )
        )
    )