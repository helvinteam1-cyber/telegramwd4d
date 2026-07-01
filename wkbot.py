import logging
import os
import pytz
import re
from datetime import time
from threading import Thread
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackContext

# === CONFIG FLASK (WEB SERVER MINI) ===
app = Flask('')

@app.route('/')
def home():
    return "Bot is Alive! Server berjalan lancar."

def run_web_server():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))

# === CONFIG LOGGING ===
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- KONSTANTA ---
TOKEN = os.environ.get('BOT_TOKEN', '8994421826:AAFoNDH5hjMHi_U0_Rx2Z2_w7k3Gm3SWkVg')
CHANNEL_USERNAME = '@clarawkd'
TIMEZONE = pytz.timezone('Asia/Jakarta')

# ================== DAFTAR POST OTOMATIS HARIAN ==================
POSTS = [
    {
        "time": "12:50",
        "photo": "https://t.me/clarawkd/47313",
        "caption": "\nEVENT GAJIAN BULANAN – CUAN TERUS TANPA HENTI! 🔥\n...",
        "keyboard": [
            [InlineKeyboardButton("➡️WHATSAPP CLARA 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("➡️AWHATSAPP CLARA 2", url="https://vict.ink/OFFICIALCLARA2")],
        ]
    },
    {
        "time": "14:50",
        "photo": "https://t.me/clarawkd/47315",
        "caption": "\n🎉 LUCKY SPIN WARKOP4D! 🎉\n...",
        "keyboard": [
            [InlineKeyboardButton("📲 WHATSAPP CLARA", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 WHATSAPP CLARA", url="https://vict.ink/OFFICIALCLARA2")],
            [InlineKeyboardButton("⏩ Link Spin", url="https://vict.ink/spin-warkop4d")],
            [InlineKeyboardButton("⏩ Link Login", url="https://mbob.in/warkop4d")]
        ]
    },
    {
        "time": "15:50",
        "photo": "https://t.me/clarawkd/47316",
        "caption": "\n🔥 Akses WARKOP4D Lebih Mudah & Aman dengan Izincari! 🔥\n...",
        "keyboard": [
            [InlineKeyboardButton("➡️LINK IZIN CARI", url="https://izincari.com")]
        ]
    },
    {
        "time": "16:50",
        "photo": "https://t.me/clarawkd/47317",
        "caption": "\n📢 BONUS DEPOSIT PULSA TANPA POTONGAN\n...",
        "keyboard": [
            [InlineKeyboardButton("📲 Admin Clara 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 Admin Clara 2", url="https://vict.ink/OFFICIALCLARA2")],
            [InlineKeyboardButton("✔️ Link Login WARKOP4D", url="https://mbob.in/warkop4d")],
            [InlineKeyboardButton("➡️LINK ALT 1", url="https://mbob.in/warkop4d-alternatif1")],
            [InlineKeyboardButton("➡️LINK ALT 2", url="https://mbob.in/warkop4d-alternatif2")]
        ]
    },
    {
        "time": "18:50",
        "photo": "https://t.me/clarawkd/47288",
        "caption": "\n🎉NIKMATI BONUS PANEN CUAN BARENG WARKOP4D 🎉\n...",
        "keyboard": [
            [InlineKeyboardButton("📲 Admin Clara 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 Admin Clara 2", url="https://vict.ink/OFFICIALCLARA2")]
        ]
    },
    {
        "time": "20:50",
        "photo": "https://t.me/clarawkd/47296",
        "caption": "\nSAJAK TEMAN DAPAT FREE BET 🥳\n...",
        "keyboard": [
            [InlineKeyboardButton("📲 Admin Clara 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 Admin Clara 2", url="https://vict.ink/OFFICIALCLARA2")]
        ]
    },
    {
        "time": "21:50",
        "photo": "https://t.me/clarawkd/47292",
        "caption": "\n🎰 CUMA DI WARKOP4D MODAL KECIL MUDAH DAPAT SCATTER HITAM...\n...",
        "keyboard": [
            [InlineKeyboardButton("📲 Admin Clara 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 Admin Clara 2", url="https://vict.ink/OFFICIALCLARA2")],
            [InlineKeyboardButton("✔️ Link Login WARKOP4D", url="https://mbob.in/warkop4d")],
            [InlineKeyboardButton("➡️LINK ALT 1", url="https://mbob.in/warkop4d-alternatif1")],
            [InlineKeyboardButton("➡️LINK ALT 2", url="https://mbob.in/warkop4d-alternatif2")]
        ]
    },
    {
        "time": "22:50",
        "photo": "https://t.me/clarawkd/47293",
        "caption": "\n🎁 LIST PROMO WARKOP4D (BISA DICLAIM SETIAP HARI) 🔥\n...",
        "keyboard": [
            [InlineKeyboardButton("📲 Admin Clara 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 Admin Clara 2", url="https://vict.ink/OFFICIALCLARA2")]
        ]
    },
    {
        "time": "01:00",
        "photo": "https://t.me/clarawkd/47295",
        "caption": "\n🔥PROMO PAKET MALAM WARKOP4D🔥\n...",
        "keyboard": [
            [InlineKeyboardButton("➡️LINK LIVE CHAT 24 JAM", url="https://vict.ink/livechatwarkop4d")]
        ]
    }
]

# ================== FUNGSI KIRIM POST DARI JOB QUEUE ==================
async def send_post(context: CallbackContext):
    post_data = context.job.data
    try:
        keyboard = InlineKeyboardMarkup(post_data["keyboard"])
        await context.bot.send_photo(
            chat_id=CHANNEL_USERNAME,
            photo=post_data["photo"],
            caption=post_data["caption"],
            reply_markup=keyboard
        )
        logger.info(f"Post terkirim (jadwal): {post_data['time']}")
    except Exception as e:
        logger.error(f"Error kirim post jadwal: {e}")

# ================== JADWALKAN POST SETIAP HARI ==================
def schedule_posts_daily(application: Application):
    job_queue = application.job_queue
    for post in POSTS:
        hour, minute = map(int, post["time"].split(":"))
        post_time = time(hour=hour, minute=minute, tzinfo=TIMEZONE)
        job_queue.run_daily(
            callback=send_post,
            time=post_time,
            data=post,
            name=f"Post_{post['time']}",
            job_kwargs={"misfire_grace_time": 60}
        )
        logger.info(f"Job harian diset untuk {post['time']} WIB")

# ================== /CREATE_POST MANUAL ==================
async def create_post(update: Update, context: CallbackContext):
    text = update.message.text
    if text.startswith('/create_post'):
        text = text[len('/create_post'):].strip()

    m = re.match(r'(\S+)\s+([\s\S]+)', text)
    if not m:
        await update.message.reply_text("Format salah. Gunakan: /create_post <LINK> <CAPTION>")
        return

    media_url = m.group(1)
    caption_text = m.group(2)

    keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("📲 Admin Clara 1", url="https://vict.ink/OFFICIALCLARA1")],
            [InlineKeyboardButton("📲 Admin Clara 2", url="https://vict.ink/OFFICIALCLARA2")],
            [InlineKeyboardButton("✔️ Link Login WARKOP4D", url="https://mbob.in/warkop4d")],
            [InlineKeyboardButton("➡️LINK ALT 1", url="https://mbob.in/warkop4d-alternatif1")],
            [InlineKeyboardButton("➡️LINK ALT 2", url="https://mbob.in/warkop4d-alternatif2")]
    ])

    try:
        if media_url.endswith(('.mp4', '.mkv', '.avi', '.mov')):
            await context.bot.send_video(chat_id=CHANNEL_USERNAME, video=media_url, caption=caption_text, reply_markup=keyboard)
        else:
            await context.bot.send_photo(chat_id=CHANNEL_USERNAME, photo=media_url, caption=caption_text, reply_markup=keyboard)
        await update.message.reply_text("✅ Post manual berhasil.")
    except Exception as e:
        await update.message.reply_text(f"❌ Gagal: {e}")

async def start(update: Update, context: CallbackContext):
    await update.message.reply_text("Bot aktif dan terjadwal!")

# ================== MAIN RUNNER ==================
def main():
    server_thread = Thread(target=run_web_server)
    server_thread.daemon = True
    server_thread.start()
    logger.info("Web server mini berhasil dijalankan.")

    application = Application.builder().token(TOKEN).build()
    schedule_posts_daily(application)
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("create_post", create_post))

    logger.info("Bot Telegram dimulai...")
    application.run_polling()

if __name__ == "__main__":
    main()