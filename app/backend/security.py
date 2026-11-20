from datetime import UTC, datetime, timedelta
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from app.backend.config import config
from app.backend.database import get_db
from app.backend.models import Administradores

password_hash = PasswordHash.recommended()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ---------- senha ----------


def hash_senha(senha: str) -> str:
    return password_hash.hash(senha)


def verificar_senha(senha_plaintext: str, senha_hash: str) -> bool:
    return password_hash.verify(senha_plaintext, senha_hash)


# ---------- JWT ----------


def criar_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    payload = data.copy()
    if expires_delta is not None:
        expirar = datetime.now(UTC) + expires_delta
    else:
        expirar = datetime.now(UTC) + timedelta(
            minutes=config.access_token_expire_minutes
        )
    payload["exp"] = expirar
    return jwt.encode(
        payload,
        config.secret_key.get_secret_value(),
        algorithm=config.algoritmo,
    )


def verificar_access_token(token: str) -> str | None:
    """Valida o JWT e devolve o 'sub' (id do administrador) ou None se inválido."""
    try:
        payload = jwt.decode(
            token,
            config.secret_key.get_secret_value(),
            algorithms=[config.algoritmo],
            options={"require": ["exp", "sub"]},
        )
    except jwt.InvalidTokenError:
        return None
    return payload.get("sub")


# ---------- dependência de autenticação ----------


def get_current_admin(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[Session, Depends(get_db)],
) -> Administradores:
    credenciais_invalidas = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais de autenticação inválidas.",
        headers={"WWW-Authenticate": "Bearer"},
    )

    administrador_id = verificar_access_token(token)
    if administrador_id is None or not str(administrador_id).isdigit():
        raise credenciais_invalidas

    administrador = db.get(Administradores, int(administrador_id))
    if administrador is None:
        raise credenciais_invalidas

    return administrador
