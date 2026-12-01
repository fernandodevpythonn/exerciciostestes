class ContaBancaria:
  def __init__(self,titular,saldo):
    self.titular = titular
    self.saldo = saldo


  def depositar(self,valor):
    self.saldo += valor

  def consultar_saldo(self):
    return self.saldo

  