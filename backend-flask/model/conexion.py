# Traer los modulos de sqlite (Como el h2 de hibernate - java)
import sqlite3
import os
from datetime import date, timedelta

DB_PATH = os.path.join(os.path.dirname(__file__), "conciertos.db")


def conectar():
    con = sqlite3.connect(DB_PATH)
    iniciar_bd(con)
    return con


def fecha_relativa(dias, hora):
    return f"{date.today() + timedelta(days=dias)} {hora}"


def iniciar_bd(con):
    # crear las tablas de la aplicacion si no existen
    cursor = con.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS conciertos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        artista TEXT NOT NULL,
        subgenero TEXT NOT NULL DEFAULT 'Rap',
        recinto TEXT NOT NULL,
        ciudad TEXT NOT NULL,
        fecha TEXT NOT NULL,          -- Formato recomendado: 'YYYY-MM-DD HH:MM'
        tipo_evento TEXT NOT NULL DEFAULT 'Concierto',
        precio_entrada REAL,
        estado TEXT DEFAULT 'Programado', -- Ej: 'Programado', 'Agotado', 'Cancelado'
        notas TEXT
    );
    """)

    cursor.execute("SELECT COUNT(*) FROM conciertos")
    conciertos_nuevos = cursor.fetchone()[0] == 0
    if conciertos_nuevos:
        cursor.executemany(
            """
            INSERT INTO conciertos (
                artista, subgenero, recinto, ciudad, fecha,
                tipo_evento, precio_entrada, estado, notas
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            [
                (
                    "Nathy Peluso",
                    "Rap",
                    "Movistar Arena",
                    "Madrid",
                    fecha_relativa(-210, "21:00"),
                    "Concierto",
                    42.50,
                    "Programado",
                    "Gira de primavera",
                ),
                (
                    "C. Tangana",
                    "Rap",
                    "Palau Sant Jordi",
                    "Barcelona",
                    fecha_relativa(-150, "20:30"),
                    "Concierto",
                    55.00,
                    "Programado",
                    "Apertura de puertas a las 19:00",
                ),
                (
                    "Duki",
                    "Trap",
                    "WiZink Center",
                    "Madrid",
                    fecha_relativa(-95, "21:00"),
                    "Concierto",
                    48.00,
                    "Programado",
                    "Entrada general",
                ),
                (
                    "Kase.O",
                    "Rap",
                    "Sala Santana 27",
                    "Bilbao",
                    fecha_relativa(-40, "20:00"),
                    "Concierto",
                    32.00,
                    "Programado",
                    "Aforo limitado",
                ),
                (
                    "Bad Gyal",
                    "Reggaeton",
                    "Auditorio Marina Sur",
                    "Valencia",
                    fecha_relativa(18, "22:00"),
                    "Festival",
                    60.00,
                    "Agotado",
                    "Incluye artistas invitados",
                ),
                (
                    "Rels B",
                    "Hip Hop",
                    "Cartuja Center",
                    "Sevilla",
                    fecha_relativa(34, "21:30"),
                    "Concierto",
                    39.90,
                    "Programado",
                    "",
                ),
                (
                    "Ptazeta",
                    "Trap",
                    "Sala Apolo",
                    "Barcelona",
                    fecha_relativa(52, "21:00"),
                    "Concierto",
                    28.00,
                    "Cancelado",
                    "",
                ),
                (
                    "Dellafuente",
                    "Flamenco urbano",
                    "Plaza de Toros",
                    "Granada",
                    fecha_relativa(75, "21:00"),
                    "Concierto",
                    45.00,
                    "Programado",
                    "",
                ),
                (
                    "SFDK",
                    "Rap",
                    "Fibes",
                    "Sevilla",
                    fecha_relativa(110, "20:00"),
                    "Concierto",
                    30.00,
                    "Programado",
                    "",
                ),
                (
                    "Natos y Waor",
                    "Rap",
                    "Movistar Arena",
                    "Madrid",
                    fecha_relativa(-12, "21:00"),
                    "Concierto",
                    36.00,
                    "Cancelado",
                    "Devolución de entradas en el punto de venta",
                ),
                (
                    "Quevedo",
                    "Urbano",
                    "Gran Canaria Arena",
                    "Las Palmas",
                    fecha_relativa(140, "21:30"),
                    "Concierto",
                    49.90,
                    "Agotado",
                    "Entradas agotadas en 48 horas",
                ),
                (
                    "Morad",
                    "Drill",
                    "Sala Razzmatazz",
                    "Barcelona",
                    fecha_relativa(165, "20:30"),
                    "Concierto",
                    34.50,
                    "Cancelado",
                    "Cancelado por motivos de producción",
                ),
            ],
        )
        con.commit()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reservas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_concierto INTEGER NOT NULL,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        email TEXT NOT NULL,
        telefono TEXT NOT NULL,
        ciudad TEXT NOT NULL,
        codigo_postal TEXT NOT NULL,
        numero_entradas INTEGER NOT NULL,
        observaciones TEXT NOT NULL,
        FOREIGN KEY (id_concierto) REFERENCES conciertos (id)
    );
    """)

    cursor.execute("SELECT COUNT(*) FROM reservas")
    if conciertos_nuevos and cursor.fetchone()[0] == 0:
        cursor.executemany(
            """
            INSERT INTO reservas (
                id_concierto, nombre, apellidos, email, telefono,
                ciudad, codigo_postal, numero_entradas, observaciones
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            [
                (1, "Alba", "Moreno Torres", "alba.moreno@example.com", "611223344", "Madrid", "28012", 2, ""),
                (1, "Sergio", "Navarro Vega", "sergio.navarro@example.com", "622334455", "Toledo", "45001", 4, "Vamos en grupo"),
                (2, "Irene", "Castro Molina", "irene.castro@example.com", "633445566", "Barcelona", "08025", 2, ""),
                (3, "Daniel", "Ortega Ramos", "daniel.ortega@example.com", "644556677", "Alcorcón", "28921", 1, ""),
                (4, "Carmen", "Iglesias Soto", "carmen.iglesias@example.com", "655667788", "Bilbao", "48005", 3, "Acceso para silla de ruedas"),
                (5, "Hugo", "Delgado Cano", "hugo.delgado@example.com", "666778899", "Valencia", "46021", 2, ""),
                (5, "Nerea", "Vidal Prieto", "nerea.vidal@example.com", "677889900", "Castellón", "12001", 5, ""),
                (6, "Adrián", "Gallego León", "adrian.gallego@example.com", "688990011", "Sevilla", "41010", 2, ""),
                (6, "Paula", "Herrera Campos", "paula.herrera@example.com", "699001122", "Cádiz", "11004", 1, "Recojo en taquilla"),
                (8, "Álvaro", "Marín Fuentes", "alvaro.marin@example.com", "610112233", "Granada", "18009", 3, ""),
                (9, "Sara", "Cabrera Nieto", "sara.cabrera@example.com", "620223344", "Córdoba", "14003", 2, ""),
                (11, "Mario", "Santana Peña", "mario.santana@example.com", "630334455", "Telde", "35200", 4, "Regalo de cumpleaños"),
            ],
        )
        con.commit()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        email TEXT NOT NULL,
        password TEXT NOT NULL,
        telefono TEXT,
        ciudad TEXT NOT NULL
    );
    """)

    cursor.execute("SELECT COUNT(*) FROM usuarios")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            """
            INSERT INTO usuarios (
                nombre, apellidos, email, password, telefono, ciudad
            ) VALUES (?, ?, ?, ?, ?, ?)
        """,
            [
                (
                    "Lucía",
                    "García Pérez",
                    "lucia.garcia@correo.com",
                    "lucia1234",
                    "612345678",
                    "Madrid",
                ),
                (
                    "Javier",
                    "Martín López",
                    "javier.martin@correo.com",
                    "javier1234",
                    "623456789",
                    "Barcelona",
                ),
                (
                    "Marta",
                    "Sánchez Ruiz",
                    "marta.sanchez@correo.com",
                    "marta1234",
                    "634567890",
                    "Sevilla",
                ),
                (
                    "Pablo",
                    "Fernández Gil",
                    "pablo.fernandez@correo.com",
                    "pablo1234",
                    "645678901",
                    "Valencia",
                ),
                (
                    "Elena",
                    "Romero Díaz",
                    "elena.romero@correo.com",
                    "elena1234",
                    "",
                    "Bilbao",
                ),
            ],
        )
        con.commit()
