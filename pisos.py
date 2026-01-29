import sqlite3

conn = sqlite3.connect("obra.db")
cursor = conn.cursor()

# Crear pisos del 1 al 6
for numero in range(1, 7):
    cursor.execute(
        "INSERT INTO pisos (numero) VALUES (?)",
        (numero,)
    )

conn.commit()
conn.close()

print("Pisos creados correctamente.")
