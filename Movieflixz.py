from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext

# Your bot token
TOKEN = "7723056166:AAGfhDTgdMYy_zfhXNwtY5w4OR43lSb9U68"

# Movie database (name: download link)
MOVIES = {
    "Inception": "https://example.com/inception",
    "Interstellar": "https://example.com/interstellar",
    "Avengers Endgame": "https://example.com/avengers_endgame",
    "Spider-Man: No Way Home": "https://example.com/spiderman_no_way_home"
}

# Start command
def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "🎥 Welcome to MovieFlixzBot!\n\n"
        "Please join our channel first:\n"
        "https://t.me/+IazS51piKYA4MTI1\n\n"
        "Then send me the movie name you want to search for 🍿."
    )

# Handle messages (movie search)
def search_movie(update: Update, context: CallbackContext):
    query = update.message.text.lower()
    results = []
    
    for movie_name, link in MOVIES.items():
        if query in movie_name.lower():  # simple matching
            results.append(f"{movie_name}: {link}")
    
    if results:
        reply = "Here are the matching movies:\n\n" + "\n".join(results)
    else:
        reply = "❌ Sorry, no matching movies found. Try again!"
    
    update.message.reply_text(reply)

# Main function
def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, search_movie))

    print("Bot is running...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
