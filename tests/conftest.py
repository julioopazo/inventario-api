import pytest
from httpx import AsyncClient, ASGITransport
from main import app
from app.database.connection import connect_db, close_db

pytest_plugins = ('anyio',)

@pytest.fixture(scope="module")
def anyio_backend():
    return "asyncio"

@pytest.fixture(scope="module")
async def client():
    await connect_db()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    await close_db()