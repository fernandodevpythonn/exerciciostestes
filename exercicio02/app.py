from flask import Flask

def criar_app():
  app = Flask(__name__)
  @app.route("/")
  def inicio():
    return "pagina inicial", 200

  return app