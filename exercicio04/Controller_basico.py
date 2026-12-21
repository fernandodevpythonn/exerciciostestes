from flask import Flask

class ControllerBasico:
  def __init__(self,app):
    self.app = app
    self.rotas = [
      ("/","paginainicial",self.paginainicial),
      ("/sobre","sobre",self.sobre)
    ]
    for rota,endpoint,funcao in self.rotas:
      app.add_url_rule(
        rota,
        endpoint,
        funcao
      )

  def paginainicial(self):
    return "pagina inicial",200

  def sobre(self):
    return "sobre",200

