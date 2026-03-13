import telebot
import threading
import time
import os

# This tells the bot to look for a variable named 'BOT_TOKEN' on the server
# Make sure to set this in your Environment Variables (Railway/Render)
TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print("ERROR: 'BOT_TOKEN' environment variable not found!")
else:
    bot = telebot.TeleBot(TOKEN)

    @bot.message_handler(commands=['start', 'help'])
    def send_welcome(message):
        bot.reply_to(message, "👋 I'm your Timer Bot!\n\nUse /timer [minutes] to set a reminder.\nExample: /timer 5")

    @bot.message_handler(commands=['timer'])
    def set_timer(message):
        try:
            # User types: /timer 30
            args = message.text.split()
            if len(args) < 2:
                bot.reply_to(message, "⚠️ Please specify minutes. Example: /timer 10")
                return
                
            minutes = float(args[1])
            bot.reply_to(message, f"⏰ Timer set! I'll remind you in {minutes} minutes.")

            def reminder_thread():
                time.sleep(minutes * 60)
                bot.send_message(message.chat.id, f"🔔 REMINDER: Your {minutes} minute timer is up!")

            # Start the timer in a separate thread so the bot stays responsive
            threading.Thread(target=reminder_thread).start()
        except ValueError:
            bot.reply_to(message, "❌ Oops! Please use a valid number (e.g., /timer 5 or /timer 0.5).")

    if __name__ == "__main__":
        print("Bot is starting...")
        bot.infinity_polling()
