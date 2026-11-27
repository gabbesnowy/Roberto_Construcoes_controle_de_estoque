from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.backend import services as servico
from app.backend.database import get_db
from app.backend.routers import administradores, categorias, dashboard, produtos

DbSession = Annotated[Session, Depends(get_db)]

app = FastAPI(
    title="RCCdE_API",
    description="API de controle de estoque",
    version="0.2.3", # betinha 
)

# Caminho absoluto para o template nao depender do diretorio de execucao
# templates = Jinja2Templates(
#     directory=str(Path(__file__).resolve().parent / "templates")
# )

app.add_middleware(
    # Temporario enquanto o frontend nao e definido
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True, # trocar para false
    allow_methods=["*"],
    allow_headers=["*"],
)

# Autenticacao/bootstrap
app.include_router(administradores.auth_router)
# CRUD
app.include_router(administradores.router)
app.include_router(categorias.router)
app.include_router(produtos.router)
# Dashboard json
app.include_router(dashboard.router)


@app.get("/", include_in_schema=False)
def dashboard_html(request: Request, db: DbSession):
    # A mesma funcao de servico alimenta a pagina e o endpoint json
    return templates.TemplateResponse(
        request,
        "dashboard.html",
        {
            "titulo": "Dashboard",
            "produtos": servico.obter_alertas(db),
            "total_alertas": servico.contar_alertas(db),
        },
    )


@app.get("/health")
def health_check():
    return {"message": "OK"}
