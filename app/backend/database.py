import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.pool import NullPool

# Carrega as variaveis do arquivo .env
load_dotenv()

# Monta a URL do banco de dados
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    POSTGRES_USER = os.getenv("POSTGRES_USER")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_DB = os.getenv("POSTGRES_DB")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")

    if not all([
        POSTGRES_USER,
        POSTGRES_PASSWORD,
        POSTGRES_DB,
        POSTGRES_PORT,
    ]):
        raise RuntimeError(
            "DATABASE_URL não configurada. "
            "Defina DATABASE_URL ou todas as variáveis POSTGRES_*."
        )

    DATABASE_URL = (
        f"postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )

# Normaliza o esquema para o driver psycopg usado pelo projeto
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://", "postgresql+psycopg://", 1
    )
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://", "postgresql+psycopg://", 1
    )

# Cria o motor de conexão com o banco de dados
# NullPool evita reaproveitar conexões em ambiente serverless
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    poolclass=NullPool,
)

# Cria a sessão de conexão com o banco de dados
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


# Base que todos os modelos vão herdar
class Base(DeclarativeBase):
    pass


# Função que abre e fecha a sessão automaticamente (usada nas rotas)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
