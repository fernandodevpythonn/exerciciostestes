

def test_estoque(estoque):
  assert estoque.produto == "Mouse"
  assert estoque.consultar_quantidade() == 30
  