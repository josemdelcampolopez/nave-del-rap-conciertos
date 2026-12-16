# Operaciones para crear listar editar y borrar usuarios en base de datos
from . import conexion


def obtener_usuarios():
    # Conectar con la base de datos y obtener los usuarios
    con = conexion.conectar()
    # Usar conexion para sacar los usuarios
    sql = "SELECT * FROM usuarios ORDER BY id DESC"
    con.row_factory = conexion.sqlite3.Row

    cur = con.cursor()
    cur.execute(sql)
    resultado = cur.fetchall()
    cur.close()
    con.close()
    return resultado


def obtener_usuario_id(id: int):
    con = conexion.conectar()
    con.row_factory = conexion.sqlite3.Row

    sql = "SELECT * FROM usuarios WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    usuario = cur.fetchone()

    cur.close()
    con.close()
    return usuario


def registrar_usuario(
    nombre,
    apellidos,
    email,
    password,
    telefono,
    ciudad,
):
    con = conexion.conectar()
    sql = "INSERT INTO usuarios (nombre, apellidos, email, password, telefono, ciudad) VALUES ( ?, ?, ?, ?, ?, ?)"
    cur = con.cursor()
    cur.execute(
        sql,
        (
            nombre,
            apellidos,
            email,
            password,
            telefono,
            ciudad,
        ),
    )
    con.commit()
    cur.close()
    con.close()


def actualizar_usuario_id(
    id,
    nombre,
    apellidos,
    email,
    password,
    telefono,
    ciudad,
):
    con = conexion.conectar()
    sql = """
        UPDATE usuarios
        SET nombre = ?, apellidos = ?, email = ?, password = ?,
            telefono = ?, ciudad = ?
        WHERE id = ?
    """
    cur = con.cursor()
    cur.execute(
        sql,
        (nombre, apellidos, email, password, telefono, ciudad, id),
    )
    con.commit()
    filas_actualizadas = cur.rowcount
    cur.close()
    con.close()
    return filas_actualizadas


def borrar_usuario_id(id: int):
    con = conexion.conectar()
    sql = "DELETE FROM usuarios WHERE id = ?"
    cur = con.cursor()
    cur.execute(sql, (id,))
    con.commit()
    filas_borradas = cur.rowcount
    cur.close()
    con.close()
    return filas_borradas
