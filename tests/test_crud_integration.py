import pytest
from app.backend.models import Categorias, Produtos


# ==========================================
# Testes CRUD de Categorias (PostgreSQL Test DB)
# ==========================================

def test_criar_e_obter_categoria(client):
    # Criar categoria
    res = client.post("/categorias", json={"categoria_nome": "Material Hidráulico"})
    assert res.status_code == 201
    dados = res.json()
    assert dados["categoria_nome"] == "Material Hidráulico"
    cat_id = dados["categoria_id"]

    # Obter categoria criada
    res_get = client.get(f"/categorias/{cat_id}")
    assert res_get.status_code == 200
    assert res_get.json()["categoria_id"] == cat_id


def test_impedir_categoria_duplicada(client):
    client.post("/categorias", json={"categoria_nome": "Iluminação"})
    res_dup = client.post("/categorias", json={"categoria_nome": "Iluminação"})
    assert res_dup.status_code == 400
    assert "já existe" in res_dup.json()["detail"].lower()


def test_atualizar_e_deletar_categoria(client):
    res = client.post("/categorias", json={"categoria_nome": "Pisos"})
    cat_id = res.json()["categoria_id"]

    # Atualizar
    res_update = client.put(f"/categorias/{cat_id}", json={"categoria_nome": "Pisos e Revestimentos"})
    assert res_update.status_code == 200
    assert res_update.json()["categoria_nome"] == "Pisos e Revestimentos"

    # Deletar
    res_del = client.delete(f"/categorias/{cat_id}")
    assert res_del.status_code == 204

    # Verificar que não existe mais
    assert client.get(f"/categorias/{cat_id}").status_code == 404


# ==========================================
# Testes CRUD de Produtos (PostgreSQL Test DB)
# ==========================================

def test_criar_e_obter_produto(client):
    # Cria categoria prévia
    cat = client.post("/categorias", json={"categoria_nome": "Elétrica"}).json()
    cat_id = cat["categoria_id"]

    # Cria produto
    payload = {
        "categoria_id": cat_id,
        "produto_nome": "Cabo Flexível 4mm",
        "produto_descricao": "Rolo 100m cabo flexível antichama",
        "quantidade": 25,
    }
    res = client.post("/produtos", json=payload)
    assert res.status_code == 201
    prod = res.json()
    assert prod["produto_nome"] == "Cabo Flexível 4mm"
    assert prod["quantidade"] == 25
    prod_id = prod["produto_id"]

    # Obter produto
    res_get = client.get(f"/produtos/{prod_id}")
    assert res_get.status_code == 200
    assert res_get.json()["produto_id"] == prod_id


def test_filtros_de_produtos(client):
    cat = client.post("/categorias", json={"categoria_nome": "Ferragens"}).json()
    cat_id = cat["categoria_id"]

    # Produto 1 (estoque baixo)
    client.post("/produtos", json={
        "categoria_id": cat_id,
        "produto_nome": "Dobradiça 3 polegadas",
        "produto_descricao": "Aço inox",
        "quantidade": 3,
    })

    # Produto 2 (estoque normal)
    client.post("/produtos", json={
        "categoria_id": cat_id,
        "produto_nome": "Fechadura Tubular",
        "produto_descricao": "Para porta de entrada",
        "quantidade": 30,
    })

    # Filtro busca textual
    res_busca = client.get("/produtos?busca=dobradica")
    # Caso busca seja sem acento ou exata:
    res_busca2 = client.get("/produtos?busca=Dobradiça")
    assert res_busca2.status_code == 200
    assert len(res_busca2.json()) == 1

    # Filtro estoque_baixo <= 5
    res_estoque = client.get("/produtos?estoque_baixo=5")
    assert res_estoque.status_code == 200
    produtos_baixos = res_estoque.json()
    assert any(p["produto_nome"] == "Dobradiça 3 polegadas" for p in produtos_baixos)


def test_atualizar_quantidade_produto(client):
    cat = client.post("/categorias", json={"categoria_nome": "Tubulações"}).json()
    prod = client.post("/produtos", json={
        "categoria_id": cat["categoria_id"],
        "produto_nome": "Tubo PVC 100mm 3m",
        "produto_descricao": "Tubo esgoto",
        "quantidade": 10,
    }).json()

    prod_id = prod["produto_id"]

    # PATCH quantidade
    res_patch = client.patch(f"/produtos/{prod_id}/quantidade?quantidade=45")
    assert res_patch.status_code == 200
    assert res_patch.json()["quantidade"] == 45


def test_impedir_deletar_categoria_com_produtos_vinculados(client):
    cat = client.post("/categorias", json={"categoria_nome": "Construção Básica"}).json()
    cat_id = cat["categoria_id"]

    client.post("/produtos", json={
        "categoria_id": cat_id,
        "produto_nome": "Cimento CP II 50kg",
        "produto_descricao": "Saco de cimento todas as obras",
        "quantidade": 100,
    })

    # Tenta excluir categoria vinculada a produto
    res_del = client.delete(f"/categorias/{cat_id}")
    assert res_del.status_code == 400
    assert "produtos vinculados" in res_del.json()["detail"].lower()
