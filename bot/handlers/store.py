from pyrogram import Client, filters
from pyrogram.types import Message
from bot.db.models import files_col, now
from bson.objectid import ObjectId

def register_store_handlers(app: Client):
    @app.on_message(filters.command("save") & ~filters.edited)
    async def save_file(_, message: Message):
        # Usage: reply to a media with /save <name>
        if not message.reply_to_message or not message.reply_to_message.media:
            await message.reply_text("Reply to a file/media with: /save <name>")
            return
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            await message.reply_text("Usage: /save <name> (reply to a media)")
            return
        name = args[1].strip()
        r = message.reply_to_message
        file_id = None
        if r.document:
            file_id = r.document.file_id
            file_name = r.document.file_name
            mime = r.document.mime_type
        elif r.audio:
            file_id = r.audio.file_id
            file_name = r.audio.file_name or r.audio.title
            mime = 'audio'
        elif r.video:
            file_id = r.video.file_id
            file_name = getattr(r.video, 'file_name', None) or 'video'
            mime = 'video'
        elif r.photo:
            # photos: take largest size
            sizes = r.photo.sizes
            file_id = sizes[-1].file_id if sizes else None
            file_name = 'photo'
            mime = 'image'
        else:
            await message.reply_text('Unsupported media type.')
            return

        doc = {
            'name': name,
            'file_id': file_id,
            'file_name': file_name,
            'mime_type': mime,
            'uploaded_by': message.from_user.id if message.from_user else None,
            'uploaded_at': now()
        }
        res = files_col.insert_one(doc)
        await message.reply_text(f"Saved file '{name}' (id: {str(res.inserted_id)})")

    @app.on_message(filters.command("get") & ~filters.edited)
    async def get_file(_, message: Message):
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            await message.reply_text("Usage: /get <name>")
            return
        name = args[1].strip()
        doc = files_col.find_one({'name': name})
        if not doc:
            await message.reply_text(f"File named '{name}' not found.")
            return
        file_id = doc.get('file_id')
        if not file_id:
            await message.reply_text('No file data available for this entry.')
            return
        await message.reply_document(file_id)

    @app.on_message(filters.command("list") & ~filters.edited)
    async def list_files(_, message: Message):
        user_id = message.from_user.id if message.from_user else None
        docs = list(files_col.find({'uploaded_by': user_id}).limit(100))
        if not docs:
            await message.reply_text('You have no stored files.')
            return
        lines = [f"- {d.get('name')} (id: {str(d.get('_id'))})" for d in docs]
        await message.reply_text('Your files:\n' + '\n'.join(lines))

