import pytest
from source.service import app

@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

def test_root_route(client):
    response = client.get("/")
    assert response.status_code == 200, "El estado de la respuesta debe ser 200"
    assert response.data.decode() == "¡Hola Mundo desde Flask!", "El mensaje de respuesta no es el esperado"

def test_hello_routes(client):
    routes = ["/hello1", "/hello2", "/hello3", "/hello4"]
    
    for route in routes:
        response = client.get(route)
        assert response.status_code == 200, f"El estado de la respuesta para {route} debe ser 200"
        assert response.data.decode() == "¡Hola Mundo desde Flask!", f"El mensaje de respuesta para {route} no es el esperado"