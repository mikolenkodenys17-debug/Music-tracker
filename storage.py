import sqlite3
from pathlib import Path
from contextlib import closing

DB = Path("music.db")

def connect():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with closing(connect()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tracks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                artist TEXT NOT NULL,
                genre TEXT NOT NULL,
                duration REAL NOT NULL
            )
        """)
        conn.commit()

def load_records():
    with closing(connect()) as conn:
        rows = conn.execute(
            "SELECT * FROM tracks ORDER BY id"
        ).fetchall()
        return [dict(row) for row in rows]

def add_track(record):
    with closing(connect()) as conn:
        cursor = conn.execute(
            "INSERT INTO tracks (title, artist, genre, duration) VALUES (?, ?, ?, ?)",
            (record["title"], record["artist"],
             record["genre"], record["duration"])
        )
        conn.commit()
        return cursor.lastrowid

def delete_track(track_id):
    with closing(connect()) as conn:
        cursor = conn.execute(
            "DELETE FROM tracks WHERE id = ?", (track_id,)
        )
        conn.commit()
        return cursor.rowcount > 0


