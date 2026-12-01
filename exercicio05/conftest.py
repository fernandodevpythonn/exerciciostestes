import pytest
from usuario import Usuario
from usuario import Sistema

@pytest.fixture
def usuario():
  return Usuario("Fernando","fernando@gmail.com")

@pytest.fixture
def sistema(usuario):
  return Sistema(usuario)

