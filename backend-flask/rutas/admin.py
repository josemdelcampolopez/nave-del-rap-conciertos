from flask import Blueprint, redirect, request, session, url_for

autenticacion_bp = Blueprint("autenticacion", __name__)


@autenticacion_bp.before_app_request
def exigir_sesion_admin():
    endpoint = request.endpoint or ""
    rutas_admin = ("conciertos.", "usuarios.", "reservas.")

    if endpoint.startswith(rutas_admin) and not session.get("admin"):
        return redirect(url_for("inicio.inicio"))
