from conta import ContaBancaria

def test_conta():
  conta = ContaBancaria()
  assert conta.depositar(200) == 2200
  assert conta.sacar(200) == 2000
