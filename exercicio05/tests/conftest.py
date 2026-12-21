import pytest
from flask import Flask
from usuariocontroller import UsuarioController

@pytest.fixture
def app():
  flask_app = Flask(__name__)
  flask_app.config.update(
    TESTING=True,
    SECRET_KEY = "chave-test"
  )
  UsuarioController(flask_app)
  return flask_app

@pytest.fixture
def client(app):
  return app.test_client()