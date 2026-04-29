from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ProductoCreate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=200)
    categoria: str = Field(..., min_length=1)
    precio: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    descripcion: Optional[str] = Field(None, max_length=500)
    fecha_vencimiento: Optional[str] = None

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=200)
    categoria: Optional[str] = None
    precio: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    descripcion: Optional[str] = None
    fecha_vencimiento: Optional[str] = None

class ProductoResponse(BaseModel):
    id: str
    nombre: str
    categoria: str
    precio: float
    stock: int
    descripcion: Optional[str] = None
    fecha_vencimiento: Optional[str] = None
    fecha_creacion: str
    fecha_actualizacion: str