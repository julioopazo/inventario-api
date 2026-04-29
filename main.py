from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database.connection import connect_db, close_db
from app.routes.productos import router as productos_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_db()
    yield
    await close_db()

app = FastAPI(
    title="API REST Inventario",
    description="API para gestión de inventario de pequeños comercios de Quilicura.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(productos_router)

@app.get("/", tags=["Root"])
async def root():
    return {
        "mensaje": "API REST Inventario v1.0.0",
        "docs": "/docs",
        "version": "1.0.0"
    }