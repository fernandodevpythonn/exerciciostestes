class ContaBancaria:
  def __init__(self,titular = "fernando", saldo = 2000):
    self.titular = titular
    self.saldo = saldo

  def depositar(self,valor):
    self.saldo += valor
    return self.saldo

  def sacar(self,valor):
    if valor < self.saldo:
     self.saldo -= valor 
     return self.saldo
    else:
      raise ValueError("Erro: saldo insuficiente")