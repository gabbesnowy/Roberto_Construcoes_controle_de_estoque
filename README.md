# Controle_de_estoque
Todo melhorar readme
Nome placeholer, projeto para controle de estoque

# Requisições

- Python3
- docker
- dbeaver

# Configurar ambiente

Documentação atual ainda não suporta venv's

1. Criar arquivo .env e popular com os conteúdos de .env.example
2. Subir container docker:
    ```text
    docker compose up -d
    ```
    Validar se o container está em pé:
    ```text
    docker ps
    ```
3. Criar conexões com o banco de dados através do dbeaver
4. configurar ambiente virtual python:
    ```text
    python3 -m venv .venv
    ```
    Entrar no ambiente virtual
    bash
    ```text
    source .venv/bin/activate
    ```
    Instalar dependencias (dentro do ambiente virtual)
    ```text
    pip install -r requirements.txt
    ```

## Adicionar todas as seeds e shema manualmente
Sei que o projeto usa alembic mas configurar seu startup automatico foge do escopo atual (MVP)

- Rodar schema.sql através do SGDB.
- rodar as seeds em ordem através do SGBD

# Testar aplicação

- rodar uvicorn app.backend.main:app --reload
- Profit
# Software propietário, todos direitos reservados.