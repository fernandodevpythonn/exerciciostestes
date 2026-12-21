

def test_usuario(client):
  resposta = client.get("/usuarios")
  assert resposta.status_code == 200
  assert resposta.get_data(as_text=True) == "lista de usuarios"

def test_novo_usuario(client):
  resposta = client.get("/usuarios/novo")
  assert resposta.status_code == 200
  assert resposta.get_data(as_text=True) == "cadastro de usuario"