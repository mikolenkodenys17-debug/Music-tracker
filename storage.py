import sqlite3
from pathlib import Path
from contextlib import closing

DB = Path(file).with_name("music.db")

def init_db():
    with closing(sqlite3.connect(DB)) as conn:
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
    with closing(sqlite3.connect(DB)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute("SELECT * FROM tracks")]

def add_track(track):
    with closing(sqlite3.connect(DB)) as conn:
        conn.execute(
            "INSERT INTO tracks (title, artist, genre, duration) VALUES (?, ?, ?, ?)",
            (track["title"], track["artist"], track["genre"], track["duration"])
        )
        conn.commit()

def delete_track(track_id):
    with closing(sqlite3.connect(DB)) as conn:
        cursor = conn.execute("DELETE FROM tracks WHERE id = ?", (track_id,))
        conn.commit()
        return cursor.rowcount > 0
