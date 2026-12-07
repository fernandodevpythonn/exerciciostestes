class Estoque:
  def __init__(self,produto,quantidade):
    self.produto = produto
    self.quantidade = quantidade

  def adicionar_estoque(self,valor):
    self.quantidade += valor

  def consultar_quantidade(self):
    return self.quantidade