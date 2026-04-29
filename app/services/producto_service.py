from bson import ObjectId
from datetime import datetime, timezone
from fastapi import HTTPException
from app.database.connection import get_db
from app.models.producto import ProductoCreate, ProductoUpdate

def producto_to_response(producto: dict) -> dict:
    producto["id"] = str(producto["_id"])
    del producto["_id"]
    return producto

async def crear_producto(data: ProductoCreate) -> dict:
    db = get_db()
    now = datetime.now(timezone.utc).isoformat()
    nuevo = {
        **data.model_dump(exclude_none=True),
        "fecha_creacion": now,
        "fecha_actualizacion": now
    }
    resultado = await db.productos.insert_one(nuevo)
    creado = await db.productos.find_one({"_id": resultado.inserted_id})
    return producto_to_response(creado)

async def listar_productos(categoria: str = None) -> list:
    db = get_db()
    filtro = {}
    if categoria:
        filtro["categoria"] = categoria
    cursor = db.productos.find(filtro).sort("nombre", 1)
    productos = await cursor.to_list(length=100)
    return [producto_to_response(p) for p in productos]

async def obtener_producto(id: str) -> dict:
    db = get_db()
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=422, detail="ID inválido")
    producto = await db.productos.find_one({"_id": ObjectId(id)})
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto_to_response(producto)

async def actualizar_producto(id: str, data: ProductoUpdate) -> dict:
    db = get_db()
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=422, detail="ID inválido")
    campos = data.model_dump(exclude_none=True)
    if not campos:
        raise HTTPException(status_code=422, detail="No hay campos para actualizar")
    campos["fecha_actualizacion"] = datetime.now(timezone.utc).isoformat()
    resultado = await db.productos.update_one(
        {"_id": ObjectId(id)},
        {"$set": campos}
    )
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return await obtener_producto(id)

async def eliminar_producto(id: str) -> dict:
    db = get_db()
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=422, detail="ID inválido")
    resultado = await db.productos.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"message": "Producto eliminado correctamente"}