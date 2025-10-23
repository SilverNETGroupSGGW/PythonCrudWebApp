from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import basic, items

# Tworzenie aplikacji FastAPI z metadanymi
app = FastAPI(
    title="Moja Aplikacja FastAPI",
    description="Profesjonalna aplikacja FastAPI z routerami i dokumentacją Swagger",
    version="1.0.0",
    docs_url="/swagger",  # Swagger UI będzie dostępny pod /swagger
    redoc_url="/redoc",   # ReDoc będzie dostępny pod /redoc
    openapi_url="/openapi.json"  # OpenAPI schema
)

# Konfiguracja CORS (Cross-Origin Resource Sharing)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # W produkcji zastąp konkretnymi domenami
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dodawanie routerów do aplikacji
app.include_router(basic.router)
app.include_router(items.router)

# Endpoint dla głównej strony (bez prefiksu API)
@app.get("/",
         summary="Strona główna",
         description="Zwraca podstawowe powitanie",
         tags=["Główna"])
async def root():
    """
    Endpoint główny aplikacji.
    
    Zwraca podstawową wiadomość powitalną.
    """
    return {"message": "Witaj w aplikacji FastAPI!", "docs": "/swagger"}
