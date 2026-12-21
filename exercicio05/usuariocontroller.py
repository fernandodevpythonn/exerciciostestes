from flask import Flask

class UsuarioController:
  def __init__(self,app):
    self.app = app
    self.rotas = [
      ("/usuarios","usuarios",self.usuarios),
      ("/usuarios/novo","usuarionovo",self.usuarionovo)
    ]
    for rota,endpoint,funcao in self.rotas:
      app.add_url_rule(
        rota,
        endpoint,
        funcao
      )
  def usuarios(self):
    return "lista de usuarios",200

  def usuarionovo(self):
    return "cadastro de usuario",200