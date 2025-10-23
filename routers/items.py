from fastapi import APIRouter, HTTPException, status
from typing import List
from datetime import datetime
from schemas.item import ItemCreate, ItemUpdate, ItemResponse, ErrorResponse

# Tworzenie routera dla itemów
router = APIRouter(
    prefix="/api/v1/items",
    tags=["Itemy"],
    responses={
        404: {"description": "Item nie został znaleziony"},
        422: {"description": "Błąd walidacji danych"}
    },
)

# Symulowana baza danych w pamięci
items_db = []
next_id = 1


@router.post("/",
             summary="Dodaj nowy item",
             description="Dodaje nowy item do bazy danych",
             response_model=ItemResponse,
             status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate):
    """
    Dodaj nowy item.
    
    - **name**: Nazwa itemu (wymagana, 1-100 znaków)
    - **description**: Opcjonalny opis itemu (max 500 znaków)
    - **price**: Cena itemu (wymagana, > 0)
    - **tax**: Opcjonalny podatek (≥ 0)
    """
    global next_id
    
    new_item = ItemResponse(
        id=next_id,
        name=item.name,
        description=item.description,
        price=item.price,
        tax=item.tax,
        created_at=datetime.now(),
        updated_at=None
    )
    
    items_db.append(new_item)
    next_id += 1
    
    return new_item


@router.get("/",
            summary="Pobierz wszystkie itemy",
            description="Zwraca listę wszystkich itemów",
            response_model=List[ItemResponse])
async def get_items(skip: int = 0, limit: int = 100):
    """
    Pobierz wszystkie itemy z paginacją.
    
    - **skip**: Liczba itemów do pominięcia (domyślnie 0)
    - **limit**: Maksymalna liczba itemów do zwrócenia (domyślnie 100)
    """
    return items_db[skip:skip + limit]


@router.get("/{item_id}",
            summary="Pobierz item po ID",
            description="Pobiera item o podanym ID",
            response_model=ItemResponse)
async def get_item(item_id: int):
    """
    Pobierz item po ID.
    
    - **item_id**: ID itemu do pobrania
    """
    for item in items_db:
        if item.id == item_id:
            return item
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item o ID {item_id} nie został znaleziony"
    )


@router.put("/{item_id}",
            summary="Aktualizuj item",
            description="Aktualizuje istniejący item",
            response_model=ItemResponse)
async def update_item(item_id: int, item_update: ItemUpdate):
    """
    Aktualizuj item po ID.
    
    - **item_id**: ID itemu do aktualizacji
    - **item_update**: Dane do aktualizacji (tylko podane pola zostaną zaktualizowane)
    """
    for i, item in enumerate(items_db):
        if item.id == item_id:
            # Aktualizuj tylko podane pola
            update_data = item_update.dict(exclude_unset=True)
            updated_item = item.dict()
            updated_item.update(update_data)
            updated_item["updated_at"] = datetime.now()
            
            # Zastąp stary item nowym
            items_db[i] = ItemResponse(**updated_item)
            return items_db[i]
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item o ID {item_id} nie został znaleziony"
    )


@router.delete("/{item_id}",
               summary="Usuń item",
               description="Usuwa item o podanym ID",
               status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):
    """
    Usuń item po ID.
    
    - **item_id**: ID itemu do usunięcia
    """
    for i, item in enumerate(items_db):
        if item.id == item_id:
            del items_db[i]
            return
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item o ID {item_id} nie został znaleziony"
    )
