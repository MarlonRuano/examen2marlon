from pydantic import BaseModel, Field, field_validator
from typing import Literal, Optional
from datetime import datetime

Categorias = Literal["Pan", "Pastelería", "Bebidas", "Otros"]

class ProductBase(BaseModel):
    nombre: str = Field(..., max_length=150)
    sku: str = Field(..., examples=["PAN-0001"])
    categoria: Categorias
    precio_unitario: float = Field(..., gt=0, description="Dos decimales")
    stock: int = Field(0, ge=0)
    disponible: bool = True

    @field_validator("precio_unitario")
    @classmethod
    def two_decimals(cls, v: float) -> float:
        # Limit to 2 decimals for validation purposes
        if round(v, 2) != v:
            raise ValueError("precio_unitario debe tener como máximo 2 decimales")
        return v

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    nombre: Optional[str] = Field(None, max_length=150)
    categoria: Optional[Categorias] = None
    precio_unitario: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    disponible: Optional[bool] = None

    @field_validator("precio_unitario")
    @classmethod
    def two_decimals_opt(cls, v: float | None) -> float | None:
        if v is None:
            return v
        if round(v, 2) != v:
            raise ValueError("precio_unitario debe tener como máximo 2 decimales")
        return v

class ProductOut(ProductBase):
    id: int
    fecha_registro: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True
