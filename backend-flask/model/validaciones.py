import re
from datetime import datetime


def validar_usuario(usuario, validar_password=True):
    nombre = usuario.get("nombre", "")
    apellidos = usuario.get("apellidos", "")
    email = usuario.get("email", "")
    password = usuario.get("password", "")
    telefono = usuario.get("telefono", "")
    ciudad = usuario.get("ciudad", "")

    if not isinstance(nombre, str) or not re.match(
        r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,50}$", nombre
    ):
        return "Nombre debe tener entre 2 y 50 caracteres"

    if not isinstance(apellidos, str) or not re.match(
        r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,80}$", apellidos
    ):
        return "Apellidos debe tener entre 2 y 80 caracteres"

    if not isinstance(email, str) or not re.match(
        r"^[\w.\-]+@[\w\-]+(\.[\w\-]+)+$", email
    ):
        return "El email no tiene un formato válido"

    if validar_password and not re.match(r"^\S{6,30}$", password):
        return "La contraseña debe tener entre 6 y 30 caracteres sin espacios"

    if password and not re.match(r"^\S{6,30}$", password):
        return "La contraseña debe tener entre 6 y 30 caracteres sin espacios"

    if telefono and (
        not isinstance(telefono, str) or not re.match(r"^\d{9}$", telefono)
    ):
        return "El teléfono debe tener 9 dígitos"

    if not isinstance(ciudad, str) or not re.match(
        r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,50}$", ciudad
    ):
        return "Ciudad debe tener entre 2 y 50 caracteres"

    return None


def validar_concierto(concierto):
    artista = concierto.get("artista", "")
    subgenero = concierto.get("subgenero", "Rap")
    recinto = concierto.get("recinto", "")
    ciudad = concierto.get("ciudad", "")
    fecha = concierto.get("fecha", "")
    tipo_evento = concierto.get("tipo_evento", "Concierto")
    precio_entrada = concierto.get("precio_entrada")
    estado = concierto.get("estado", "Programado")
    notas = concierto.get("notas", "")

    if not isinstance(artista, str) or not re.match(
        r"^[a-zA-Z0-9\sáéíóúñüÁÉÍÓÚÑÜ\-.]{2,50}$", artista
    ):
        return "Artista debe tener entre 2 y 50 caracteres"

    if not isinstance(subgenero, str) or not re.match(
        r"^[a-zA-Z0-9\sáéíóúñüÁÉÍÓÚÑÜ\-]{2,30}$", subgenero
    ):
        return "Subgénero debe tener entre 2 y 30 caracteres"

    if not isinstance(recinto, str) or not re.match(
        r"^[a-zA-Z0-9\sáéíóúñüÁÉÍÓÚÑÜ\-.,']{2,80}$", recinto
    ):
        return "Recinto debe tener entre 2 y 80 caracteres"

    if not isinstance(ciudad, str) or not re.match(
        r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,50}$", ciudad
    ):
        return "Ciudad debe tener entre 2 y 50 caracteres"

    try:
        datetime.strptime(fecha, "%Y-%m-%dT%H:%M")
    except (TypeError, ValueError):
        return "La fecha no tiene un formato válido"

    if not isinstance(tipo_evento, str) or not re.match(
        r"^[a-zA-Z0-9\sáéíóúñüÁÉÍÓÚÑÜ\-]{2,30}$", tipo_evento
    ):
        return "Tipo de evento debe tener entre 2 y 30 caracteres"

    if precio_entrada and (
        not isinstance(precio_entrada, str)
        or not re.match(r"^\d+(\.\d{1,2})?$", precio_entrada)
    ):
        return "El precio debe ser un número con hasta dos decimales"

    if estado not in ["Programado", "Agotado", "Cancelado"]:
        return "El estado seleccionado no es válido"

    if not isinstance(notas, str) or len(notas) > 500:
        return "Las notas no pueden superar los 500 caracteres"

    return None


def validar_reserva(reserva):
    if not isinstance(reserva, dict):
        return "Los datos de la reserva no son válidos"

    campos_texto = (
        "nombre",
        "apellidos",
        "email",
        "telefono",
        "ciudad",
        "codigo_postal",
    )
    for campo in campos_texto:
        valor = reserva.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return "Todos los campos son obligatorios"
        reserva[campo] = valor.strip()

    observaciones = reserva.get("observaciones", "")
    if not isinstance(observaciones, str):
        return "Las observaciones no son válidas"
    reserva["observaciones"] = observaciones.strip()

    if not re.match(r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,50}$", reserva["nombre"]):
        return "Nombre debe tener entre 2 y 50 caracteres"

    if not re.match(r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,80}$", reserva["apellidos"]):
        return "Apellidos debe tener entre 2 y 80 caracteres"

    if not re.match(r"^[\w.\-]+@[\w\-]+(\.[\w\-]+)+$", reserva["email"]):
        return "El email no tiene un formato válido"

    if not re.match(r"^\d{9}$", reserva["telefono"]):
        return "El teléfono debe tener 9 dígitos"

    if not re.match(r"^[a-zA-Z\sáéíóúñüÁÉÍÓÚÑÜ\-']{2,50}$", reserva["ciudad"]):
        return "Ciudad debe tener entre 2 y 50 caracteres"

    if not re.match(r"^\d{5}$", reserva["codigo_postal"]):
        return "El código postal debe tener 5 dígitos"

    if len(reserva["observaciones"]) > 500:
        return "Las observaciones no pueden superar los 500 caracteres"

    numero_entradas = reserva.get("numero_entradas")
    if isinstance(numero_entradas, bool):
        return "El número de entradas debe ser un número entero"
    if isinstance(numero_entradas, str):
        numero_entradas = numero_entradas.strip()
        if not re.match(r"^\d+$", numero_entradas):
            return "El número de entradas debe ser un número entero"
    elif not isinstance(numero_entradas, int):
        return "El número de entradas debe ser un número entero"

    numero_entradas = int(numero_entradas)
    if not 1 <= numero_entradas <= 10:
        return "El número de entradas debe estar entre 1 y 10"

    reserva["numero_entradas"] = numero_entradas
    return None
