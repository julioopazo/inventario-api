# 🛒 API REST — Gestión de Inventario

API REST para la gestión de inventario de pequeños comercios de Quilicura, desarrollada con FastAPI y MongoDB Atlas.

## 🚀 Demo en producción

**URL Base:** https://inventario-api-oo11.onrender.com  
**Documentación Swagger:** https://inventario-api-oo11.onrender.com/docs

## 🛠️ Stack tecnológico

| Tecnología | Rol |
|---|---|
| Python 3.11+ | Lenguaje |
| FastAPI | Framework API |
| MongoDB Atlas | Base de datos NoSQL |
| motor 3.6 | Driver async MongoDB |
| Pydantic v2 | Validación de datos |
| pytest + pytest-cov | Tests (97% cobertura) |
| Render | Deploy gratuito |

## 📋 Endpoints

| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/v1/productos/` | Crear producto |
| GET | `/v1/productos/` | Listar productos |
| GET | `/v1/productos/{id}` | Obtener producto |
| PUT | `/v1/productos/{id}` | Actualizar producto |
| DELETE | `/v1/productos/{id}` | Eliminar producto |

## 📦 Instalación local

```bash
# Clonar el repositorio
git clone https://github.com/julioopazo/inventario-api.git
cd inventario-api

# Crear entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Crear archivo .env
MONGO_URI=tu_connection_string
DB_NAME=inventario_db

# Levantar el servidor
uvicorn main:app --reload
```

## 🧪 Tests

```bash
pytest tests/ -v --cov=app --cov-report=term-missing
```

Cobertura actual: **97%**

## 📁 Estructura del proyecto
inventario-api/
├── main.py
├── requirements.txt
├── app/
│   ├── routes/productos.py
│   ├── services/producto_service.py
│   ├── models/producto.py
│   └── database/connection.py
└── tests/
└── test_productos.py

## 📚 Contexto académico

Proyecto desarrollado para la asignatura **Bases de Datos No Estructuradas** — INACAP Campus Apoquindo, Analista Programador, Tercer Semestre.

**Versión:** v1.0.0 | **Autor:** Tulio Opazo