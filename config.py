import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env from project root if present
env_path = Path('.') / '.env'
if env_path.exists():
    load_dotenv(dotenv_path=env_path)

# Telegram / Bot credentials
API_ID = int(os.getenv('API_ID', '0'))
API_HASH = os.getenv('API_HASH', '')
BOT_TOKEN = os.getenv('BOT_TOKEN', '')

# Database (MongoDB) settings
DATABASE_URI = os.getenv('DATABASE_URI', 'mongodb://localhost:27017')
DATABASE_NAME = os.getenv('DATABASE_NAME', 'vj_unified_db')
