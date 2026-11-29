import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Carrega as variaveis do arquivo .env
load_dotenv()

# Monta o endpoint do banco de dados
POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRES_DB = os.getenv("POSTGRES_DB")
POSTGRES_PORT = os.getenv("POSTGRES_PORT")
DATABASE_URL = os.getenv("DATABASE_URL")

# config de database, utilizar url do supabase
if not DATABASE_URL:
    DATABASE_URL = (
        f"postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@localhost:{POSTGRES_PORT}/{POSTGRES_DB}"
    )
elif DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgres://", "postgresql+psycopg://", 1
    )
elif DATABASE_URL.startswith("postgresql://"):
    DATABASE_URL = DATABASE_URL.replace(
        "postgresql://", "postgresql+psycopg://", 1
    )

# Cria o motor de conexão com o banco de dados
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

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