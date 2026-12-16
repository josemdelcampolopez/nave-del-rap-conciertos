from flask import Blueprint, jsonify
from flask import request

import model.repositorio_conciertos as repositorio
from model.validaciones import validar_reserva

api_bp = Blueprint("api", __name__)


@api_bp.route("/rest/obtener-conciertos")
def obtener_conciertos_rest():
    conciertos = repositorio.obtener_conciertos_json()
    return jsonify(conciertos)


@api_bp.route("/rest/obtener-detalles-concierto")
def obtener_detalles_concierto_rest():
    id_concierto = request.args.get("id", type=int)
    if id_concierto is None:
        return jsonify("El id del concierto no es válido"), 400

    concierto = repositorio.obtener_concierto_id(id_concierto)
    if concierto is None:
        return jsonify("Concierto no encontrado"), 404

    return jsonify(dict(concierto))


@api_bp.route("/rest/registrar-reserva-concierto", methods=["POST"])
def registrar_reserva_concierto_rest():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify("Los datos de la reserva no son válidos"), 400

    reserva = data.get("reserva")
    id_concierto = data.get("id_concierto")
    error = validar_reserva(reserva)
    if error:
        return jsonify(error), 400

    try:
        id_concierto = int(id_concierto)
    except (TypeError, ValueError):
        return jsonify("El concierto seleccionado no es válido"), 400

    concierto = repositorio.obtener_concierto_id(id_concierto)
    if concierto is None:
        return jsonify("Concierto no encontrado"), 404

    repositorio.registrar_reserva_concierto(id_concierto, reserva)
    return jsonify("Reserva registrada correctamente"), 201
