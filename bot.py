import telebot
from telebot import types
import os
import http.server
import socketserver
import threading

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
    bot.polling(none_stop=True)
