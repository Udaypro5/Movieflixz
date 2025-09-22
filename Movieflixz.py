from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

MOVIES = {
    "ironman": "https://example.com/ironman",
    "avatar": "https://example.com/avatar",
    "inception": "https://example.com/inception"
}

def start(update: Update, context: CallbackContext):
    update.message.reply_text("Welcome! Type the movie name to search:")

def search_movie(update: Update, context: CallbackContext):
    query = update.message.text.lower()
    if query in MOVIES:
        update.message.reply_text(f"Here’s your movie link: {MOVIES[query]}")
    else:
        update.message.reply_text("Movie not found! Try another name.")

updater = Updater("7723056166:AAGfhDTgdMYy_zfhXNwtY5w4OR43lSb9U68", use_context=True)
dp = updater.dispatcher
dp.add_handler(CommandHandler("start", start))
dp.add_handler(MessageHandler(Filters.text & ~Filters.command, search_movie))

updater.start_polling()
updater.idle()
