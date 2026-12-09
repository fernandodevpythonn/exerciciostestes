from app import criar_app
import pytest

@pytest.fixture
def app():
    app = criar_app()
    return app
def test_rota_produtos():

