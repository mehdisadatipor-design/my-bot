import telebot
from telebot import types
import os

# توکن رباتت رو اینجا بذار
API_TOKEN = '9281003141:AAGLPArOG5GrBPai75DPsXdpKJWZs3x3y0o'
bot = telebot.TeleBot(API_TOKEN)

# آدرس وب‌سرویس برای وب‌هورک (اگر روی لوکال تست می‌کنی، این بخش ساده‌تره)
# اما برای همیشه فعال بودن، ما نیاز داریم که این اسکریپت همیشه اجرا بشه.

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_home = types.KeyboardButton("🏠 خانه")
    btn_info = types.KeyboardButton("ℹ️ درباره ما")
    markup.row(btn_home, btn_info)
    
    bot.reply_to(message, 
                 "سلام! 👋\nبه ربات من خوش اومدی.\nچه کمکی می‌تونم بکنم؟",
                 reply_markup=markup)

@bot.message_handler(func=lambda m: True) # هر متنی که فرستاده بشه
def echo_all(message):
    if message.text == "🏠 خانه":
        bot.reply_to(message, "به صفحه اصلی خوش آمدید.")
    elif message.text == "ℹ️ درباره ما":
        bot.reply_to(message, "این یک ربات نمونه است که همیشه آنلاین است!")
    else:
        bot.reply_to(message, f"پیام شما: {message.text}")

if __name__ == '__main__':
    print("ربات در حال اجراست...")
    # اگر می‌خواهی روی سرور واقعی بری، خط زیر را با set_webhook جایگزین کن.
    # فعلاً برای تست لوکال از polling استفاده می‌کنیم تا مطمئن شوی کار می‌کند:
    bot.polling(none_stop=True)