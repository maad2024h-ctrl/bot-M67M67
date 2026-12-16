import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import yt_dlp

# ضع التوكن الخاص ببوتك هنا
TOKEN = "YOUR_BOT_TOKEN"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! أرسل لي رابط أي فيديو وسأعطيك رابط تحميل مباشر له مهما كان حجمه.")

@bot.message_handler(func=lambda message: True)
def get_direct_link(message):
    url = message.text.strip()
    
    if not url.startswith(("http://", "https://")):
        bot.reply_to(message, "يرجى إرسال رابط صحيح يبدأ بـ http أو https.")
        return

    wait_msg = bot.reply_to(message, "⏳ جاري استخراج رابط التحميل المباشر...")

    # إعدادات yt-dlp لاستخراج أفضل صيغة جاهزة (فيديو + صوت في ملف واحد)
    ydl_opts = {
        'format': 'best[ext=mp4]/best',
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            direct_url = info.get('url')
            title = info.get('title', 'فيديو')

            if direct_url:
                markup = InlineKeyboardMarkup()
                btn = InlineKeyboardButton(text="📥 اضغط هنا للتحميل المباشر", url=direct_url)
                markup.add(btn)
                
                bot.edit_message_text(
                    chat_id=message.chat.id,
                    message_id=wait_msg.message_id,
                    text=f"✅ **تم تجهيز الرابط بنجاح!**\n\n🎬 **العنوان:** {title}\n\nاضغط على الزر بالأسفل لفتح الفيديو في المتصفح وحفظه في هاتفك:",
                    reply_markup=markup,
                    parse_mode="Markdown"
                )
            else:
                bot.edit_message_text(
                    chat_id=message.chat.id,
                    message_id=wait_msg.message_id,
                    text="❌ تعذر استخراج رابط مباشر لهذا الفيديو."
                )

    except Exception as e:
        bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=wait_msg.message_id,
            text=f"❌ حدث خطأ أثناء معالجة الرابط. تأكد من أن الرابط عام وليس خاصاً."
        )

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()
 
