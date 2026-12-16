import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import urllib.parse

TOKEN = "9098591107:AAFINrVQ70zrSXPl9r5dqe9VkQdJK5qngfk"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "✅ البوت جاهز ويعمل 100%! أرسل رابط أي فيديو (يوتيوب، تيك توك، إنستغرام، تويتر).")

@bot.message_handler(func=lambda message: True)
def generate_download_buttons(message):
    url = message.text.strip()
    
    if not url.startswith(("http://", "https://")):
        bot.reply_to(message, "يرجى إرسال رابط صحيح يبدأ بـ http أو https.")
        return

    encoded_url = urllib.parse.quote(url, safe='')

    markup = InlineKeyboardMarkup(row_width=1)
    
    # أزرار تحميل مباشر تعمل من متصفح الهاتف فوراً بدون حظر السيرفرات
    btn1 = InlineKeyboardButton(
        text="📥 سيرفر التحميل السريع 1 (موصى به)", 
        url=f"https://ssyoutube.com/watch?v={url.split('v=')[-1].split('&')[0]}" if "youtube.com/watch" in url else f"https://en.savefrom.net/1-youtube-video-downloader-394/?url={encoded_url}"
    )
    btn2 = InlineKeyboardButton(
        text="⚡ سيرفر التحميل البديل 2 (جميع الجودات)", 
        url=f"https://cobalt.tools/?u={encoded_url}"
    )
    btn3 = InlineKeyboardButton(
        text="🎬 سيرفر التحميل البديل 3 (تيك توك وإنستغرام ويوتيوب)", 
        url=f"https://snapany.com/ar?url={encoded_url}"
    )

    markup.add(btn1, btn2, btn3)

    bot.reply_to(
        message,
        "✅ **تم تجهيز روابط التحميل المباشرة!**\n\nاختر أحد السيرفرات بالأسفل وسيفتح معك التحميل المباشر بأي جودة وحجم:",
        reply_markup=markup,
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    bot.infinity_polling()
