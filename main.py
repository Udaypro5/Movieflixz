from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, CallbackContext

# Bot token already set by you
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"

# Sample movie database
movies = {
    "1": {"title": "Sample Movie 1", "link": "https://example.com/movie1"},
    "2": {"title": "Sample Movie 2", "link": "https://example.com/movie2"},
    "3": {"title": "Sample Movie 3", "link": "https://example.com/movie3"}
}

# Create inline keyboard
def create_movie_keyboard():
    keyboard = [[InlineKeyboardButton(movie["title"], callback_data=f"movie_{movie_id}")]
                for movie_id, movie in movies.items()]
    return InlineKeyboardMarkup(keyboard)

# /start command
def start(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Welcome to Movieflixz Bot! 🎬\nSelect a movie:",
        reply_markup=create_movie_keyboard()
    )

# Handle button clicks
def button(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()
    data = query.data

    if data.startswith("movie_"):
        movie_id = data.split("_")[1]
        movie = movies.get(movie_id)
        if movie:
            query.edit_message_text(f"🎬 {movie['title']}\nWatch here: {movie['link']}")
        else:
            query.edit_message_text("Movie not found!")

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(button))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
