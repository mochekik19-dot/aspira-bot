from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8713767485:AAHZhitwjYVcvC874OEbpSLfh5skbPTLjiA"
ADMIN_ID = 1526458330

# ━━━━━━━━━━━━━━━ START ━━━━━━━━━━━━━━━
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"""✨━━━━━━━━━━━━━━━━━━✨
🌟 ASPIRA MAHASISWA 🌟
✨━━━━━━━━━━━━━━━━━━✨

👋 Halo, Selamat datang!

📢 ASPIRA (Aspirasi Mahasiswa Bersama)
adalah ruang aman untuk menyampaikan:

💬 Kritik
💡 Saran
📌 Aspirasi
🏫 Masalah kampus

🔒 ANONIM TERJAMIN

✨ MENU:
/info → Tentang ASPIRA
/cara → Cara penggunaan
/lapor → Kirim aspirasi

✨━━━━━━━━━━━━━━━━━━✨
Silakan mulai sekarang 🙌"""
    )

# ━━━━━━━━━━━━━━━ INFO ━━━━━━━━━━━━━━━
async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"""📌 ASPIRA MAHASISWA

ASPIRA adalah platform aspirasi digital
yang dikelola oleh Kementerian Adkesma BEM FISIP.

🎯 Tujuan:
- Menampung aspirasi mahasiswa
- Menyampaikan kritik & saran
- Menjadi jembatan mahasiswa & kampus

🔒 Bisa anonim"""
    )

# ━━━━━━━━━━━━━━━ CARA ━━━━━━━━━━━━━━━
async def cara(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"""📖 CARA PAKAI ASPIRA

1️⃣ Klik /start
2️⃣ Pilih menu
3️⃣ Atau langsung kirim pesan
4️⃣ Admin akan membaca & menindaklanjuti

💡 Tips:
- Gunakan bahasa sopan
- Jelaskan masalah dengan jelas
- Bisa anonim"""
    )

# ━━━━━━━━━━━━━━━ LAPOR ━━━━━━━━━━━━━━━
async def lapor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
"""📮 FORM ASPIRASI

Kirim dengan format:

👤 Nama (opsional)
🧾 NIM (opsional)
🏫 Jurusan (opsional)
📌 Isi Aspirasi

Contoh:
🏫 Administrasi Publik
📌 Fasilitas kampus perlu diperbaiki

🔒 Bisa anonim"""
    )

# ━━━━━━━━━━━━━━━ PESAN USER → ADMIN ━━━━━━━━━━━━━━━
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    pesan = f"""
📩 ASPIRASI BARU

👤 Nama: {user.first_name}
🧾 Username: @{user.username}

📝 Isi:
{text}
"""

    await context.bot.send_message(chat_id=ADMIN_ID, text=pesan)
    await update.message.reply_text("✅ Aspirasi kamu sudah terkirim!")

# ━━━━━━━━━━━━━━━ SETUP BOT ━━━━━━━━━━━━━━━
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("info", info))
app.add_handler(CommandHandler("cara", cara))
app.add_handler(CommandHandler("lapor", lapor))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("🚀 ASPIRA BOT JALAN...")
app.run_polling()
