class Produto:
  def __init__(self,nome = "caderno",preco = 25, quantidade = 100):
    self.nome = nome
    self.preco = preco
    self.quantidade = quantidade

  def calcular_total(self):
    valor_total = self.preco * self.quantidade
    return valor_total

  def aplicar_desconto(self,valor):
    desconto = valor * self.preco / 100
    valor_com_desconto = self.preco - desconto
    return valor_com_desconto

  def verificar_estoque(self,valor):
    if valor < self.quantidade:
      return True
    else:
      raise ValueError(f"erro: quantidade indisponível ({self.quantidade})") 
