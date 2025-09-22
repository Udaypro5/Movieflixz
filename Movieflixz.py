import requests

# ====== CONFIG ======
BOT_TOKEN = "7723056166:AAGfhDTgdMYy_zfhXNwtY5w4OR43lSb9U68"
BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"
UPDATE_OFFSET = None  # keeps track of processed updates
CHAT_ID = None  # optional: if you want to send messages manually

# ====== HELPERS ======
def get_updates():
    global UPDATE_OFFSET
    url = f"{BASE_URL}/getUpdates?timeout=100"
    if UPDATE_OFFSET:
        url += f"&offset={UPDATE_OFFSET + 1}"
    resp = requests.get(url)
    return resp.json()

def send_message(chat_id, text):
    url = f"{BASE_URL}/sendMessage"
    data = {"chat_id": chat_id, "text": text}
    requests.post(url, data=data)

# ====== BOT LOGIC ======
def handle_updates(updates):
    global UPDATE_OFFSET
    for update in updates["result"]:
        UPDATE_OFFSET = update["update_id"]
        message = update.get("message")
        if message:
            chat_id = message["chat"]["id"]
            text = message.get("text", "")

            # Example commands
            if text.lower() == "/start":
                send_message(chat_id, "Welcome to MovieflixzBot! 🍿")
            elif text.lower() == "/help":
                send_message(chat_id, "Send a movie name and I will search for it.")
            else:
                # Simple echo or "search" simulation
                send_message(chat_id, f"Searching for: {text} 🎬\n(Not really, demo only)")

# ====== MAIN LOOP ======
print("MovieflixzBot is running...")
while True:
    try:
        updates = get_updates()
        if "result" in updates and len(updates["result"]) > 0:
            handle_updates(updates)
    except Exception as e:
        print("Error:", e)
