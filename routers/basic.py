from fastapi import APIRouter
from schemas.item import MessageResponse

# Tworzenie routera dla podstawowych endpointów
router = APIRouter(
    prefix="/api/v1",
    tags=["Podstawowe"],
    responses={404: {"description": "Nie znaleziono"}},
)


@router.get("/", 
           summary="Strona główna",
           description="Zwraca podstawowe powitanie",
           response_model=MessageResponse)
async def root():
    """
    Endpoint główny aplikacji.
    
    Zwraca podstawową wiadomość powitalną z timestampem.
    """
    return MessageResponse(message="Hello World")


@router.get("/health",
            summary="Status aplikacji",
            description="Sprawdza czy aplikacja działa poprawnie",
            response_model=MessageResponse)
async def health_check():
    """
    Health check endpoint.
    
    Używany do sprawdzania czy aplikacja działa poprawnie.
    """
    return MessageResponse(message="Aplikacja działa poprawnie")


@router.get("/hello/{name}",
            summary="Powitanie użytkownika",
            description="Zwraca spersonalizowaną wiadomość powitalną",
            response_model=MessageResponse)
async def say_hello(name: str):
    """
    Powitanie spersonalizowane.
    
    - **name**: Imię użytkownika do powitania
    """
    return MessageResponse(message=f"Hello {name}")
