from produto import produto

def test_produto_nome(produto):
  assert produto.nome == "Teclado"

def test_produto_valor(produto):
  assert produto.preco ==  150

def test_produto_quantidade(produto):
  assert produto.quantidade == 5

def test_produto_total(produto):
  assert produto.calcular_total() == 750