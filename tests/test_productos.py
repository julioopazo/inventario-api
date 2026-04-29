import pytest

producto_id = None

@pytest.mark.anyio
async def test_crear_producto(client):
    global producto_id
    response = await client.post("/v1/productos/", json={
        "nombre": "Producto Test",
        "categoria": "test",
        "precio": 999.0,
        "stock": 10
    })
    assert response.status_code == 201
    data = response.json()
    assert data["nombre"] == "Producto Test"
    assert data["stock"] == 10
    producto_id = data["id"]

@pytest.mark.anyio
async def test_listar_productos(client):
    response = await client.get("/v1/productos/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.anyio
async def test_obtener_producto(client):
    response = await client.get(f"/v1/productos/{producto_id}")
    assert response.status_code == 200
    assert response.json()["id"] == producto_id

@pytest.mark.anyio
async def test_obtener_producto_no_existe(client):
    response = await client.get("/v1/productos/000000000000000000000000")
    assert response.status_code == 404

@pytest.mark.anyio
async def test_actualizar_producto(client):
    response = await client.put(f"/v1/productos/{producto_id}", json={
        "stock": 50
    })
    assert response.status_code == 200
    assert response.json()["stock"] == 50

@pytest.mark.anyio
async def test_actualizar_producto_no_existe(client):
    response = await client.put("/v1/productos/000000000000000000000000", json={
        "stock": 5
    })
    assert response.status_code == 404

@pytest.mark.anyio
async def test_filtrar_por_categoria(client):
    response = await client.get("/v1/productos/?categoria=test")
    assert response.status_code == 200
    productos = response.json()
    assert all(p["categoria"] == "test" for p in productos)

@pytest.mark.anyio
async def test_eliminar_producto(client):
    response = await client.delete(f"/v1/productos/{producto_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Producto eliminado correctamente"

@pytest.mark.anyio
async def test_eliminar_producto_no_existe(client):
    response = await client.delete("/v1/productos/000000000000000000000000")
    assert response.status_code == 404