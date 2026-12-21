from controller_produto import criar_app
import pytest

@pytest.fixture
def app():
  app = criar_app()
  return app

@pytest.fixture
def client(app):
  return app.test_client()

def test_rota_produtos(client):
  resposta = client.get("/produtos")
  assert resposta.status_code == 200
  assert resposta.get_data(as_text=True) == "lista de produtos cadastrados"