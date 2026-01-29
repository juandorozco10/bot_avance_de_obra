from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
import sqlite3
from datetime import date
import subprocess
import os

# ================= CONFIG =================
TOKEN = "8542643255:AAE0GI-5Wvqtj3_Al-I9mcPH_Z-EE8UViKg"
DB = "obra.db"
PYTHON311 = r"C:\Users\user\AppData\Local\Programs\Python\Python311\python.exe"
REPORTE_SCRIPT = "generar_reporte.py"
REPORTE_EXCEL = "reporte_avance.xlsx"
# =========================================

# ---------- BD ----------
def conectar():
    return sqlite3.connect(DB)

# ---------- START ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    teclado = [
        ["✏️ Registrar avance"],
        ["📊 Ver reporte"]
    ]
    await update.message.reply_text(
        "👷 Bot de Avance de Obra\nElige una opción:",
        reply_markup=ReplyKeyboardMarkup(teclado, resize_keyboard=True)
    )

# ---------- MANEJO PRINCIPAL ----------
async def manejar_opciones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text
    estado = context.user_data.get("estado")

    if texto == "✏️ Registrar avance":
        await seleccionar_actividad(update, context)

    elif texto == "📊 Ver reporte":
        await enviar_reporte(update, context)

    elif estado == "actividad":
        await seleccionar_apartamento(update, context)

    elif estado == "apartamento":
        await pedir_cantidad(update, context)

    elif estado == "cantidad":
        await guardar_avance(update, context)

    else:
        await update.message.reply_text("❓ Usa los botones para continuar")

# ---------- ACTIVIDADES ----------
async def seleccionar_actividad(update, context):
    conn = conectar()
    cur = conn.cursor()
    cur.execute("SELECT nombre FROM actividades")
    actividades = [a[0] for a in cur.fetchall()]
    conn.close()

    context.user_data.clear()
    context.user_data["estado"] = "actividad"

    await update.message.reply_text(
        "📋 Selecciona la actividad:",
        reply_markup=ReplyKeyboardMarkup([[a] for a in actividades], resize_keyboard=True)
    )

# ---------- APARTAMENTOS ----------
async def seleccionar_apartamento(update, context):
    context.user_data["actividad"] = update.message.text
    context.user_data["estado"] = "apartamento"

    conn = conectar()
    cur = conn.cursor()
    cur.execute("SELECT codigo FROM apartamentos")
    apartamentos = [a[0] for a in cur.fetchall()]
    conn.close()

    await update.message.reply_text(
        "🏢 Selecciona el apartamento:",
        reply_markup=ReplyKeyboardMarkup([[a] for a in apartamentos], resize_keyboard=True)
    )

# ---------- CANTIDAD ----------
async def pedir_cantidad(update, context):
    context.user_data["apartamento"] = update.message.text
    context.user_data["estado"] = "cantidad"

    await update.message.reply_text(
        "✏️ Ingresa la cantidad ejecutada:",
        reply_markup=ReplyKeyboardRemove()
    )

# ---------- GUARDAR AVANCE ----------
async def guardar_avance(update, context):
    try:
        cantidad = float(update.message.text)

        conn = conectar()
        cur = conn.cursor()

        cur.execute("SELECT id FROM actividades WHERE nombre = ?", (context.user_data["actividad"],))
        actividad_id = cur.fetchone()[0]

        cur.execute("SELECT id FROM apartamentos WHERE codigo = ?", (context.user_data["apartamento"],))
        apartamento_id = cur.fetchone()[0]

        cur.execute("""
            INSERT INTO avances (fecha, actividad_id, apartamento_id, cantidad)
            VALUES (?, ?, ?, ?)
        """, (date.today(), actividad_id, apartamento_id, cantidad))

        conn.commit()
        conn.close()

        context.user_data.clear()

        await update.message.reply_text(
            "✅ Avance registrado correctamente",
            reply_markup=ReplyKeyboardMarkup(
                [["✏️ Registrar avance"], ["📊 Ver reporte"]],
                resize_keyboard=True
            )
        )

    except:
        await update.message.reply_text("❌ Ingresa un número válido")

# ---------- REPORTE ----------
async def enviar_reporte(update, context):
    await update.message.reply_text("📊 Generando reporte, por favor espera...")

    subprocess.run(
        [PYTHON311, REPORTE_SCRIPT],
        capture_output=True
    )

    if os.path.exists(REPORTE_EXCEL):
        await update.message.reply_document(
            document=open(REPORTE_EXCEL, "rb"),
            filename="Reporte_Avance.xlsx"
        )
    else:
        await update.message.reply_text("❌ No se pudo generar el reporte")

# ---------- MAIN ----------
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, manejar_opciones))

    print("🤖 Bot activo – Registro y Reportes OK")
    app.run_polling()

if __name__ == "__main__":
    main()
