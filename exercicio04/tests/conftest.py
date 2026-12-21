import pytest
from flask import Flask

from Controller_basico import ControllerBasico

@pytest.fixture
def app():
  flask_app = Flask(__name__)
  flask_app.config.update(
    TESTING=True,
    SECRET_KEY="chave-test"
  )
  ControllerBasico(flask_app)
  return flask_app

@pytest.fixture
def client(app):
  return app.test_client()

