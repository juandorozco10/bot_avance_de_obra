import sqlite3
import pandas as pd

conn = sqlite3.connect("obra.db")

query = """
SELECT 
    a.fecha,
    act.nombre AS actividad,
    ap.codigo AS apartamento,
    p.numero AS piso,
    a.cantidad
FROM avances a
JOIN actividades act ON a.actividad_id = act.id
JOIN apartamentos ap ON a.apartamento_id = ap.id
JOIN pisos p ON ap.piso_id = p.id
"""

df = pd.read_sql_query(query, conn)
conn.close()

with pd.ExcelWriter("reporte_obra.xlsx", engine="xlsxwriter") as writer:
    workbook  = writer.book

    # Hoja datos
    df.to_excel(writer, sheet_name="Datos", index=False)

    # --- POR ACTIVIDAD ---
    df_act = df.groupby("actividad")["cantidad"].sum().reset_index()
    df_act.to_excel(writer, sheet_name="Por actividad", index=False)
    worksheet_act = writer.sheets["Por actividad"]

    chart_act = workbook.add_chart({"type": "column"})
    chart_act.add_series({
        "name": "Avance por actividad",
        "categories": ["Por actividad", 1, 0, len(df_act), 0],
        "values":     ["Por actividad", 1, 1, len(df_act), 1],
    })
    worksheet_act.insert_chart("D2", chart_act)

    # --- POR PISO ---
    df_piso = df.groupby("piso")["cantidad"].sum().reset_index()
    df_piso.to_excel(writer, sheet_name="Por piso", index=False)
    worksheet_piso = writer.sheets["Por piso"]

    chart_piso = workbook.add_chart({"type": "column"})
    chart_piso.add_series({
        "name": "Avance por piso",
        "categories": ["Por piso", 1, 0, len(df_piso), 0],
        "values":     ["Por piso", 1, 1, len(df_piso), 1],
    })
    worksheet_piso.insert_chart("D2", chart_piso)

    # --- POR APARTAMENTO ---
    df_ap = df.groupby("apartamento")["cantidad"].sum().reset_index()
    df_ap.to_excel(writer, sheet_name="Por apartamento", index=False)
    worksheet_ap = writer.sheets["Por apartamento"]

    chart_ap = workbook.add_chart({"type": "column"})
    chart_ap.add_series({
        "name": "Avance por apartamento",
        "categories": ["Por apartamento", 1, 0, len(df_ap), 0],
        "values":     ["Por apartamento", 1, 1, len(df_ap), 1],
    })
    worksheet_ap.insert_chart("D2", chart_ap)

print("Excel con gráficos generado correctamente.")
