

def test_venda(venda):
  assert venda.calcular_total() == 1800
  assert venda.quantidade == 2
  assert venda.produto.nome == "Monitor"