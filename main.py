import telebot

# ضع التوكن الخاص بالبوت هنا (احصل عليه من @BotFather)
TOKEN = "9151225786:AAFRmuxwHt3s1Muw6a3nLh_mW8_08xI3VqM"

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "أهلاً بك! أنا بوت تلجرام. كيف أقدر أساعدك؟")


@bot.message_handler(commands=["help"])
def send_help(message):
    bot.reply_to(message, "الأوامر المتاحة:\n/start - بدء البوت\n/help - عرض المساعدة")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"رسالتك: {message.text}")


if __name__ == "__main__":
    print("البوت يعمل الآن...")
    bot.infinity_polling()
