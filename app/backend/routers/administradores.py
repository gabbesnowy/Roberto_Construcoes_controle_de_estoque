from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.backend.database import get_db
from app.backend.models import Administradores
from app.backend.schemas.administrador_schema import (
    AdministradorCreate,
    AdministradorLogin,
    AdministradorResponse,
    AdministradorUpdate,
    Token,
)
from app.backend.security import (
    criar_access_token,
    get_current_admin,
    hash_senha,
    verificar_senha,
)

router = APIRouter(prefix="/administradores", tags=["Administradores"])
auth_router = APIRouter(prefix="/auth", tags=["Autenticação"])

DbSession = Annotated[Session, Depends(get_db)]
AdminAutenticado = Annotated[Administradores, Depends(get_current_admin)]


def _valida_nome_unico(db: Session, nome: str, ignorar_id: int | None = None) -> None:
    query = db.query(Administradores).filter(
        Administradores.administrador_nome == nome
    )
    if ignorar_id is not None:
        query = query.filter(Administradores.administrador_id != ignorar_id)
    if query.first() is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Administrador com este nome já existe.",
        )


def _criar(db: Session, dados: AdministradorCreate) -> Administradores:
    _valida_nome_unico(db, dados.administrador_nome)
    admin = Administradores(
        administrador_nome=dados.administrador_nome,
        senha_hash=hash_senha(dados.senha),
    )
    db.add(admin)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Administrador com este nome já existe.",
        ) from None
    db.refresh(admin)
    return admin


# ---------- bootstrap / autenticação ----------

# Reescrever pós mvp
@auth_router.post(
    "/setup",
    response_model=AdministradorResponse,
    status_code=status.HTTP_201_CREATED,
)
def criar_primeiro_administrador(dados: AdministradorCreate, db: DbSession):
    """Sem token: só funciona enquanto não existir nenhum administrador."""
    if db.query(Administradores).count() > 0:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Já existe administrador cadastrado. Use /auth/login.",
        )
    return _criar(db, dados)


@auth_router.post("/login", response_model=Token)
def login(dados: AdministradorLogin, db: DbSession):
    admin = (
        db.query(Administradores)
        .filter(Administradores.administrador_nome == dados.administrador_nome)
        .first()
    )
    if admin is None or not verificar_senha(dados.senha, admin.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nome de usuário ou senha inválidos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = criar_access_token({"sub": str(admin.administrador_id)})
    return Token(access_token=token)


@auth_router.get("/me", response_model=AdministradorResponse)
def administrador_atual(admin: AdminAutenticado):
    return admin


# ---------- CRUD administrativo ----------


@router.post(
    "",
    response_model=AdministradorResponse,
    status_code=status.HTTP_201_CREATED,
)
def criar_administrador(
    dados: AdministradorCreate, db: DbSession, _admin: AdminAutenticado
):
    return _criar(db, dados)


@router.get("", response_model=list[AdministradorResponse])
def listar_administradores(db: DbSession, _admin: AdminAutenticado):
    return db.query(Administradores).order_by(Administradores.administrador_id).all()


@router.get("/{administrador_id}", response_model=AdministradorResponse)
def obter_administrador(
    administrador_id: int,
    db: DbSession,
    _admin: AdminAutenticado,
):
    admin = db.get(Administradores, administrador_id)
    if admin is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Administrador não encontrado.",
        )
    return admin


@router.put("/{administrador_id}", response_model=AdministradorResponse)
def atualizar_administrador(
    administrador_id: int,
    dados: AdministradorUpdate,
    db: DbSession,
    _admin: AdminAutenticado,
):
    admin = db.get(Administradores, administrador_id)
    if admin is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Administrador não encontrado.",
        )

    if dados.administrador_nome is not None:
        _valida_nome_unico(db, dados.administrador_nome, administrador_id)
        admin.administrador_nome = dados.administrador_nome

    if dados.senha is not None:
        admin.senha_hash = hash_senha(dados.senha)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Administrador com este nome já existe.",
        ) from None
    db.refresh(admin)
    return admin


@router.delete("/{administrador_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_administrador(
    administrador_id: int,
    db: DbSession,
    admin_atual: AdminAutenticado,
):
    admin = db.get(Administradores, administrador_id)
    if admin is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Administrador não encontrado.",
        )
    if admin.administrador_id == admin_atual.administrador_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível excluir o administrador autenticado.",
        )
    if db.query(Administradores).count() <= 1:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é possível excluir o único administrador.",
        )

    db.delete(admin)
    db.commit()
