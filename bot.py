import telebot
from telebot import types
import os
import http.server
import socketserver
import threading

# توکن رباتت رو اینجا بذار
API_TOKEN = '9281003141:AAGLPArOG5GrBPai75DPsXdpKJWZs3x3y0o'
bot = telebot.TeleBot(API_TOKEN)

# یک سرور وب ساده برای اینکه Render فکر کند پورت باز است
class SimpleHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'OK')

def start_web_server():
    port = int(os.environ.get('PORT', 10000))
    with socketserver.TCPServer(("0.0.0.0", port), SimpleHandler) as httpd:
        print(f"Serving at port {port}")
        httpd.serve_forever()

# اجرای سرور وب در یک تریاد مجزا
threading.Thread(target=start_web_server, daemon=True).start()

# تنظیمات مدیریت گروه
GROUP_ID = None  # اگر می‌خواهی فقط در یک گروه خاص کار کند، آیدی عددی آن را اینجا بنویس
BAN_COMMANDS = ['!ban', '!pin', '!mute']

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_home = types.KeyboardButton("🏠 خانه")
    btn_info = types.KeyboardButton("ℹ️ درباره ما")
    markup.row(btn_home, btn_info)
    
    bot.reply_to(message, 
                 "سلام! 👋\nبه ربات من خوش اومدی.\nبرای تست مدیریت گروه، ربات را به گروه اضافه کنید.",
                 reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    # بررسی اینکه آیا پیام در گروه ارسال شده است یا خیر
    if message.chat.type in ['group', 'supergroup']:
        # 1. خوش‌آمدگویی به اعضای جدید
        if message.new_chat_members:
            for new_member in message.new_chat_members:
                welcome_text = f"سلام @{new_member.username} عزیز! 🎉\nبه جمع ما خوش آمدی."
                
                # ارسال پیام خوش‌آمدگویی
                bot.reply_to(message, welcome_text)
                
                # پین کردن پیام خوش‌آمدگویی (فقط اگر ربات دسترسی Admin داشته باشد)
                try:
                    pin_message_id = bot.send_message(message.chat.id, "پیام خوش‌آمدگویی").message_id
                    bot.pin_chat_message(message.chat.id, pin_message_id, disable_notification=True)
                except Exception as e:
                    pass # اگر دسترسی نداشته باشد، نادیده گرفته می‌شود

        # 2. جلوگیری از اسپم (حذف پیام‌های تکراری پشت سر هم)
        # این بخش ساده است: اگر پیام دقیقاً مشابه پیام قبلی بود، حذفش کن
        # (برای پیاده‌سازی کامل نیاز به دیتابیس دارد، اما این نمونه ساده است)
        
        # 3. دستورات مدیریتی (اگر فرستنده ادمین باشد)
        # بررسی نقش کاربر
        member = bot.get_chat_member(message.chat.id, message.from_user.id)
        if member.status in ['administrator', 'creator']:
            if message.text.startswith(BAN_COMMANDS):
                # مثال ساده: اگر دستور !ban ارسال شد، پیام آخر را پاک کن
                # (در نسخه واقعی باید ID پیام مورد نظر را بگیریم)
                bot.delete_message(message.chat.id, message.message_id)

if __name__ == '__main__':
    print("ربات در حال اجراست...")
    bot.polling(none_stop=True)
