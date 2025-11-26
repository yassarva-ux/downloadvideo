import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Ambil API key dari Railway
BOT_TOKEN = os.getenv("8348648369:AAF2hhb9xKC1V3eCn4F_KdMVT1RBYaK-k8M")
RAPID_API_KEY = os.getenv("1473be042emsh6b2a7df8dbd9ea2p1cd36ejsncf6e0db82ccd")

# -----------------------------
# Fungsi Download TikTok
# -----------------------------
def download_tiktok(url):
    api_url = "https://tiktok-video-no-watermark2.p.rapidapi.com/"
    
    headers = {
        "X-RapidAPI-Key": RAPID_API_KEY,
        "X-RapidAPI-Host": "tiktok-video-no-watermark2.p.rapidapi.com"
    }

    params = {"url": url}

    response = requests.get(api_url, headers=headers, params=params)
    return response.json()


# -----------------------------
# Fungsi Download Instagram
# -----------------------------
def download_instagram(url):
    api_url = "https://instagram-downloader-download-instagram-videos-stories.p.rapidapi.com/index"
    
    headers = {
        "X-RapidAPI-Key": RAPID_API_KEY,
        "X-RapidAPI-Host": "instagram-downloader-download-instagram-videos-stories.p.rapidapi.com"
    }

    params = {"url": url}

    response = requests.get(api_url, headers=headers, params=params)
    return response.json()


# -----------------------------
# Start Command
# -----------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Halo! Kirim link TikTok / Instagram nanti aku downloadkan videonya 😎"
    )


# -----------------------------
# Handler pesan teks/link
# -----------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    if "tiktok.com" in url:
        data = download_tiktok(url)
        video_url = data.get("data", {}).get("play")
        if video_url:
            await update.message.reply_video(video_url)
        else:
            await update.message.reply_text("Gagal download TikTok 😢")
        return

    if "instagram.com" in url:
        data = download_instagram(url)
        video_url = data.get("media", [{}])[0].get("download_url")
        if video_url:
            await update.message.reply_video(video_url)
        else:
            await update.message.reply_text("Gagal download Instagram 😢")
        return

    await update.message.reply_text("Kirim link TikTok atau Instagram!")


# -----------------------------
# Main
# -----------------------------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    print("Bot berjalan...")
    app.run_polling()

if __name__ == "__main__":
    main()
