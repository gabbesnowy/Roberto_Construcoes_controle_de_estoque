import pytest
from fastapi.testclient import TestClient
from sqlalchemy import SmallInteger, create_engine
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.backend.database import Base, get_db
from app.backend.main import app


# O Postgres usa SMALLINT + IDENTITY (ver migrations). O SQLite não gera valor
# automatico para SMALLINT PK, entao compilamos como INTEGER apenas nos testes.
@compiles(SmallInteger, "sqlite")
def _smallint_como_integer_no_sqlite(type_, compiler, **kw):
    return "INTEGER"

# Banco de dados em memória para testes (SQLite in-memory)
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    # Cria as tabelas no SQLite em memória
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_read_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API de Controle de Estoque está ativa."}


def test_crud_categorias(client):
    # 1. Criar categoria
    res_create = client.post("/categorias", json={"categoria_nome": "Hidráulica"})
    assert res_create.status_code == 201
    data = res_create.json()
    assert data["categoria_nome"] == "Hidráulica"
    cat_id = data["categoria_id"]

    # 2. Impedir categoria duplicada
    res_dup = client.post("/categorias", json={"categoria_nome": "Hidráulica"})
    assert res_dup.status_code == 400

    # 3. Listar categorias
    res_list = client.get("/categorias")
    assert res_list.status_code == 200
    assert len(res_list.json()) == 1

    # 4. Obter categoria por ID
    res_get = client.get(f"/categorias/{cat_id}")
    assert res_get.status_code == 200
    assert res_get.json()["categoria_nome"] == "Hidráulica"

    # 5. Atualizar categoria
    res_update = client.put(f"/categorias/{cat_id}", json={"categoria_nome": "Hidráulica e Tubos"})
    assert res_update.status_code == 200
    assert res_update.json()["categoria_nome"] == "Hidráulica e Tubos"

    # 6. Excluir categoria
    res_del = client.delete(f"/categorias/{cat_id}")
    assert res_del.status_code == 204

    # 7. Confirmar 404
    res_not_found = client.get(f"/categorias/{cat_id}")
    assert res_not_found.status_code == 404


def test_crud_produtos_e_filtros(client):
    # Criar categoria prévia
    res_cat = client.post("/categorias", json={"categoria_nome": "Elétrica"})
    cat_id = res_cat.json()["categoria_id"]

    # 1. Criar produto
    prod_data = {
        "categoria_id": cat_id,
        "produto_nome": "Fio de Cobre 2.5mm",
        "produto_descricao": "Rolo com 100 metros para instalações elétricas",
        "quantidade": 15,
    }
    res_create = client.post("/produtos", json=prod_data)
    assert res_create.status_code == 201
    prod = res_create.json()
    prod_id = prod["produto_id"]
    assert prod["produto_nome"] == "Fio de Cobre 2.5mm"
    assert prod["quantidade"] == 15

    # 2. Criar outro produto com estoque baixo para testar filtro
    res_create_baixo = client.post("/produtos", json={
        "categoria_id": cat_id,
        "produto_nome": "Disjuntor 20A",
        "produto_descricao": "Disjuntor unipolar DIN",
        "quantidade": 2,
    })
    assert res_create_baixo.status_code == 201

    # 3. Listar produtos sem filtro
    res_all = client.get("/produtos")
    assert res_all.status_code == 200
    assert len(res_all.json()) == 2

    # 4. Testar filtro de estoque_baixo (<= 5)
    res_baixo = client.get("/produtos?estoque_baixo=5")
    assert res_baixo.status_code == 200
    produtos_baixos = res_baixo.json()
    assert len(produtos_baixos) == 1
    assert produtos_baixos[0]["produto_nome"] == "Disjuntor 20A"

    # 5. Testar busca por nome
    res_busca = client.get("/produtos?busca=cobre")
    assert res_busca.status_code == 200
    assert len(res_busca.json()) == 1
    assert res_busca.json()[0]["produto_nome"] == "Fio de Cobre 2.5mm"

    # 6. Atualizar quantidade via PATCH
    res_patch = client.patch(f"/produtos/{prod_id}/quantidade?quantidade=8")
    assert res_patch.status_code == 200
    assert res_patch.json()["quantidade"] == 8

    # 7. Impedir exclusão de categoria com produtos vinculados
    res_del_cat_error = client.delete(f"/categorias/{cat_id}")
    assert res_del_cat_error.status_code == 400
    assert "produtos vinculados" in res_del_cat_error.json()["detail"]

    # 8. Excluir produto
    res_del_prod = client.delete(f"/produtos/{prod_id}")
    assert res_del_prod.status_code == 204

    # 9. Confirmar 404 ao buscar produto excluído
    assert client.get(f"/produtos/{prod_id}").status_code == 404
