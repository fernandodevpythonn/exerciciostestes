import pytest

class Produto:
  def __init__(self,nome,preco,quantidade):
    self.nome = nome
    self.preco = preco
    self.quantidade = quantidade

  def calcular_total(self):
    return self.preco * self.quantidade

@pytest.fixture
def produto():
  return Produto("Teclado",150,5)



