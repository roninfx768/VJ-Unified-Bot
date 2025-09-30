from pyrogram import Client
from config import API_ID, API_HASH, BOT_TOKEN
from bot.handlers.start import register_start
from bot.handlers.help import register_help
from bot.handlers.filters import register_filter_handlers
from bot.handlers.store import register_store_handlers

def main():
    app = Client(
        "vj_unified_bot",
        api_id=API_ID,
        api_hash=API_HASH,
        bot_token=BOT_TOKEN
    )

    # register core handlers
    register_start(app)
    register_help(app)

    # register feature handlers
    register_filter_handlers(app)
    register_store_handlers(app)

    print("Starting VJ Unified Bot...")
    app.run()

if __name__ == '__main__':
    main()
