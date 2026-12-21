from app import criar_app
import pytest

@pytest.fixture
def app():
  app = criar_app()
  app.config.update(
    TESTING = True
  )
  return app

@pytest.fixture
def client(app):
  return app.test_client()

def test_pagina_inicial(client):
  resposta = client.get("/")
  assert resposta.status_code == 200
  assert resposta.get_data(as_text=True) == "pagina inicial"