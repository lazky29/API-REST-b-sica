from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date

class ProductoBase(BaseModel):
    nombre: str = Field(..., example="Leche")
    descripcion: Optional[str] = Field(None, example="Leche entera UHT")
    precio: float = Field(..., example=1.50)
    stock: int = Field(..., example=50)
    fecha_caducidad: date = Field(..., example="2026-03-31")

class ProductoCreate(ProductoBase):
    pass

class Producto(ProductoBase):
    id: int = Field(..., example=1)

    class Config:
        from_attributes = True # Changed from orm_mode to from_attributes for Pydantic v2
