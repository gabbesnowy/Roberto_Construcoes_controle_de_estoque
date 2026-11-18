from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.backend.database import get_db
from app.backend.models import Produto, Categoria, Administrador
from app.backend.schemas import (
    ProdutoCreate,
    ProdutoUpdate,
    ProdutoResponse,
    CategoriaCreate,
    CategoriaUpdate,
    CategoriaResponse,
)

app = FastAPI(
    title="Roberto Construções - Controle de Estoque",
    version="1.0.0",
    description="API para gerenciamento e controle de estoque de materiais de construção.",
)

# Configuração de CORS para permitir requisições do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# Healthcheck / Raiz
# ==========================================

@app.get("/", tags=["Healthcheck"])
def read_root():
    return {"message": "API de Controle de Estoque está ativa."}


@app.get("/health", tags=["Healthcheck"])
def healthcheck(db: Session = Depends(get_db)):
    try:
        db.execute(select(1))
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database unreachable: {str(e)}",
        )


# ==========================================
# Endpoints de Categorias
# ==========================================

@app.get(
    "/categorias",
    response_model=List[CategoriaResponse],
    tags=["Categorias"],
    summary="Listar categorias",
)
def listar_categorias(db: Session = Depends(get_db)):
    query = select(Categoria).order_by(Categoria.categoria_nome)
    return db.scalars(query).all()


@app.post(
    "/categorias",
    response_model=CategoriaResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Categorias"],
    summary="Criar nova categoria",
)
def criar_categoria(
    categoria_in: CategoriaCreate,
    db: Session = Depends(get_db),
):
    # Verifica se já existe categoria com o mesmo nome
    existente = db.scalar(
        select(Categoria).where(Categoria.categoria_nome == categoria_in.categoria_nome)
    )
    if existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Categoria com este nome já existe.",
        )

    nova_categoria = Categoria(categoria_nome=categoria_in.categoria_nome)
    db.add(nova_categoria)
    db.commit()
    db.refresh(nova_categoria)
    return nova_categoria


@app.get(
    "/categorias/{categoria_id}",
    response_model=CategoriaResponse,
    tags=["Categorias"],
    summary="Obter categoria por ID",
)
def obter_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = db.get(Categoria, categoria_id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada.",
        )
    return categoria


@app.put(
    "/categorias/{categoria_id}",
    response_model=CategoriaResponse,
    tags=["Categorias"],
    summary="Atualizar categoria",
)
def atualizar_categoria(
    categoria_id: int,
    categoria_in: CategoriaUpdate,
    db: Session = Depends(get_db),
):
    categoria = db.get(Categoria, categoria_id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada.",
        )

    if categoria_in.categoria_nome is not None:
        conflito = db.scalar(
            select(Categoria).where(
                Categoria.categoria_nome == categoria_in.categoria_nome,
                Categoria.categoria_id != categoria_id,
            )
        )
        if conflito:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Já existe outra categoria com este nome.",
            )
        categoria.categoria_nome = categoria_in.categoria_nome

    db.commit()
    db.refresh(categoria)
    return categoria


@app.delete(
    "/categorias/{categoria_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Categorias"],
    summary="Excluir categoria",
)
def excluir_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = db.get(Categoria, categoria_id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada.",
        )

    # Verifica se existem produtos vinculados (RESTRICT do banco)
    produtos_vinculados = db.scalar(
        select(Produto).where(Produto.categoria_id == categoria_id).limit(1)
    )
    if produtos_vinculados:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível excluir categoria que possui produtos vinculados.",
        )

    db.delete(categoria)
    db.commit()
    return None


# ==========================================
# Endpoints de Produtos
# ==========================================

@app.get(
    "/produtos",
    response_model=List[ProdutoResponse],
    tags=["Produtos"],
    summary="Listar produtos",
)
def listar_produtos(
    categoria_id: Optional[int] = Query(None, description="Filtrar por categoria"),
    estoque_baixo: Optional[int] = Query(
        None, description="Filtrar produtos com quantidade menor ou igual ao valor especificado"
    ),
    busca: Optional[str] = Query(None, description="Filtrar por nome do produto"),
    db: Session = Depends(get_db),
):
    query = select(Produto)

    if categoria_id is not None:
        query = query.where(Produto.categoria_id == categoria_id)

    if estoque_baixo is not None:
        query = query.where(Produto.quantidade <= estoque_baixo)

    if busca:
        query = query.where(Produto.produto_nome.ilike(f"%{busca}%"))

    query = query.order_by(Produto.produto_nome)
    return db.scalars(query).all()


@app.post(
    "/produtos",
    response_model=ProdutoResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Produtos"],
    summary="Cadastrar produto",
)
def criar_produto(
    produto_in: ProdutoCreate,
    db: Session = Depends(get_db),
):
    # Valida categoria existente
    categoria = db.get(Categoria, produto_in.categoria_id)
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Categoria com ID {produto_in.categoria_id} não encontrada.",
        )

    # Valida duplicidade de nome do produto
    existente = db.scalar(
        select(Produto).where(Produto.produto_nome == produto_in.produto_nome)
    )
    if existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Produto com este nome já existe.",
        )

    novo_produto = Produto(
        categoria_id=produto_in.categoria_id,
        produto_nome=produto_in.produto_nome,
        produto_descricao=produto_in.produto_descricao,
        quantidade=produto_in.quantidade,
    )
    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)
    return novo_produto


@app.get(
    "/produtos/{produto_id}",
    response_model=ProdutoResponse,
    tags=["Produtos"],
    summary="Obter produto por ID",
)
def obter_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.get(Produto, produto_id)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )
    return produto


@app.put(
    "/produtos/{produto_id}",
    response_model=ProdutoResponse,
    tags=["Produtos"],
    summary="Atualizar produto",
)
def atualizar_produto(
    produto_id: int,
    produto_in: ProdutoUpdate,
    db: Session = Depends(get_db),
):
    produto = db.get(Produto, produto_id)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    if produto_in.categoria_id is not None:
        categoria = db.get(Categoria, produto_in.categoria_id)
        if not categoria:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Categoria com ID {produto_in.categoria_id} não encontrada.",
            )
        produto.categoria_id = produto_in.categoria_id

    if produto_in.produto_nome is not None:
        conflito = db.scalar(
            select(Produto).where(
                Produto.produto_nome == produto_in.produto_nome,
                Produto.produto_id != produto_id,
            )
        )
        if conflito:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Já existe outro produto com este nome.",
            )
        produto.produto_nome = produto_in.produto_nome

    if produto_in.produto_descricao is not None:
        produto.produto_descricao = produto_in.produto_descricao

    if produto_in.quantidade is not None:
        produto.quantidade = produto_in.quantidade

    db.commit()
    db.refresh(produto)
    return produto


@app.patch(
    "/produtos/{produto_id}/quantidade",
    response_model=ProdutoResponse,
    tags=["Produtos"],
    summary="Ajustar quantidade em estoque do produto",
)
def ajustar_quantidade(
    produto_id: int,
    quantidade: int = Query(..., ge=0, description="Nova quantidade em estoque"),
    db: Session = Depends(get_db),
):
    produto = db.get(Produto, produto_id)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    produto.quantidade = quantidade
    db.commit()
    db.refresh(produto)
    return produto


@app.delete(
    "/produtos/{produto_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Produtos"],
    summary="Excluir produto",
)
def excluir_produto(produto_id: int, db: Session = Depends(get_db)):
    produto = db.get(Produto, produto_id)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado.",
        )

    db.delete(produto)
    db.commit()
    return None
