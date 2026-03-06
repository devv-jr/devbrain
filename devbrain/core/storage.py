import sqlite3
from .config import DB_PATH, ensure_dirs

def get_connection():
    ensure_dirs()
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def ensure_schema(connection):
    with connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS entries (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            type       TEXT NOT NULL,
            text       TEXT NOT NULL,
            tags       TEXT DEFAULT '[]',
            created_at TEXT NOT NULL,
            completed  INTEGER DEFAULT 0
    )''')