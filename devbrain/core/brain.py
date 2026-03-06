import json
import datetime
from .storage import get_connection, ensure_schema
from ..models.entry import Entry

def add_entry(type, text, tags=[]):
    conn = get_connection()
    ensure_schema(conn)
    cursor = conn.cursor()
    created_at = datetime.datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO entries (type, text, tags, created_at, completed) VALUES (?, ?, ?, ?, ?)",
        (type, text, json.dumps(tags), created_at, 0)
    )
    conn.commit()
    return Entry(id=cursor.lastrowid, type=type, text=text, tags=tags, created_at=created_at, completed=False)

def list_entries(type=None):
    conn = get_connection()
    ensure_schema(conn)
    cursor = conn.cursor()
    if type is None:
        cursor.execute("SELECT * FROM entries ORDER BY created_at DESC")
    else:
        cursor.execute("SELECT * FROM entries WHERE type = ? ORDER BY created_at DESC", (type,))
    return [Entry.from_row(row) for row in cursor.fetchall()]

def complete_entry(entry_id):
    conn = get_connection()
    ensure_schema(conn)
    cursor = conn.cursor()
    cursor.execute("UPDATE entries SET completed = 1 WHERE id = ?", (entry_id,))
    conn.commit()
    return cursor.rowcount > 0

def delete_entry(entry_id):
    conn = get_connection()
    ensure_schema(conn)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    conn.commit()
    return cursor.rowcount > 0

def search_entries(query):
    conn = get_connection()
    ensure_schema(conn)
    cursor = conn.cursor()
    like_query = f"%{query}%"
    cursor.execute("SELECT * FROM entries WHERE text LIKE ? ORDER BY created_at DESC", (like_query,))
    return [Entry.from_row(row) for row in cursor.fetchall()]