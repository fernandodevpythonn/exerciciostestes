from flask import Flask

class ControllerProduto:
  def __init__(self,app):
    self.app = app

    self.app.add_url_rule(
      "/produtos",
      "produtos",
      self.produtos
    )

  def produtos(self):
    return "lista de produtos cadastrados",200

def criar_app():
  app = Flask(__name__)
  app.config.update(
    TESTING=True,
    SECRET_KEY="chave-test"
  )
  ControllerProduto(app)

  return app