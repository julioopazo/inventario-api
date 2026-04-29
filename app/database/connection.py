from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client: AsyncIOMotorClient = None

async def connect_db():
    global client
    client = AsyncIOMotorClient(MONGO_URI)
    print("✅ Conectado a MongoDB Atlas")

async def close_db():
    global client
    if client:
        client.close()
        print("🔌 Conexión a MongoDB cerrada")

def get_db():
    return client[DB_NAME]