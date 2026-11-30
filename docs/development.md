# Guia de desenvolvimento

## Branches
Como criar e utilizar cada branch:
- `main` codigo estável, merger somente atraves de PR's
- `dev` codigo em desenvolvimento, branch para testes gerais
- `feat-front-*` branch nova para features de frontend
- `feat-back-*` branch nova para features de backend
- `fix-*` para fixes especificos que podem comprometer a code base
- `docs` para modificar documentação presente na main

## Commits
Usamamos conventional commits

- `feat:` Quando o codigo adiciona uma nova feature
- `fix:` Quando o codigo conserta um erro
- `docs:` Para adicionar/atualizar documentação
- `chore:` Para realizar uma chore

# Fluxo de aplicação
```text
     ┌─────────┐     
     │ USUARIO │◄─┐  
     └────┬────┘  │  
          │       │  
          │       │  
          ▼       │  
┌─────────────────┴─┐
│       Front       │
├───────────────────┤
│                   │
│html               │
│css                │
│js                 │
└─┬─────────────────┘
  │               ▲  
  │    fastAPI    │  
  ▼               │  
┌─────────────────┴─┐
│      BACKEND      │
├───────────────────┤
│python             │
│fastAPI            │
│alembic            │
│                   │
└──────┬────────────┘
   ▲   │             
   │   │   SQLAchemy 
   │   ▼             
 ┌─┴────────────────┐
 │    POTGRESQL     │
 ├──────────────────┤
 │Tabelas           │
 │Todo controle     │
 │de estoque        │
 └──────────────────┘
```
# Requisições do cliente:

1. Um controle de estoque onde se pode seperar produtos por categoria
2. Seção de categorias deve ser escalavel, o cliente deve criar quantas categorias ele deseja (Na verdade ele pode ter até 2,147,483,647 categorias)
3. Seção de descrição onde se pode adicionar informações sobre o produto
4. Sistema de alerta quando um produto fica com pouco estoque

OBS: quantidade minima para alerta deve ser configuravel de produto para produto, 1000 pregos deve ser pouco, 3 martelos também deve ser pouco
Cliente não fez essa requisição mas ela deve existir para aplicação funcionar como o cliente entende.

Sistema de segurança e autênticação, uma simples camada adicional de segurança preservando a trindade CIA.
O cliente prefere um deploy fisico, fazendo o uso de um dispositivo local, mas para responder à atividade iremos realizar um deploy tempoŕario a nuvem.


Sistema de notificação quando produtos estão acabando.
Perguntar como essa notificação poderá ser feita.

# Frontend
A aplicação será um controle de estoque simples, não é necesário paginas ultra dinâmicas
Linguagens:
- html
- css
- js
Em caso de sugestões em linguagens de programação notificar no grupo e criar um decisão
em docs/decisions

## Paginas
1. login
Pagina de segurança (RNF)
2. dashboard com os alertas (alertar quando um prduto fica com poucas unidades)
    Essa é a parte principal da aplicação, ele irá monitorar os estoques
	filtro entre as tabelas
a. opção de adição
	dar o nome do produtor
	dar a descrição
	definir qtd atual
	definir o filtre em que se encaixa
3. Painel adiministrador
	definir nome
	definir senhas
	adicionar novas contas de administrador
	adicionar a uma tabela um produto
	
# Backend

Pyhton

## Ambiente Virtual

todo: add contexto sobre cada dep

- usar `source .venv/bin/activate`
- rodar `pip install -r requirements.txt` dentro do ambiente virtual
- profit

## Testar backend + endpoints
na raiz do projeto
```bash
uvicorn app.backend.main:app --reload
```

documentação sobre api dentro de `docs/`
```text
http://localhost:PORTA/docs
```

# Banco de dados

- PostgreSQL

```text
┌───────────────────────────────────────────────────────────────────────────────────┐
│  administradores                                                                  │
├───────────────────────────────────────────────────────────────────────────────────┤
│  administrador_id    : SMALLINT      [PK, IDENTITY]                               │
│  administrador_nome  : VARCHAR(30)   [NOT NULL, UNIQUE]                           │
│  senha_hash          : VARCHAR(300)  [NOT NULL]                                   │
│  criado_em           : TIMESTAMPTZ   [DEFAULT NOW()]                              │
├───────────────────────────────────────────────────────────────────────────────────┤
│  INDEX: idx_administrador_nome_lower (UNIQUE, LOWER(administrador_nome))          │
└───────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────┐
│  categorias                                                                       │
├───────────────────────────────────────────────────────────────────────────────────┤
│  categoria_id        : SMALLINT      [PK, IDENTITY]                               │
│  categoria_nome      : VARCHAR(50)   [NOT NULL, UNIQUE]                           │
├───────────────────────────────────────────────────────────────────────────────────┤
│  INDEX: idx_categoria_nome_lower (UNIQUE, LOWER(categoria_nome))                  │
└──────────────────────────────────────┬────────────────────────────────────────────┘
                                       │ (1)
                                       │
                                       │ Relacionamento 1:N (categoria_id)
                                       │ ON DELETE RESTRICT, ON UPDATE CASCADE
                                       │
                                       ▼ (N)
┌───────────────────────────────────────────────────────────────────────────────────┐
│  produtos                                                                         │
├───────────────────────────────────────────────────────────────────────────────────┤
│  produto_id          : SMALLINT                  [PK, IDENTITY]                   │
│  categoria_id        : SMALLINT                  [NOT NULL, FK -> categorias]     │
│  produto_nome        : VARCHAR(50)               [NOT NULL, UNIQUE]               │
│  produto_descricao   : VARCHAR(500)              [NOT NULL]                       │
│  quantidade          : quantidade_nao_negativa   [NOT NULL]                       │
│  criado_em           : TIMESTAMPTZ               [NOT NULL, DEFAULT NOW()]        │
├───────────────────────────────────────────────────────────────────────────────────┤
│  INDEX: uq_produto_nome (UNIQUE, LOWER(produto_nome))                             │
│  INDEX: idx_produtos_categoria_id                                                 │
└───────────────────────────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────────────────────────┐
│  DOMINIO / CUSTOM TYPE: quantidade_nao_negativa                                   │
├───────────────────────────────────────────────────────────────────────────────────┤
│  BASE TYPE: SMALLINT                                                              │
│  CONSTRAINT: CHECK (VALUE >= 0)                                                   │
└───────────────────────────────────────────────────────────────────────────────────┘
```
todo: add modelo logico em ascii

# Fluxo de desenvolvimento

```text
            DESENVOLVIMENTO           
                   │                  
      ┌────────────┴────────────┐     
      ▼                         ▼     
 FRONT END                    BANCO   
HTML/CSS/JS                 PostgreSQL
      │                         │     
      │                         ▼     
      │                    SQLAlchemy 
      │                         │     
      └────────────┬────────────┘     
                   ▼                  
               BACK END               
                FastAPI               
                   │                  
                   ▼                  
              INTEGRAÇÃO              
                   │                  
                   ▼                  
                TESTES                
```

# Como desenvolver o projeto:

# Requisições

- Python3
- docker
- dbeaver

# Configurar ambiente local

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
4. Criar banco de dados com schema.sql
5. Popular com seeds (opcional) seeds de adm não funcionam
6. configurar ambiente virtual python:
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

## Adicionar todas as seeds e schema manualmente
Sei que o projeto usa alembic mas configurar seu startup automatico foge do escopo atual.

- Rodar schema.sql através do SGDB.
- rodar as seeds em ordem através do SGBD
- NÃO RODAR SEED_001

# Testar aplicação
```bash
uvicorn app.backend.main:app --reload
```
```bash
python3 -m http.server 6969
```

### Configurações

- add SECRET_KEY e DATABASE_URL a configurações do vercel
- Rodar migrações contra o banco de dados na supabase
- configurar o database_url com o URL do banco de dados hospedado
- PURGAR TUDO DEPOIS DE DEPLOYMENT

# Software propietário, todos direitos reservados.

## Membros de equipe

```text
+-----------------+
|      Nome       |
+-----------------+
| Manoel Henrique |
| Ana Gabriela    | 
| Wilton Ferreita |
| Miguel Marques  |
| Clara Beatriz   |
+-----------------+
```
### Sempre testar codigo antes de comitar