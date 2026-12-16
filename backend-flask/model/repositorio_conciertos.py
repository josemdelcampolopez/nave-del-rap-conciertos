# Operaciones para crear listar editar y borrar conciertos en base de datos
from . import conexion


def obtener_conciertos():
    # Conectar con la base de datos y obtener los conciertos
    con = conexion.conectar()
    # Usar conexion para sacar los conciertos
    sql = "SELECT * FROM conciertos ORDER BY id DESC"
    con.row_factory = conexion.sqlite3.Row

    cur = con.cursor()
    # En python hay diccionarios -> array donde cada elemento tiene una palabra asociada
    # numeros = [4, 5, 6] -- numeros[0] = 4
    # Diccionario = {"uno" : 2, "otro" : 4}
    cur.execute(sql)
    resultado = cur.fetchall()
    cur.close()
    con.close()
    return resultado


def registrar_concierto(
    artista,
    subgenero,
    recinto,
    ciudad,
    fecha,
    tipo_evento,
    precio_entrada,
    estado,
    notas,
):
    con = conexion.conectar()
    sql = "INSERT INTO conciertos (artista, subgenero, recinto, ciudad, fecha, tipo_evento, precio_entrada, estado, notas) VALUES ( ?, ?, ?, ?, ?, ?, ?, ?, ?)"
    cur = con.cursor()
    cur.execute(
        sql,
        (
            artista,
            subgenero,
            recinto,
            ciudad,
            fecha,
            tipo_evento,
            precio_entrada,
            estado,
            notas,
        ),
    )
    con.commit()
    cur.close()
    con.close()
    return cur.lastrowid  # Devuelve la id generada


def dict_factory(cursor, row):
    return {columna[0]: row[i] for i, columna in enumerate(cursor.description)}


def obtener_conciertos_json():
    con = conexion.conectar()
    sql = "SELECT * FROM conciertos ORDER BY id DESC"
    con.row_factory = dict_factory
    cur = con.cursor()
    cur.execute(sql)
    conciertos = cur.fetchall()
    cur.close()
    con.close()
    return conciertos


def obtener_concierto_id(id: int):
    con = conexion.conectar()
    con.row_factory = conexion.sqlite3.Row

    sql = "SELECT * FROM conciertos WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    concierto = cur.fetchone()

    cur.close()
    con.close()
    return concierto


def actualizar_concierto_id(
    id: int,
    artista,
    subgenero,
    recinto,
    ciudad,
    fecha,
    tipo_evento,
    precio_entrada,
    estado,
    notas,
):
    con = conexion.conectar()
    sql = """
        UPDATE conciertos 
        SET artista = ?, 
            subgenero = ?, 
            recinto = ?, 
            ciudad = ?, 
            fecha = ?, 
            tipo_evento = ?, 
            precio_entrada = ?, 
            estado = ?, 
            notas = ? 
        WHERE id = ?
    """
    cur = con.cursor()
    cur.execute(
        sql,
        (
            artista,
            subgenero,
            recinto,
            ciudad,
            fecha,
            tipo_evento,
            precio_entrada,
            estado,
            notas,
            id,
        ),
    )
    con.commit()
    filas_actualizadas = cur.rowcount
    cur.close()
    con.close()
    return filas_actualizadas


def borrar_concierto_id(id: int):
    con = conexion.conectar()
    sql = "DELETE FROM conciertos WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    con.commit()
    filas_borradas = cur.rowcount
    cur.close()
    con.close()
    return filas_borradas


def registrar_reserva_concierto(id_concierto, reserva):
    con = conexion.conectar()
    sql = """
        INSERT INTO reservas (
            id_concierto, nombre, apellidos, email, telefono, ciudad,
            codigo_postal, numero_entradas, observaciones
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    cur = con.cursor()
    cur.execute(
        sql,
        (
            id_concierto,
            reserva["nombre"],
            reserva["apellidos"],
            reserva["email"],
            reserva["telefono"],
            reserva["ciudad"],
            reserva["codigo_postal"],
            reserva["numero_entradas"],
            reserva["observaciones"],
        ),
    )
    con.commit()
    id_reserva = cur.lastrowid
    cur.close()
    con.close()
    return id_reserva
