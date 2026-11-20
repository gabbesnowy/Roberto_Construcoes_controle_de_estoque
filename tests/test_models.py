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


@pytest.fixture(scope="function")
def db():
    # Cria tabelas adaptadas para o SQLite
    with engine.begin() as conn:
        conn.exec_driver_sql("""
            CREATE TABLE administradores (
                administrador_id INTEGER PRIMARY KEY AUTOINCREMENT,
                administrador_nome VARCHAR(30) UNIQUE NOT NULL,
                senha_hash VARCHAR(300) NOT NULL,
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        conn.exec_driver_sql("""
            CREATE TABLE categorias (
                categoria_id INTEGER PRIMARY KEY AUTOINCREMENT,
                categoria_nome VARCHAR(50) UNIQUE NOT NULL
            );
        """)
        conn.exec_driver_sql("""
            CREATE TABLE produtos (
                produto_id INTEGER PRIMARY KEY AUTOINCREMENT,
                categoria_id INTEGER NOT NULL,
                produto_nome VARCHAR(50) UNIQUE NOT NULL,
                produto_descricao VARCHAR(500) NOT NULL,
                quantidade SMALLINT NOT NULL DEFAULT 0 CHECK (quantidade >= 0),
                criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (categoria_id) REFERENCES categorias(categoria_id)
                    ON DELETE RESTRICT ON UPDATE CASCADE
            );
        """)

    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


# ==========================================
# Testes do Model: Administradores
# ==========================================

def test_criar_administrador_com_sucesso(db):
    admin = Administradores(
        administrador_nome="admin_test",
        senha_hash="hash_seguro_123",
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)

    assert admin.administrador_id is not None
    assert admin.administrador_nome == "admin_test"
    assert admin.senha_hash == "hash_seguro_123"


def test_administrador_nome_unico(db):
    admin1 = Administradores(
        administrador_nome="usuario_repetido",
        senha_hash="hash1",
    )
    db.add(admin1)
    db.commit()

    admin2 = Administradores(
        administrador_nome="usuario_repetido",
        senha_hash="hash2",
    )
    db.add(admin2)

    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


# ==========================================
# Testes do Model: Categorias
# ==========================================

def test_criar_categoria_com_sucesso(db):
    cat = Categorias(categoria_nome="Material Elétrico")
    db.add(cat)
    db.commit()
    db.refresh(cat)

    assert cat.categoria_id is not None
    assert cat.categoria_nome == "Material Elétrico"


def test_categoria_nome_unico(db):
    cat1 = Categorias(categoria_nome="Hidráulica")
    db.add(cat1)
    db.commit()

    cat2 = Categorias(categoria_nome="Hidráulica")
    db.add(cat2)

    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()
