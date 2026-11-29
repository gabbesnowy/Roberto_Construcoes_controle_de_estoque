from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.backend.routers import administradores, categorias, dashboard, produtos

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
