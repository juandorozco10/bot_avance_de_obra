import sqlite3

conexion = sqlite3.connect("obra.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS actividades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    unidad TEXT NOT NULL,
    meta_total REAL NOT NULL
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pisos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero INTEGER NOT NULL UNIQUE
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS apartamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    piso_id INTEGER NOT NULL,
    codigo TEXT NOT NULL,
    FOREIGN KEY (piso_id) REFERENCES pisos(id)
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    telegram_id INTEGER NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    rol TEXT NOT NULL
);
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS avance_obra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha TEXT NOT NULL,
    hora TEXT NOT NULL,
    actividad_id INTEGER NOT NULL,
    cantidad REAL NOT NULL,
    piso_id INTEGER NOT NULL,
    apartamento_id INTEGER NOT NULL,
    usuario_id INTEGER NOT NULL,
    observaciones TEXT,
    FOREIGN KEY (actividad_id) REFERENCES actividades(id),
    FOREIGN KEY (piso_id) REFERENCES pisos(id),
    FOREIGN KEY (apartamento_id) REFERENCES apartamentos(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);
""")

conexion.commit()
conexion.close()

print("Base de datos y tablas creadas correctamente.")
