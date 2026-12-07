import pytest
from models.produto import Produto
from models.venda import Venda

@pytest.fixture
def produto():
  return Produto("Monitor",900)

@pytest.fixture
def venda(produto):
  return Venda(produto,2)