def test_rota_inicial(client):
  resposta = client.get("/")
  assert resposta.status_code == 200
  assert resposta.get_data(as_text=True) == "pagina inicial"

def test_rota_sobre(client):
  resposta = client.get("/sobre")
  assert resposta.status_code == 200
  assert resposta.get_data(as_text=True) == "sobre"



  