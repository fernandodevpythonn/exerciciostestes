import pytest

from models.estoque import Estoque

@pytest.fixture(scope="module")
def estoque():
  return Estoque("Mouse",10)

