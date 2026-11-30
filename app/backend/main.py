from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.backend.routers import administradores, categorias, dashboard, produtos

FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"

app = FastAPI(
    title="RCCdE_API",
    description="API de controle de estoque",
    version="0.2.3", # betinha 
)

app.add_middleware(
    # MUDAR DEPOIS MUDAR DEPOIS MUDAR DEPOIS MUDAR DEPOIS!!!!!!!!!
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


@app.get("/health")
def health_check():
    return {"message": "OK"}

# APONTA PARA OS ARQUIVOS EM FRONTEND
app.mount("/pages", StaticFiles(directory=FRONTEND_DIR / "pages"), name="frontend-pages")
app.mount("/src", StaticFiles(directory=FRONTEND_DIR / "src"), name="frontend-src")


@app.get("/", include_in_schema=False)
def pagina_inicial():
    return RedirectResponse(url="/pages/dashboard.html")


@app.get("/dashboard", include_in_schema=False)
def pagina_dashboard():
    return RedirectResponse(url="/pages/dashboard.html")
