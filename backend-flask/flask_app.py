import os

from flask import Flask

from rutas.api import api_bp
from rutas.admin import autenticacion_bp
from rutas.conciertos import conciertos_bp
from rutas.inicio import inicio_bp
from rutas.publico import publico_bp
from rutas.reservas import reservas_bp
from rutas.usuarios import usuarios_bp

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY")
app.config["ADMIN_PASSWORD"] = os.environ.get("ADMIN_PASSWORD")

app.register_blueprint(inicio_bp)
app.register_blueprint(api_bp)
app.register_blueprint(conciertos_bp)
app.register_blueprint(publico_bp)
app.register_blueprint(reservas_bp)
app.register_blueprint(usuarios_bp)
app.register_blueprint(autenticacion_bp)


if __name__ == "__main__":
    app.config["DEBUG"] = True
    app.run()
