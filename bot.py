import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import yt_dlp

TOKEN = "9098591107:AAFINrVQ70zrSXPl9r5dqe9VkQdJK5qngfk"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "✅ البوت جاهز! أرسل رابط أي فيديو وسأعطيك رابط تحميل مباشر له.")

@bot.message_handler(func=lambda message: True)
def get_direct_link(message):
    url = message.text.strip()
    if not url.startswith(("http://", "https://")):
        bot.reply_to(message, "يرجى إرسال رابط صحيح.")
        return

    wait_msg = bot.reply_to(message, "⏳ جاري استخراج رابط التحميل المباشر...")

    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'quiet': True,
        'no_warnings': True,
    }

    # استخدام ملف الكوكيز إذا كان موجوداً لتجاوز حظر يوتيوب
    if os.path.exists('cookies.txt'):
        ydl_opts['cookiefile'] = 'cookies.txt'

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            direct_url = info.get('url')
            title = info.get('title', 'فيديو')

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
                bot.edit_message_text(message.chat.id, wait_msg.message_id, "❌ تعذر العثور على رابط مباشر.")

    except Exception as e:
        bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=wait_msg.message_id,
            text=f"❌ السبب التقني:\n{str(e)[:200]}"
        )

if __name__ == "__main__":
    bot.infinity_polling()
