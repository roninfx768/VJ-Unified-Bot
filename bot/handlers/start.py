from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

def register_start(app: Client):
    @app.on_message(filters.command("start") & ~filters.edited)
    async def start_handler(_, message: Message):
        buttons = [
            [InlineKeyboardButton("📂 File Store", callback_data="store_help")],
            [InlineKeyboardButton("🔍 Filters", callback_data="filter_help")],
            [InlineKeyboardButton("❓ Help", callback_data="help")],
        ]
        text = ("👋 *Welcome to VJ Unified Bot!*\n\n"
                "This bot combines:\n"
                "📂 File Store Features\n"
                "🔍 Filter Features\n\n"
                "Choose an option below to get started:")
        await message.reply_text(text, reply_markup=InlineKeyboardMarkup(buttons), parse_mode='markdown')
