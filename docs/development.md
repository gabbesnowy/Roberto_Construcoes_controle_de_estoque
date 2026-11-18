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

`feat:` Quando o codigo adiciona uma nova feature
`fix:` Quando o codigo conserta um erro
`docs:` Para adicionar/atualizar documentação
`chore:` Para realizar uma chore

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

Separado por sessões, nesse caso diferentes tabelas

todo: perguntar em quantas separações ele quer, nesse caso separar os produtos em categorias cada categoria é sua propia tabela
tabelas sugeridas:
1. produtos_eletricos(fios) `faremos essa`
2. produtos_hidraulicos `faremos essa`
3. materias de construção `perguntar sobre`
3. produtos_canos(ou tourneiras) `perguntar sobre`
4. todos_produto(tabela para visualizar todos os produtos) `faremos essa`
5. administradores(tabela que serve para realizar autenticações a aplicação) `faremos essa`
6. Outros `perguntar sobre`
A quinta tabela é uma camada adicional de segurança.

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

todo: add blibliotecas a eambientação venv

# Banco de dados

- PostgreSQL

TODO: atualizar modelo
Modelo do banco de dados (não completo)
```text
+-------------------------------+       +------------------------------+
|       eletricos               |       |      hidraulica              |
+-------------------------------+       +------------------------------+
| id_eletrico            PK INT |       | id_hidraulica         PK INT |
| nome                  VARCHAR |       | nome                 VARCHAR |
| descricao             VARCHAR |       | descricao            VARCHAR |
| quantidaded          SMALLINT |       | quantidade          SMALLINT |
+-------------------------------+       +------------------------------+
        |                                     | 
        |                                     |
        |                                     |
        | (1, 1)                              | (1, 1)
        +---------------+---------------------+
                        |
                        v
            +-------------------------------+           +---------------------------+
            |        todos_produtos         |           |      administração        |
            +-------------------------------+           +---------------------------+
            | id_todos_produtos      PK INT |           | id_administracao   PK INT |
            | id_eletricos           FK INT |           | nome              VARCHAR |
            | id_hidraulica          FK INT |           | senha_hash        VARCHAR |
            | nome                  VARCHAR |           +---------------------------+
            | descricao             VARCHAR |
            | quantidade           SMALLINT |
            +-------------------------------+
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
### Sempre testar codigo antes de comitar