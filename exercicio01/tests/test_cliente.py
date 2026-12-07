
def test_nome_cliente(cliente):
  assert cliente.nome == "Fernanda"

def test_email_cliente(cliente):
  assert cliente.email == "fernanda@gmail.com"

def test_idade_cliente(cliente):
  assert cliente.idade == 25