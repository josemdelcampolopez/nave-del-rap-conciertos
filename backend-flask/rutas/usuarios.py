from flask import Blueprint, redirect, render_template, request

import model.repositorio_usuarios as repositorio_usuarios
from model.validaciones import validar_usuario

usuarios_bp = Blueprint("usuarios", __name__)


@usuarios_bp.route("/listar-usuarios")
def listar_usuarios():
    usuarios = repositorio_usuarios.obtener_usuarios()
    return render_template("usuarios.html", data=usuarios)


@usuarios_bp.route("/registrar-usuario")
def registrar_usuario():
    return render_template("nuevo-usuario.html")


@usuarios_bp.route("/guardar-nuevo-usuario", methods=["POST"])
def guardar_nuevo_usuario():
    nombre = request.form.get("nombre", "")
    apellidos = request.form.get("apellidos", "")
    email = request.form.get("email", "")
    password = request.form.get("password", "")
    telefono = request.form.get("telefono", "")
    ciudad = request.form.get("ciudad", "")

    error = validar_usuario(
        {
            "nombre": nombre,
            "apellidos": apellidos,
            "email": email,
            "password": password,
            "telefono": telefono,
            "ciudad": ciudad,
        }
    )
    if error:
        return render_template("nuevo-usuario.html", error=error)

    repositorio_usuarios.registrar_usuario(
        nombre,
        apellidos,
        email,
        password,
        telefono,
        ciudad,
    )
    return redirect("/listar-usuarios")


@usuarios_bp.route("/editar-usuario/<int:id>")
def editar_usuario(id):
    usuario = repositorio_usuarios.obtener_usuario_id(id)
    if usuario is None:
        return "Usuario no encontrado", 404

    return render_template("editar-usuario.html", usuario=usuario)


@usuarios_bp.route("/actualizar-usuario-id/<int:id>", methods=["POST"])
def actualizar_usuario(id):
    usuario = repositorio_usuarios.obtener_usuario_id(id)
    if usuario is None:
        return "Usuario no encontrado", 404

    nombre = request.form.get("nombre", "").strip()
    apellidos = request.form.get("apellidos", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    telefono = request.form.get("telefono", "").strip()
    ciudad = request.form.get("ciudad", "").strip()

    error = validar_usuario(
        {
            "nombre": nombre,
            "apellidos": apellidos,
            "email": email,
            "password": password,
            "telefono": telefono,
            "ciudad": ciudad,
        },
        validar_password=False,
    )
    if error:
        return render_template("editar-usuario.html", usuario=usuario, error=error)

    if not password:
        password = usuario["password"]

    actualizado = repositorio_usuarios.actualizar_usuario_id(
        id, nombre, apellidos, email, password, telefono, ciudad
    )
    if not actualizado:
        return "Usuario no encontrado", 404

    return redirect("/listar-usuarios")


@usuarios_bp.route("/borrar-usuario/<int:id>", methods=["POST"])
def borrar_usuario(id):
    borrado = repositorio_usuarios.borrar_usuario_id(id)
    if not borrado:
        return "Usuario no encontrado", 404

    return redirect("/listar-usuarios")
