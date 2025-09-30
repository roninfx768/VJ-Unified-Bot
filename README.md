# VJ Unified Bot (Merged File-Store + Filter)

This repository contains a single, unified Telegram bot that combines two projects:
- File-Store features (save / get / list files)
- Filter features (addfilter / delfilter / filters)

## Quickstart

1. Copy a `.env` file to the project root with the following variables:
   ```env
   API_ID=your_api_id
   API_HASH=your_api_hash
   BOT_TOKEN=123456:ABC-DEF...
   DATABASE_URI=mongodb://username:password@host:port
   DATABASE_NAME=vj_unified_db
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the bot:
   ```bash
   python main.py
   ```

## Commands (unified)
- `/start` — welcome menu (buttons for File Store and Filters)
- `/help` — combined help for both feature sets

File Store:
- `/save <name>` — when replying to a media/file, saves it under <name>
- `/get <name>` — retrieves a saved file by name
- `/list` — list saved files by the user

Filters:
- `/addfilter <keyword> <reply>` — add a text filter (or use `reply` to a file to attach a file response)
- `/delfilter <keyword>` — delete a filter
- `/filters` — list filters for the chat/user

## Notes
- The bot uses MongoDB as a single unified database for both files and filters.
- The project is intentionally simple and meant to be adapted to your needs.
