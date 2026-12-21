from flask import Flask

def criar_app():
  app = Flask(__name__)
  app.config.update(
    TESTING=True,
    SECRET_KEY = "chave-test"
  )

  return app