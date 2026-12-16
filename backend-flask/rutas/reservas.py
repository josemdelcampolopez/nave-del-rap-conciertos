from io import BytesIO
from zipfile import ZIP_DEFLATED, ZipFile
from xml.sax.saxutils import escape

from flask import Blueprint, redirect, render_template, request, send_file

import model.repositorio_conciertos as repositorio_conciertos
import model.repositorio_reservas as repositorio_reservas
from model.validaciones import validar_reserva

reservas_bp = Blueprint("reservas", __name__)


@reservas_bp.route("/listar-reservas")
def listar_reservas():
    id_concierto = request.args.get("id_concierto", type=int)
    conciertos = repositorio_conciertos.obtener_conciertos()
    if id_concierto is not None and not any(
        concierto["id"] == id_concierto for concierto in conciertos
    ):
        return "Concierto no encontrado", 404

    reservas = repositorio_reservas.obtener_reservas(id_concierto)
    return render_template(
        "reservas.html",
        data=reservas,
        conciertos=conciertos,
        id_concierto=id_concierto,
    )


@reservas_bp.route("/exportar-reservas")
def exportar_reservas():
    id_concierto = request.args.get("id_concierto", type=int)
    concierto = repositorio_conciertos.obtener_concierto_id(id_concierto)
    if concierto is None:
        return "Concierto no encontrado", 404

    reservas = repositorio_reservas.obtener_reservas(id_concierto)
    filas = [
        [
            "Reserva",
            "Artista",
            "Recinto",
            "Ciudad del concierto",
            "Fecha",
            "Nombre",
            "Apellidos",
            "Email",
            "Teléfono",
            "Ciudad",
            "Código postal",
            "Entradas",
            "Observaciones",
        ]
    ]
    for reserva in reservas:
        filas.append(
            [
                reserva["id"],
                reserva["artista"] or "",
                reserva["recinto"] or "",
                reserva["ciudad_concierto"] or "",
                reserva["fecha_concierto"] or "",
                reserva["nombre"],
                reserva["apellidos"],
                reserva["email"],
                reserva["telefono"],
                reserva["ciudad"],
                reserva["codigo_postal"],
                reserva["numero_entradas"],
                reserva["observaciones"],
            ]
        )

    filas_xml = []
    for numero_fila, fila in enumerate(filas, start=1):
        celdas_xml = []
        for numero_columna, valor in enumerate(fila):
            referencia = f"{chr(65 + numero_columna)}{numero_fila}"
            if isinstance(valor, int):
                celdas_xml.append(f'<c r="{referencia}"><v>{valor}</v></c>')
            else:
                texto = escape(str(valor)).replace("\n", "&#10;")
                celdas_xml.append(
                    f'<c r="{referencia}" t="inlineStr"><is><t xml:space="preserve">'
                    f"{texto}</t></is></c>"
                )
        filas_xml.append(f"<row r=\"{numero_fila}\">{''.join(celdas_xml)}</row>")

    hoja = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f"<sheetData>{''.join(filas_xml)}</sheetData></worksheet>"
    )
    archivo = BytesIO()
    with ZipFile(archivo, "w", ZIP_DEFLATED) as excel:
        excel.writestr(
            "[Content_Types].xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
            '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            "</Types>",
        )
        excel.writestr(
            "_rels/.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
            "</Relationships>",
        )
        excel.writestr(
            "xl/workbook.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<sheets><sheet name="Reservas" sheetId="1" r:id="rId1"/></sheets></workbook>',
        )
        excel.writestr(
            "xl/_rels/workbook.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
            "</Relationships>",
        )
        excel.writestr("xl/worksheets/sheet1.xml", hoja)

    archivo.seek(0)
    return send_file(
        archivo,
        as_attachment=True,
        download_name=f"reservas-concierto-{id_concierto}.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


@reservas_bp.route("/editar-reserva/<int:id>")
def editar_reserva(id):
    reserva = repositorio_reservas.obtener_reserva_id(id)
    if reserva is None:
        return "Reserva no encontrada", 404

    conciertos = repositorio_conciertos.obtener_conciertos()
    return render_template(
        "editar-reserva.html", reserva=reserva, conciertos=conciertos
    )


@reservas_bp.route("/actualizar-reserva-id/<int:id>", methods=["POST"])
def actualizar_reserva(id):
    reserva_actual = repositorio_reservas.obtener_reserva_id(id)
    if reserva_actual is None:
        return "Reserva no encontrada", 404

    reserva = {
        "nombre": request.form.get("nombre", ""),
        "apellidos": request.form.get("apellidos", ""),
        "email": request.form.get("email", ""),
        "telefono": request.form.get("telefono", ""),
        "ciudad": request.form.get("ciudad", ""),
        "codigo_postal": request.form.get("codigo_postal", ""),
        "numero_entradas": request.form.get("numero_entradas", ""),
        "observaciones": request.form.get("observaciones", ""),
    }
    id_concierto = request.form.get("id_concierto", "")

    error = validar_reserva(reserva)
    try:
        id_concierto = int(id_concierto)
    except (TypeError, ValueError):
        error = error or "Debes seleccionar un concierto válido"

    if not error:
        concierto = repositorio_conciertos.obtener_concierto_id(id_concierto)
        if concierto is None:
            error = "El concierto seleccionado no existe"

    if error:
        reserva_formulario = dict(reserva)
        reserva_formulario["id"] = id
        reserva_formulario["id_concierto"] = request.form.get("id_concierto", "")
        conciertos = repositorio_conciertos.obtener_conciertos()
        return render_template(
            "editar-reserva.html",
            reserva=reserva_formulario,
            conciertos=conciertos,
            error=error,
        )

    actualizado = repositorio_reservas.actualizar_reserva_id(id, id_concierto, reserva)
    if not actualizado:
        return "Reserva no encontrada", 404

    return redirect("/listar-reservas")


@reservas_bp.route("/borrar-reserva/<int:id>", methods=["POST"])
def borrar_reserva(id):
    borrado = repositorio_reservas.borrar_reserva_id(id)
    if not borrado:
        return "Reserva no encontrada", 404

    return redirect("/listar-reservas")
