from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.backend.routers import administradores, categorias, produtos

app = FastAPI(
    title="RCCdE_API",  # Roberto Construções Controle de Estoque
    description="API de controle de estoque",
    version="0.0.1",  # Ultra Alpha
)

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

@app.get("/", tags=["health"])
def root():
    return {"message": "API de Controle de Estoque está ativa."}


@app.get("/health", tags=["health"])
def check_health():
    return {"status": "OK"}
