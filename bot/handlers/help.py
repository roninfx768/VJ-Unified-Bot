from pyrogram import Client, filters
from pyrogram.types import Message

HELP_TEXT = """    *🛠 VJ Unified Bot Help*

*📂 File Store Commands*
- `/save <name>` → Save a replied file with a name
- `/get <name>` → Retrieve a stored file
- `/list` → List your stored files

*🔍 Filter Commands*
- `/addfilter <keyword> <reply>` → Add a filter (reply to a message or provide text)
- `/delfilter <keyword>` → Delete a filter
- `/filters` → Show all filters

*⚙️ General*
- `/start` → Start the bot
- `/help` → Show this help message
"""

def register_help(app: Client):
    @app.on_message(filters.command("help") & ~filters.edited)
    async def help_handler(_, message: Message):
        await message.reply_text(HELP_TEXT, parse_mode='markdown')
