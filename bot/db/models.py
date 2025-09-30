from pymongo import MongoClient
from datetime import datetime
from config import DATABASE_URI, DATABASE_NAME

client = MongoClient(DATABASE_URI)
db = client[DATABASE_NAME]

# Unified collections
files_col = db["files"]
filters_col = db["filters"]
users_col = db["users"]  # optional: per-user settings

# Helper functions for timestamps
def now():
    return datetime.utcnow()
