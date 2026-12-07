import pytest

from models.cliente import Cliente

@pytest.fixture
def cliente():
  return Cliente("Fernanda","fernanda@gmail.com",25)
