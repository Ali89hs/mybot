import os
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from flask import Flask, request

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)
app = Flask(name)

def main_menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("⭐️ خرید استارز"), KeyboardButton("💎 خرید پریمیوم"), KeyboardButton("🎁 گیفت تلگرام"))
    markup.add(KeyboardButton("📞 پشتیبانی"))
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, f"سلام {message.from_user.first_name} عزیز! 👋\nبه ربات خوش آمدید.", reply_markup=main_menu())

@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    if message.text == "⭐️ خرید استارز":
        bot.reply_to(message, "✨ بخش خرید استارز.\n(به‌زودی...)")
    elif message.text == "💎 خرید پریمیوم":
        bot.reply_to(message, "💎 بخش خرید پریمیوم.\n(به‌زودی...)")
    elif message.text == "🎁 گیفت تلگرام":
        bot.reply_to(message, "🎁 بخش گیفت تلگرام.\n(به‌زودی...)")
    elif message.text == "📞 پشتیبانی":
        bot.reply_to(message, "برای پشتیبانی پیام دهید.")
    else:
        bot.reply_to(message, "لطفاً از دکمه‌ها استفاده کنید.", reply_markup=main_menu())

@app.route(f"/{BOT_TOKEN}", methods=['POST'])
def receive_update():
    json_string = request.get_data().decode('utf-8')
    update = telebot.types.Update.de_json(json_string)
    bot.process_new_updates([update])
    return "OK", 200

@app.route("/")
def webhook():
    bot.remove_webhook()
    bot.set_webhook(url=f"https://{os.environ.get('KOYEB_PUBLIC_DOMAIN')}/{BOT_TOKEN}")
    return "Bot is running!", 200

if name == "main":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
