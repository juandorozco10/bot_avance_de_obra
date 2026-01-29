import sqlite3
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

# Conexión BD
conn = sqlite3.connect("obra.db")
cursor = conn.cursor()

# Consulta resumen
cursor.execute("""
SELECT act.nombre, SUM(a.cantidad)
FROM avances a
JOIN actividades act ON a.actividad_id = act.id
GROUP BY act.nombre
""")
datos = cursor.fetchall()
conn.close()

# Crear PDF
doc = SimpleDocTemplate("informe_obra.pdf", pagesize=A4)
styles = getSampleStyleSheet()
contenido = []

contenido.append(Paragraph("INFORME DE AVANCE DE OBRA", styles["Title"]))
contenido.append(Spacer(1, 12))

contenido.append(Paragraph("Resumen de avance por actividad:", styles["Heading2"]))
contenido.append(Spacer(1, 12))

tabla = Table([["Actividad", "Cantidad ejecutada"]] + datos)
contenido.append(tabla)

doc.build(contenido)

print("PDF generado correctamente: informe_obra.pdf")
