import sqlite3

conn = sqlite3.connect("obra.db")
cursor = conn.cursor()

actividades = [
    ("Excavación", "m3", 300),
    ("Cimentación", "m3", 180),
    ("Estructura en concreto", "m3", 420),
    ("Muros estructurales", "m2", 600),
    ("Placa entrepiso", "m2", 1000),
    ("Escaleras", "und", 10),
    ("Mampostería", "m2", 1000),
    ("Revoque / Pañete", "m2", 900),
    ("Pintura interior", "m2", 850),
    ("Pintura exterior", "m2", 150),
    ("Cableado eléctrico", "und", 60),
    ("Aparatos eléctricos", "und", 40),
    ("Instalaciones hidráulicas", "m2", 1000),
    ("Instalaciones sanitarias", "m2", 400),
    ("Red de gas", "m2", 30),
    ("Puertas", "und", 80),
    ("Ventanas", "und", 120),
    ("Pisos cerámicos", "m2", 500),
    ("Pisos zonas comunes", "m2", 350),
    ("Cielo raso", "m2", 380),
    ("Carpintería en madera", "und", 10),
    ("Cocina integral", "und", 10),
    ("Baños (aparatos sanitarios)", "und", 10),
    ("Impermeabilización", "m2", 80),
    ("Fachada", "m2", 400),
    ("Aseo final", "m2", 1000)
]

for nombre, unidad, meta in actividades:
    cursor.execute(
        "INSERT INTO actividades (nombre, unidad, meta_total) VALUES (?, ?, ?)",
        (nombre, unidad, meta)
    )

conn.commit()
conn.close()

print("Actividades insertadas correctamente.")
