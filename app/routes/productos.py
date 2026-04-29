from fastapi import APIRouter, Query
from typing import Optional
from app.models.producto import ProductoCreate, ProductoUpdate, ProductoResponse
from app.services.producto_service import (
    crear_producto,
    listar_productos,
    obtener_producto,
    actualizar_producto,
    eliminar_producto
)

router = APIRouter(prefix="/v1/productos", tags=["Productos"])

@router.post("/", response_model=ProductoResponse, status_code=201,
    summary="Crear producto",
    description="Agrega un nuevo producto al inventario.")
async def post_producto(data: ProductoCreate):
    return await crear_producto(data)

@router.get("/", response_model=list[ProductoResponse], status_code=200,
    summary="Listar productos",
    description="Retorna todos los productos. Filtra por categoría con ?categoria=X.")
async def get_productos(categoria: Optional[str] = Query(None)):
    return await listar_productos(categoria)

@router.get("/{id}", response_model=ProductoResponse, status_code=200,
    summary="Obtener producto",
    description="Retorna el detalle de un producto por su ID.")
async def get_producto(id: str):
    return await obtener_producto(id)

@router.put("/{id}", response_model=ProductoResponse, status_code=200,
    summary="Actualizar producto",
    description="Actualiza uno o más campos de un producto existente.")
async def put_producto(id: str, data: ProductoUpdate):
    return await actualizar_producto(id, data)

@router.delete("/{id}", status_code=200,
    summary="Eliminar producto",
    description="Elimina un producto del inventario por su ID.")
async def delete_producto(id: str):
    return await eliminar_producto(id)