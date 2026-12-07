from flask import Flask

def criar_app():
    app = Flask(__name__)

    @app.route("/inicio")
    def inicio():
        return "bem vindo ao sistema"

    return app