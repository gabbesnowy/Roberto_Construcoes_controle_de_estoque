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
# Software propietário, todos direitos reservados.


# como criar um servidor hibrido

<h2>Sites e videos para aprender o termux</h2>

- **Termux Wiki (Getting Started)**: A documentação oficial. Explica o que é o Termux, como ele funciona no Android (sem root) e quais são os primeiros passos.[](https://wiki.termux.dev/wiki/Getting_started)
    **Link**: `https://wiki.termux.dev/wiki/Getting_started`
- **Termux Wiki (FAQ)**: Perguntas frequentes que cobrem desde requisitos de sistema até limitações em versões mais novas do Android.[](https://wiki.termux.dev/wiki/FAQ)
    **Link**: `https://wiki.termux.dev/wiki/FAQ`    
- **Termux App Docs (GitHub)**: Documentação técnica e oficial mantida no repositório do projeto.[](https://github.com/rizwanazeezmohammed-coder/termux-app/blob/401bbe54b8f4e68302b1ff70678015a24628fb1d/docs/en/index.md)
    **Link**: `https://github.com/termux/termux-app/tree/master/docs`
- **Full Termux Tutorial | Learn Termux In One Video** (≈ 36 min, em inglês): Um dos tutoriais mais completos para começar, cobrindo desde a instalação via F-Droid até comandos básicos, gerenciamento de arquivos e o uso da Termux API.
 **Link para busca no YouTube**: `https://www.youtube.com/results?search_query=Full+Termux+Tutorial+Learn+Termux+In+One+Video`

<h2>Sites e videos de como usar os servidores</h2>

- **PostgreSQL no Termux**: Um vídeo que demonstra a instalação e execução do servidor de banco de dados PostgreSQL em um celular Android usando o Termux.
    **Link**: `https://youtu.be/7edutr-ALdc`
- **Deploy de FastAPI no Vercel**: Um tutorial rápido (menos de 6 minutos) mostrando como fazer o deploy de uma aplicação FastAPI na Vercel.[](https://podwise.ai/episodes/6703441)
    **Link**: `https://youtu.be/0zb2kohYZIM`
- **Deploy de Backend no Vercel**: Um vídeo focado em fazer o deploy de um backend (APIs e funções) na Vercel, que é útil para entender o fluxo geral da plataforma.[](https://community.vercel.com/t/deploying-is-more-difficult-than-expected-next-js-supabase-python/524.md)
    **Link**: `https://youtu.be/yLMODEUPJdU`
------------------------------------------------------------------------
- **Termux & PostgreSQL**: O ponto de partida ideal é o **Wiki oficial do Termux**, que contém os comandos exatos para inicializar o banco de dados e criar usuários. A página está disponível em:`https://wiki.termux.dev/wiki/Postgresql`.[](https://wiki.termux.dev/wiki/Postgresql)
- **Supabase & Vercel (Conexão Serverless)**: A documentação do Supabase sobre **"Serverless drivers"** é essencial. Ela explica detalhadamente como usar o **Transaction Pooler (porta 6543)** e até menciona o sufixo `?workaround=supabase-pooler.vercel` que pode ser necessário para a conexão funcionar corretamente no Vercel. Link: `https://supabase.com/docs/guides/database/connecting-to-postgres/serverless-drivers`.[](https://supabase.com/docs/guides/database/connecting-to-postgres/serverless-drivers)
- **Vercel & Python**: A documentação oficial da Vercel sobre o **"Python Runtime"** explica como a plataforma detecta frameworks como Flask e FastAPI e como estruturar seu projeto para o deploy. Link: `https://vercel-docs.vercel.sh/docs/functions/runtimes/python`.[](https://vercel-docs.vercel.sh/docs/functions/runtimes/python)
- **Nginx no Termux**: Um guia prático de instalação e configuração do Nginx no Termux pode ser encontrado em `https://termux.achik.us/nginx-installation-setup-guide/`
------------------------------------------------------------------------

<h1>Documentação de como fazer o servidor hibrido</h1>

<h5>COmo instalar o termux e instalar depencencias</h5>

 pegue um celular ou tablet, recomendo um usado ou que você ou usara para o cotidiano. existem duas formas para instalar, ou na playstore(esta desatualizado) ou no instalador oficial que se encontra ele é o F-Droid. apos baixa o termux se vai abrir ele e fazer os seguintes comandos `pkg update && pkg upgrade -y`, para atualizar tudo.
 
 
<h2>Passo a Passo para Montar o Ambiente</h2>

1. Preparando o Termux (Seu Ambiente de Desenvolvimento)

O Termux será sua central de comando. A base é instalar o Python, o Git e as ferramentas de compilação.
```bash
pkg install python git postgresql -y
```

2.  Crie um ambiente virtual Python para o seu projeto:
```bash
python -m venv venv
source venv/bin/activate
```

3. Configurar o superbase:

- Crie um projeto no supabase.com/dashboard.
- Vá em Project Settings > Database.
- Copie a Connection String (URI). Ela será algo como: postgresql://postgres:[SUA-SENHA]@db.[SEU-PROJETO].supabase.co:5432/postgres.
- Guarde essa URL.

4. Desenvolvendo o Backend:

Com o ambiente ativado no Termux, instale as dependências do seu backend:

```bash
pip install fastapi "uvicorn[standard]" sqlalchemy alembic asyncpg python-dotenv
```

Um exemplo básico:

```python

from fastapi import FastAPI
from .database import engine
from . import models

# models.Base.metadata.create_all(bind=engine) # Evite usar em produção, use Alembic

app = FastAPI()

@app.get("/api/status")
def read_status():
    return {"status": "API Híbrida está no ar!"}
```

5. Desenvolvendo o Frontend:

No seu frontend, as chamadas para a API devem apontar para a URL onde o backend está rodando. Durante o desenvolvimento no Termux, será http://localhost:8000. Após o deploy, será a URL da sua aplicação na Vercel.

6. O Deploy na Vercel:

A Vercel pode hospedar seu frontend estático e o backend FastAPI no mesmo projeto.

    Prepare o repositório: Crie um repositório no GitHub e envie seu código (as pastas backend e frontend).

    Importe na Vercel: No dashboard da Vercel, clique em "Add New... > Project" e importe seu repositório do GitHub.

    Configuração Automática: A Vercel é inteligente. Ela detectará a pasta do seu frontend e a presença do FastAPI no backend.

    Variáveis de Ambiente: Este passo é crucial. Na Vercel, vá em Settings > Environment Variables e adicione DATABASE_URL com a string de conexão do seu banco Supabase.

    Deploy: Clique em "Deploy". A Vercel fará o build e logo você terá uma URL pública para acessar seu sistema completo.