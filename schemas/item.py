from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ItemBase(BaseModel):
    """Podstawowy schemat dla itemu"""
    name: str = Field(..., min_length=1, max_length=100, description="Nazwa itemu")
    description: Optional[str] = Field(None, max_length=500, description="Opcjonalny opis itemu")
    price: float = Field(..., gt=0, description="Cena itemu (musi być większa od 0)")
    tax: Optional[float] = Field(None, ge=0, description="Opcjonalny podatek (nie może być ujemny)")


class ItemCreate(ItemBase):
    """Schemat do tworzenia nowego itemu"""
    pass


class ItemUpdate(BaseModel):
    """Schemat do aktualizacji itemu"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)
    tax: Optional[float] = Field(None, ge=0)


class ItemResponse(ItemBase):
    """Schemat odpowiedzi dla itemu"""
    id: int = Field(..., description="Unikalny identyfikator itemu")
    created_at: datetime = Field(..., description="Data utworzenia")
    updated_at: Optional[datetime] = Field(None, description="Data ostatniej aktualizacji")

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    """Schemat dla odpowiedzi z wiadomością"""
    message: str = Field(..., description="Treść wiadomości")
    timestamp: datetime = Field(default_factory=datetime.now, description="Czas utworzenia wiadomości")


class ErrorResponse(BaseModel):
    """Schemat dla odpowiedzi z błędem"""
    error: str = Field(..., description="Opis błędu")
    detail: Optional[str] = Field(None, description="Szczegóły błędu")
    timestamp: datetime = Field(default_factory=datetime.now, description="Czas wystąpienia błędu")
