from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.backend.database import get_db
from app.backend.models import Categorias, Produtos
from app.backend.schemas.categorias_schema import (
    CategoriaCreate,
    CategoriaUpdate,
    CategoriaResponse,
)

router = APIRouter(prefix="/categorias", tags=["Categorias"])


@router.post("", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED)
def criar_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    existente = db.query(Categorias).filter(Categorias.categoria_nome == categoria.categoria_nome).first()
    if existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Categoria com este nome já existe.",
        )
    nova_cat = Categorias(categoria_nome=categoria.categoria_nome)
    db.add(nova_cat)
    db.commit()
    db.refresh(nova_cat)
    return nova_cat


@router.get("", response_model=List[CategoriaResponse])
def listar_categorias(db: Session = Depends(get_db)):
    return db.query(Categorias).all()


@router.get("/{categoria_id}", response_model=CategoriaResponse)
def obter_categoria(categoria_id: int, db: Session = Depends(get_db)):
    cat = db.query(Categorias).filter(Categorias.categoria_id == categoria_id).first()
    if not cat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada.",
        )
    return cat


@router.put("/{categoria_id}", response_model=CategoriaResponse)
def atualizar_categoria(categoria_id: int, dados: CategoriaUpdate, db: Session = Depends(get_db)):
    cat = db.query(Categorias).filter(Categorias.categoria_id == categoria_id).first()
    if not cat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada.",
        )
    if dados.categoria_nome is not None:
        existente = (
            db.query(Categorias)
            .filter(Categorias.categoria_nome == dados.categoria_nome, Categorias.categoria_id != categoria_id)
            .first()
        )
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Outra categoria já utiliza este nome.",
            )
        cat.categoria_nome = dados.categoria_nome

    db.commit()
    db.refresh(cat)
    return cat


@router.delete("/{categoria_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    cat = db.query(Categorias).filter(Categorias.categoria_id == categoria_id).first()
    if not cat:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada.",
        )
    # Impede exclusão se houver produtos vinculados
    produtos_vinculados = db.query(Produtos).filter(Produtos.categoria_id == categoria_id).count()
    if produtos_vinculados > 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível excluir a categoria: existem produtos vinculados.",
        )

    db.delete(cat)
    db.commit()
    return None
