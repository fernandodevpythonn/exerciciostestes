from produtos import Produto
produto = Produto()

def test_produto():
  assert produto.calcular_total() == 2500
  assert produto.aplicar_desconto(20) == 20
  assert produto.verificar_estoque(50) == True