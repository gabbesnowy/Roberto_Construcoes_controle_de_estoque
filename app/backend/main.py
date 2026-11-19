from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# from app.backend.database import engine, Base

from app.backend.models import administradores
# add quando estiverem feitos
# from app.backend.models import categorias, produtos

# add routers aqui quando existirem

# Base.metadata.create_all(bind=engine) O schema passa a ser criado/versionado pelo alembic

app = FastAPI(
    title="RCCdE_API", # Roberto Construções Controle de Estoque
    description="API de de controle de estoque",
    version="0.0.1", # Ultra Alpha
)

app.add_middleware(
    # Para fins de testes manter com os wildcards, revisar quando estiver pronto para deploy
    CORSMiddleware,
    allow_origins=["*"], # Qualquer origem
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir os routers aqui
# app.include_router(router)

@app.get("/health", tags=["health"])
def check_health():
    return {"status": "OK"}