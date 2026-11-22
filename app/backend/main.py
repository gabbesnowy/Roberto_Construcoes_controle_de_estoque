# Importação das bliblioetecas fastAPI
from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates # Templates de Jinja

# SQLAlchemy
from sqlalchemy import select
from sqlalchemy.orm import Session

#  Importação dos models
from app.backend.models.administradores import Administradores
from app.backend.models.categorias import Categorias
from app.backend.models.produtos import Produtos

# Importação dos routers
from app.backend.routers import administradores, categorias, produtos

# Importação dos schemas
from app.backend.schemas.administrador_schema import AdministradorCreate, AdministradorUpdate, AdministradorResponse, AdministradorLogin
from app.backend.schemas.categorias_schema import CategoriaCreate, CategoriaResponse, CategoriaUpdate
from app.backend.schemas.produto_schema import ProdutoCreate, ProdutoResponse, ProdutoUpdate

# Importação das dependências
from pathlib import Path # usando para redirecionar o  caminho para testes de API

app = FastAPI(
    title="RCCdE_API",  # Roberto Construções Controle de Estoque
    description="API de controle de estoque",
    version="0.0.1",  # Ultra Alpha
)

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")

app.add_middleware(
    # Temporário enquanto o frontend não é definido
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(administradores.auth_router)
app.include_router(administradores.router)
app.include_router(categorias.router)
app.include_router(produtos.router)

# Rota de mesagem de status da API
@app.get("/", include_in_schema=False)
def root():
    return {"message": "API de Controle de Estoque está ativa."}

# Rota para o dashboard
@app.get("/dashboard", include_in_schema=False)
def dashboard(request: Request):
    return templates.TemplateResponse(request, "dashboard.html", {"titulo": "Dashboard"})

# check de api
@app.get("/health")
def health_check():
    return {"message": "OK"}


