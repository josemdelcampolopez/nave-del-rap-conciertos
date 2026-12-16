from flask import Blueprint, render_template

publico_bp = Blueprint("publico", __name__)


@publico_bp.route("/")
@publico_bp.route("/conciertos")
@publico_bp.route("/registro-reserva/<int:id>")  # rutas de Angular: al recargar, Flask devuelve la app
def inicio(id=None):
    return render_template("index.html")
