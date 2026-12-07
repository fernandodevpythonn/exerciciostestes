from app import criar_app
import pytest

@pytest.fixture
def app():
    app = criar_app()
    app.config["TESTING"]= True
    return app
 
def test_rotas(app):
    client = app.test_client()
    resposta = client.get("/inicio")
    
    assert resposta.status_code == 200
    assert resposta.data.decode("utf-8") == "bem vindo ao sistema"