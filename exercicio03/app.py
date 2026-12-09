from flask import Flask
from produtos import ControllerProduto
def criar_app():
    app = Flask(__name__)

    app.config.update(
        TESTING= True,
        SECRET_KEY = "chave-testes"
    )
    
    ControllerProduto(app)
    return app