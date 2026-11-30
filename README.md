# Controle_de_estoque

1. ***O que é esse software?***

    Este projeto é um Sistema de Controle de Estoque nomeado de **Roberto Construções Controle de Estoque** voltado para coméricio de materiais de construção. Ele foi desenvolvido com arquitetura cliente-servidor desacoplada (que significa que uma parte pode mudar de tecnologfia, ser atualizada ou crescer sem exigir que a outra seja reescrita).

2. ***Como o Sistema Funciona na Prática***

    1. **Autenticação:**
    -   O usuário faz login via POST /auth/token.
    -   Recebe um token JWT que é armazenado no cliente e enviado no header Authorization: Bearer <token> nas requisições subsequentes.
    2. **Gestão de Estoque e Categorias:**
    -   É possível cadastrar, listar, atualizar e remover categorias e produtos.
    -   Cada produto possui um estoque atual (quantidade) e um gatilho de reposição (quantidade_minima).
    3. **Mecanismo de Alertas (Dashboard):**
    -   O endpoint GET /dashboard/alertas verifica os produtos cuja quantidade <= quantidade_minima.
    -   Na interface do dashboard, esses produtos são destacados para alertar o gestor sobre itens com risco de desabastecimento.


***Passo 1 : Como Executar o Projeto Localmente***

1.  **Pré-requisitos:**

-   Ter o Python instalado.
-   Ter o Docker Desktop instalado e em execução (para rodar o banco de dados PostgreSQL).

2.   **Configurar o arquivo .env:** 

-   O projeto precisa de variáveis de ambiente. Verifique ou crie o arquivo **.env** na raiz do projeto com base no **.env.example**.

    ```
    # Configuração do banco de dados
    POSTGRES_DB=
    POSTGRES_USER=
    POSTGRES_PASSWORD= # mudar em env
    POSTGRES_PORT=
    POSTGRE_TEST_DB=
    DATABASE_URL= # Utilizar URL do BaaS

    SECRET_KEY= # mudar em env
    ```

3. **Subir o Banco de Dados com Docker:**
   
-   No terminal:
    ```
    docker compose up -d
    ```

4. **Instalar as dependências e aplicar migrações:**
   
-   No terminal:
    ```
    # Ativar seu ambiente virtual (se ainda não estiver ativo)
    .venv\Scripts\activate

    # Instalar dependências
    pip install -r requirements.txt

    # Aplicar a estrutura de tabelas no banco de dados
    alembic upgrade head
    ```

5. **Iniciar a API Backend (FastAPI):**
    
-   No terminal:
    ```
    uvicorn app.backend.main:app --reload
    ```

**OBS:**
-   A documentação interativa fica disponível em: http://localhost:8000/docs

***Passo 2 : Como Acessar e Usar o Sistema***

1. **Acessar a Tela de Login:**

-   Abra no navegador o arquivo da tela de login:

-   Caminho: app/frontend/pages/login.html (você pode dar dois cliques no arquivo ou usar a extensão Live Server do VS Code).

2. **Primeiro Acesso (Setup Inicial):**

-   Se o banco estiver vazio e ainda não houver nenhum administrador criado, a API possui a rota especial POST /auth/setup para cadastrar o primeiro administrador (sem necessidade de token prévio). Isso pode ser feito via página ou diretamente pela documentação Swagger em http://localhost:8000/docs#/Autenticação/criar_primeiro_administrador_auth_setup_post.
-   Informe o administrador_nome e a senha.

3. **Login:**

-   Na tela login.html, digite o nome de usuário e a senha cadastrados.
-   Ao clicar em entrar, a aplicação armazena o token de sessão (JWT) e redireciona você para o Dashboard.

***Passo 3 : Funcionalidades no Dia a Dia***

Uma vez logado no Dashboard (app/frontend/pages/dashboard.html):

1. **Gestão de Categorias:**
-   Crie categorias (ex.: Elétrica, Hidráulica, Alvenaria). Os produtos precisam estar associados a uma categoria.
2. **Cadastro e Edição de Produtos:**
-   Cadastre produtos informando: Nome, Descrição, Preço, Quantidade Atual e Quantidade Mínima.
3. **Painel de Alertas de Reposição (Estoque Baixo):**
-   O sistema compara automaticamente se quantidade <= quantidade_minima.
-   Quando o estoque atinge esse nível crítico, o produto entra na lista de alertas com destaque visual, avisando que é hora de reabastecer.
4. **Filtros e Busca:**
-   É possível filtrar a listagem por categoria ou buscar itens específicos pelo nome.
5. **Configurações e Novos Administradores (config.html):**
-   Administradores autenticados podem cadastrar outros usuários administradores ou alterar senhas.