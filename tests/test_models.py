import pytest
from sqlalchemy import create_engine, event, Integer
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from sqlalchemy.exc import IntegrityError
from sqlalchemy.schema import CreateTable
from sqlalchemy.ext.compiler import compiles

from app.backend.database import Base
from app.backend.models import Administradores, Categorias, Produtos

# No SQLite, para que colunas com SmallInteger e Identity(always=True)
# se comportem como auto-incremento (INTEGER PRIMARY KEY),
# instruímos o compilador DDL do SQLite:
@compiles(CreateTable, "sqlite")
def compile_create_table_sqlite(element, compiler, **kw):
    table = element.element
    # Cria uma cópia das colunas adaptando a PK para Integer nativo do SQLite
    text_sql = compiler.visit_create_table(element, **kw)
    # Substitui "SMALLINT NOT NULL,\n\tPRIMARY KEY (col)" ou similar
    return text_sql

# Banco em memória isolado para os testes dos modelos (SQLite)
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

# Ativa verificação de Foreign Keys no SQLite
@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
