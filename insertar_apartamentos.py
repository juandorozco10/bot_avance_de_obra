import sqlite3

conn = sqlite3.connect("obra.db")
cursor = conn.cursor()

# Obtener pisos con su ID
cursor.execute("SELECT id, numero FROM pisos")
pisos = cursor.fetchall()

for piso_id, numero_piso in pisos:
    # Definir apartamentos por piso
    if numero_piso in [1, 2, 3, 4]:
        apartamentos = [f"{numero_piso}01", f"{numero_piso}02"]
    elif numero_piso == 5:
        apartamentos = ["501"]
    elif numero_piso == 6:
        apartamentos = ["601"]
    else:
        apartamentos = []

    for codigo in apartamentos:
        cursor.execute(
            "INSERT INTO apartamentos (piso_id, codigo) VALUES (?, ?)",
            (piso_id, codigo)
        )

conn.commit()
conn.close()

print("Apartamentos insertados correctamente.")
