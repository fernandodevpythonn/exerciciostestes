from conftest import sistema

def test_sistema(sistema):
  assert sistema.usuario.nome == "Fernando"