from conta import ContaBancaria
import pytest

@pytest.fixture
def conta():
  print("preparando teste")
  conta = ContaBancaria("Mariana",500)
  yield conta
  print("teste finalizado")

def test_conta_deposito(conta):
  conta.depositar(300)
  assert conta.consultar_saldo() == 800