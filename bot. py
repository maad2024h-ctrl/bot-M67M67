import os
import telebot
import yt_dlp

TOKEN = "9098591107:AAFINrVQ70zrSXPl9r5dqe9VkQdJK5qngfk"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! أرسل لي رابط الفيديو وسأقوم بتحميله لك.")

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text.strip()
    if not url.startswith("http"):
        bot.reply_to(message, "الرجاء إرسال رابط صحيح يبدأ بـ http أو https.")
        return

    status_msg = bot.reply_to(message, "جاري معالجة وتحميل الفيديو...")
    filename = f"video_{message.chat.id}.mp4"

    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'outtmpl': filename,
        'noplaylist': True,
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        with open(filename, 'rb') as video:
            bot.send_video(message.chat.id, video, reply_to_message_id=message.message_id)

        bot.delete_message(message.chat.id, status_msg.message_id)
    except Exception as e:
        bot.edit_message_text("فشل تحميل الفيديو. تأكد من أن الرابط عام أو حجمه أقل من 50 ميجابايت.", message.chat.id, status_msg.message_id)
    finally:
        if os.path.exists(filename):
            os.remove(filename)

bot.infinity_polling()
