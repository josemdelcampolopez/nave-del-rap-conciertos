# Operaciones para listar las reservas de conciertos
from . import conexion


def obtener_reservas(id_concierto=None):
    con = conexion.conectar()
    con.row_factory = conexion.sqlite3.Row

    sql = """
        SELECT reservas.*, conciertos.artista, conciertos.recinto,
               conciertos.ciudad AS ciudad_concierto,
               strftime('%d/%m/%Y', conciertos.fecha) AS fecha_concierto
        FROM reservas
        LEFT JOIN conciertos ON reservas.id_concierto = conciertos.id
    """
    cur = con.cursor()
    if id_concierto is not None:
        sql += " WHERE reservas.id_concierto = ?"
        cur.execute(sql + " ORDER BY reservas.id DESC", (id_concierto,))
    else:
        cur.execute(sql + " ORDER BY reservas.id DESC")
    resultado = cur.fetchall()
    cur.close()
    con.close()
    return resultado


def obtener_reserva_id(id: int):
    con = conexion.conectar()
    con.row_factory = conexion.sqlite3.Row

    sql = "SELECT * FROM reservas WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    reserva = cur.fetchone()

    cur.close()
    con.close()
    return reserva


def actualizar_reserva_id(id, id_concierto, reserva):
    con = conexion.conectar()
    sql = """
        UPDATE reservas
        SET id_concierto = ?, nombre = ?, apellidos = ?, email = ?,
            telefono = ?, ciudad = ?, codigo_postal = ?,
            numero_entradas = ?, observaciones = ?
        WHERE id = ?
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
            id,
        ),
    )
    con.commit()
    filas_actualizadas = cur.rowcount
    cur.close()
    con.close()
    return filas_actualizadas


def borrar_reserva_id(id: int):
    con = conexion.conectar()
    sql = "DELETE FROM reservas WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    con.commit()
    filas_borradas = cur.rowcount
    cur.close()
    con.close()
    return filas_borradas
