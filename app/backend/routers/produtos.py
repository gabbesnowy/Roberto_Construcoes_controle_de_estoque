from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.backend.database import get_db
from app.backend.models import Categorias, Produtos
from app.backend.schemas.produto_schema import (
    ProdutoCreate,
    ProdutoResponse,
    ProdutoUpdate,
)

router = APIRouter(prefix="/produtos", tags=["Produtos"])

DbSession = Annotated[Session, Depends(get_db)]


@router.post("", response_model=ProdutoResponse, status_code=status.HTTP_201_CREATED)
def criar_produto(produto: ProdutoCreate, db: DbSession):
    categoria = (
        db.query(Categorias)
        .filter(Categorias.categoria_id == produto.categoria_id)
        .first()
    )
    if categoria is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria informada não existe.",
        )

    existente = (
        db.query(Produtos)
        .filter(Produtos.produto_nome == produto.produto_nome)
        .first()
    )
    if existente is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Produto com este nome já existe.",
        )

    novo_produto = Produtos(
        categoria_id=produto.categoria_id,
        produto_nome=produto.produto_nome,
        produto_descricao=produto.produto_descricao,
        quantidade=produto.quantidade,
    )
    db.add(novo_produto)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não foi possível criar o produto. Verifique os dados informados.",
        ) from None
    db.refresh(novo_produto)
    return novo_produto


@router.get("", response_model=list[ProdutoResponse])
def listar_produtos(
    db: DbSession,
    busca: str | None = Query(None, description="Busca por nome do produto"),
    estoque_baixo: int | None = Query(
        None, description="Filtra produtos com estoque menor ou igual ao valor"
    ),
    categoria_id: int | None = Query(None, description="Filtra por categoria"),
):
    query = db.query(Produtos)

    if busca:
        query = query.filter(Produtos.produto_nome.ilike(f"%{busca}%"))

    if estoque_baixo is not None:
        query = query.filter(Produtos.quantidade <= estoque_baixo)

    if categoria_id is not None:
        query = query.filter(Produtos.categoria_id == categoria_id)

    return query.all()


@router.get("/{produto_id}", response_model=ProdutoResponse)
def obter_produto(produto_id: int, db: DbSession):
    prod = db.query(Produtos).filter(Produtos.produto_id == produto_id).first()
    if prod is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )
    return prod


@router.put("/{produto_id}", response_model=ProdutoResponse)
def atualizar_produto(
    produto_id: int, dados: ProdutoUpdate, db: DbSession
):
    prod = db.query(Produtos).filter(Produtos.produto_id == produto_id).first()
    if prod is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    if dados.categoria_id is not None:
        cat = (
            db.query(Categorias)
            .filter(Categorias.categoria_id == dados.categoria_id)
            .first()
        )
        if cat is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Categoria informada não existe.",
            )
        prod.categoria_id = dados.categoria_id

    if dados.produto_nome is not None:
        existente = (
            db.query(Produtos)
            .filter(
                Produtos.produto_nome == dados.produto_nome,
                Produtos.produto_id != produto_id,
            )
            .first()
        )
        if existente is not None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Outro produto já utiliza este nome.",
            )
        prod.produto_nome = dados.produto_nome

    if dados.produto_descricao is not None:
        prod.produto_descricao = dados.produto_descricao

    if dados.quantidade is not None:
        prod.quantidade = dados.quantidade

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não foi possível atualizar o produto. Verifique os dados informados.",
        ) from None
    db.refresh(prod)
    return prod


@router.patch("/{produto_id}/quantidade", response_model=ProdutoResponse)
def atualizar_quantidade_produto(
    db: DbSession,
    produto_id: int,
    quantidade: int = Query(..., ge=0, description="Nova quantidade do produto"),
):
    prod = db.query(Produtos).filter(Produtos.produto_id == produto_id).first()
    if prod is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    prod.quantidade = quantidade
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Quantidade inválida.",
        ) from None
    db.refresh(prod)
    return prod


@router.delete("/{produto_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_produto(produto_id: int, db: DbSession):
    prod = db.query(Produtos).filter(Produtos.produto_id == produto_id).first()
    if prod is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    db.delete(prod)
    db.commit()
