import hmac

from flask import (
    Blueprint,
    current_app,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

inicio_bp = Blueprint("inicio", __name__)


@inicio_bp.route("/admin", methods=["GET", "POST"])
def inicio():
    if session.get("admin"):
        return render_template("admin.html")

    error = None
    if request.method == "POST":
        admin_password = current_app.config.get("ADMIN_PASSWORD")
        secret_key = current_app.config.get("SECRET_KEY")

        if not admin_password or not secret_key:
            error = "El acceso de administración no está configurado."
        elif hmac.compare_digest(request.form.get("password", ""), admin_password):
            session["admin"] = True
            return redirect(url_for("inicio.inicio"))
        else:
            error = "Contraseña incorrecta."

    return render_template("login-admin.html", error=error)
