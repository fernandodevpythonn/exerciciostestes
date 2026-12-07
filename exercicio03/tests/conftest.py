import pytest
from models.usuario import Usuario
from models.sistema import Sistema

@pytest.fixture
def usuario():
  return Usuario("Carlos","carlos@gmail.com")

@pytest.fixture
def sistema(usuario):
  return Sistema(usuario)