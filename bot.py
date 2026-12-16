import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import requests
import yt_dlp

TOKEN = "9098591107:AAFINrVQ70zrSXPl9r5dqe9VkQdJK5qngfk"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "✅ البوت جاهز! أرسل رابط أي فيديو (يوتيوب، تيك توك، إنستغرام، تويتر).")

def get_via_cobalt(url):
    # محاولة الاستخراج عبر خوادم وسيطة لتجاوز حظر يوتيوب
    instances = [
        "https://api.cobalt.tools/",
        "https://cobalt-api.kwiatekmiki.com/",
        "https://cobalt.api.timelessnesses.me/"
    ]
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    payload = {
        "url": url,
        "videoQuality": "1080",
        "filenameStyle": "basic"
    }
    for api_url in instances:
        try:
            res = requests.post(api_url, json=payload, headers=headers, timeout=12)
            data = res.json()
            if data.get("url"):
                return data.get("url")
        except Exception:
            continue
    return None

@bot.message_handler(func=lambda message: True)
def get_direct_link(message):
    url = message.text.strip()
    if not url.startswith(("http://", "https://")):
        bot.reply_to(message, "يرجى إرسال رابط صحيح.")
        return

    wait_msg = bot.reply_to(message, "⏳ جاري استخراج رابط التحميل المباشر...")

    # المحاولة الأولى: عبر الخوادم الوسيطة (لتجاوز حظر يوتيوب)
    direct_url = get_via_cobalt(url)
    title = "فيديو جاهز للتحميل"

    # المحاولة الثانية: عبر yt-dlp للمواقع الأخرى
    if not direct_url:
        try:
            ydl_opts = {'format': 'best[ext=mp4]/best', 'quiet': True}
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                direct_url = info.get('url')
                title = info.get('title', title)
        except Exception:
            pass

    if direct_url:
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton(text="📥 اضغط هنا للتحميل المباشر", url=direct_url))
        bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=wait_msg.message_id,
            text=f"✅ **تم تجهيز الرابط بنجاح!**\n\n🎬 {title}\n\nاضغط على الزر بالأسفل لفتح الفيديو وحفظه في هاتفك:",
            reply_markup=markup,
            parse_mode="Markdown"
        )
    else:
        bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=wait_msg.message_id,
            text="❌ تعذر استخراج الرابط حالياً. جرب رابطاً آخر أو أعد المحاولة بعد قليل."
        )

if __name__ == "__main__":
    bot.infinity_polling()
