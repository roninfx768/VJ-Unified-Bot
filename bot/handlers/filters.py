from pyrogram import Client, filters
from pyrogram.types import Message
from bot.db.models import filters_col, files_col, now
from bson.objectid import ObjectId

def register_filter_handlers(app: Client):
    @app.on_message(filters.command("addfilter") & ~filters.edited)
    async def addfilter(_, message: Message):
        # Usage: /addfilter <keyword> <text reply...>
        args = message.text.split(maxsplit=2)
        if len(args) < 3 and not message.reply_to_message:
            await message.reply_text("Usage: /addfilter <keyword> <reply text> (or reply to a message to save it)")
            return
        keyword = args[1]
        # If the user replied to a message, we can save a reference to a file or text
        response = None
        response_type = 'text'
        if message.reply_to_message:
            r = message.reply_to_message
            if r.media:
                # save file metadata to files_col and reference it
                file_doc = {
                    'file_id': r.file.file_id if r.file else None,
                    'file_unique_id': r.file.file_unique_id if r.file else None,
                    'file_name': getattr(r.document, 'file_name', None) or getattr(r.photo, 'file_name', None),
                    'mime_type': getattr(r.document, 'mime_type', None),
                    'uploaded_by': message.from_user.id if message.from_user else None
                }
                res = files_col.insert_one({**file_doc, 'uploaded_at': now()})
                response = {'type': 'file', 'file_obj_id': str(res.inserted_id)}
                response_type = 'file'
            else:
                response = {'type': 'text', 'text': r.text or r.caption or ''}
                response_type = 'text'
        else:
            response = {'type': 'text', 'text': args[2]}

        # upsert filter
        filters_col.update_one(
            {'keyword': keyword},
            {'$set': {
                'keyword': keyword,
                'response_type': response_type,
                'response_data': response,
                'created_by': message.from_user.id if message.from_user else None,
                'created_at': now()
            }},
            upsert=True
        )
        await message.reply_text(f"Filter for '{keyword}' saved.")

    @app.on_message(filters.command("delfilter") & ~filters.edited)
    async def delfilter(_, message: Message):
        args = message.text.split(maxsplit=1)
        if len(args) < 2:
            await message.reply_text("Usage: /delfilter <keyword>")
            return
        keyword = args[1].strip()
        res = filters_col.delete_one({'keyword': keyword})
        if res.deleted_count:
            await message.reply_text(f"Filter '{keyword}' deleted.")
        else:
            await message.reply_text(f"Filter '{keyword}' not found.")

    @app.on_message(filters.command("filters") & ~filters.edited)
    async def list_filters(_, message: Message):
        docs = list(filters_col.find({}).limit(100))
        if not docs:
            await message.reply_text("No filters found.")
            return
        text_lines = [f"- {d.get('keyword')} (type: {d.get('response_type')})" for d in docs]
        await message.reply_text("Filters:\n" + "\n".join(text_lines))

    # generic message handler to trigger filters
    @app.on_message(~filters.command(['start','help','addfilter','delfilter','filters','save','get','list']) & ~filters.edited)
    async def trigger_filters(_, message: Message):
        text = (message.text or message.caption or '').strip()
        if not text:
            return
        # simple exact match lookup (can be extended to regex / contains etc.)
        doc = filters_col.find_one({'keyword': text})
        if not doc:
            return
        resp = doc.get('response_data') or {}
        if doc.get('response_type') == 'file' and resp.get('file_obj_id'):
            # fetch file metadata and forward/send
            file_obj = files_col.find_one({'_id': ObjectId(resp['file_obj_id'])})
            if file_obj and file_obj.get('file_id'):
                await message.reply_document(file_obj['file_id'])
            else:
                await message.reply_text('Linked file not found.')
        else:
            await message.reply_text(resp.get('text', ''))

