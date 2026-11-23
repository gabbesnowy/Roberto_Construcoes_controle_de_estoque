import os
import pytest
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import OperationalError

from app.backend.database import Base, get_db
import app.backend.models  # Garante registro de todos os modelos no Base.metadata
from app.backend.routers import categorias, produtos

load_dotenv()

POSTGRES_USER = os.getenv("POSTGRES_USER")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
POSTGRE_TEST_DB = os.getenv("POSTGRE_TEST_DB")
POSTGRES_PORT = os.getenv("POSTGRES_PORT")

TEST_DATABASE_URL = (
    f"postgresql+psycopg://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@localhost:{POSTGRES_PORT}/{POSTGRE_TEST_DB}"
)


@pytest.fixture(scope="session")
def test_engine():
    """
    Engine conectado ao banco de teste do PostgreSQL (POSTGRE_TEST_DB).
    Pula os testes que necessitam do banco caso o PostgreSQL não esteja rodando.
    """
    if not POSTGRE_TEST_DB:
        pytest.skip("Variável POSTGRE_TEST_DB não definida no .env")

    engine = create_engine(TEST_DATABASE_URL, pool_pre_ping=True)
    try:
        with engine.connect() as conn:
            pass
    except OperationalError as exc:
        pytest.skip(f"PostgreSQL de teste indisponível ({TEST_DATABASE_URL}): {exc}")

    # Cria as tabelas no banco de teste para a sessão de testes
    Base.metadata.create_all(bind=engine)
    yield engine
    # Limpa as tabelas ao final da execução de testes
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture(scope="function")
def db_session(test_engine):
    """
    Sessão de banco de dados transacional para cada teste.
    Executa rollback ao final garantindo isolamento total entre os testes.
    """
    connection = test_engine.connect()
    transaction = connection.begin()
    TestingSession = sessionmaker(bind=connection, autocommit=False, autoflush=False)
    session = TestingSession()

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture(scope="function")
def client(db_session):
    """
    Cliente de teste do FastAPI configurado com os routers e banco de teste.
    """
    app = FastAPI(title="Roberto Construções - Testes")
    app.include_router(categorias.router)
    app.include_router(produtos.router)

    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
