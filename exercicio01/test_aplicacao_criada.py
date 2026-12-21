from app import criar_app

def test_aplicacao():
  assert criar_app().testing == True
def test_chave_secreta():
  assert criar_app().secret_key == "chave-test"