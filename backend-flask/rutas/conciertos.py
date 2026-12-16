import os

from flask import Blueprint, current_app, redirect, render_template, request

import model.repositorio_conciertos as repositorio
from model.validaciones import validar_concierto

conciertos_bp = Blueprint("conciertos", __name__)


@conciertos_bp.route("/listar-conciertos")
def listar_conciertos():
    conciertos = repositorio.obtener_conciertos()
    return render_template("conciertos.html", data=conciertos)


@conciertos_bp.route("/registrar-concierto")
def registrar_concierto():
    return render_template("nuevo-concierto.html")


@conciertos_bp.route("/guardar-nuevo-concierto", methods=["POST"])
def guardar_nuevo_concierto():
    artista = request.form.get("artista", "")
    subgenero = request.form.get("subgenero", "Rap")
    recinto = request.form.get("recinto", "")
    ciudad = request.form.get("ciudad", "")
    fecha = request.form.get("fecha", "")
    tipo_evento = request.form.get("tipo_evento", "Concierto")
    precio_entrada = request.form.get("precio_entrada")
    estado = request.form.get("estado", "Programado")
    notas = request.form.get("notas", "")

    error = validar_concierto(
        {
            "artista": artista,
            "subgenero": subgenero,
            "recinto": recinto,
            "ciudad": ciudad,
            "fecha": fecha,
            "tipo_evento": tipo_evento,
            "precio_entrada": precio_entrada,
            "estado": estado,
            "notas": notas,
        }
    )
    if error:
        return render_template("nuevo-concierto.html", error=error)

    fecha = fecha.replace("T", " ")
    precio_entrada = float(precio_entrada) if precio_entrada else None

    id_generada = repositorio.registrar_concierto(
        artista,
        subgenero,
        recinto,
        ciudad,
        fecha,
        tipo_evento,
        precio_entrada,
        estado,
        notas,
    )

    portada = request.files.get("portada")
    if not portada:
        return render_template("nuevo-concierto.html", error="Debes subir una portada")

    ruta_portada = os.path.join(
        current_app.root_path, "static", "img", str(id_generada) + ".jpg"
    )
    portada.save(ruta_portada)
    return redirect("/listar-conciertos")


@conciertos_bp.route("/editar-concierto/<int:id>")
def editar_concierto(id):
    concierto = repositorio.obtener_concierto_id(id)

    if concierto is None:
        return "Concierto no encontrado", 404

    return render_template("editar-concierto.html", concierto=concierto)


@conciertos_bp.route("/actualizar-concierto-id/<int:id>", methods=["POST"])
def actualizar_concierto(id):
    concierto = repositorio.obtener_concierto_id(id)
    if concierto is None:
        return "Concierto no encontrado", 404

    artista = request.form.get("artista", "")
    subgenero = request.form.get("subgenero", "Rap")
    recinto = request.form.get("recinto", "")
    ciudad = request.form.get("ciudad", "")
    fecha = request.form.get("fecha", "")
    tipo_evento = request.form.get("tipo_evento", "Concierto")
    precio_entrada = request.form.get("precio_entrada")
    estado = request.form.get("estado", "Programado")
    notas = request.form.get("notas", "")

    error = validar_concierto(
        {
            "artista": artista,
            "subgenero": subgenero,
            "recinto": recinto,
            "ciudad": ciudad,
            "fecha": fecha,
            "tipo_evento": tipo_evento,
            "precio_entrada": precio_entrada,
            "estado": estado,
            "notas": notas,
        }
    )
    if error:
        return render_template(
            "editar-concierto.html", concierto=concierto, error=error
        )

    fecha = fecha.replace("T", " ")
    precio_entrada = float(precio_entrada) if precio_entrada else None

    actualizado = repositorio.actualizar_concierto_id(
        id,
        artista,
        subgenero,
        recinto,
        ciudad,
        fecha,
        tipo_evento,
        precio_entrada,
        estado,
        notas,
    )

    if not actualizado:
        return "Concierto no encontrado", 404

    portada = request.files.get("portada")
    if portada and portada.filename:
        ruta_portada = os.path.join(
            current_app.root_path, "static", "img", str(id) + ".jpg"
        )
        portada.save(ruta_portada)

    return redirect("/listar-conciertos")


@conciertos_bp.route("/borrar-concierto/<int:id>", methods=["POST"])
def borrar_concierto(id):
    borrado = repositorio.borrar_concierto_id(id)
    if not borrado:
        return "Concierto no encontrado", 404

    ruta_portada = os.path.join(
        current_app.root_path, "static", "img", str(id) + ".jpg"
    )
    if os.path.exists(ruta_portada):
        os.remove(ruta_portada)

    return redirect("/listar-conciertos")
