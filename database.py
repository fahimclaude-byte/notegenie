"""
database.py  --  NoteGenie database layer
=========================================
All SQLite operations. This is the "engineering" half of the project:
storing notes and doing Create / Read / Update / Delete (CRUD) + search.

SQLite is built into Python (no server needed). Everything is saved into a
single file called 'notes.db', which is created automatically on first run.
"""

import sqlite3
from datetime import datetime

DB_NAME = "notes.db"


def get_connection():
    """Open a connection. row_factory lets us use note['title'] by name."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the 'notes' table if it does not already exist."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            title        TEXT NOT NULL,
            content      TEXT NOT NULL,
            summary      TEXT,
            key_concepts TEXT,
            tags         TEXT,
            created_at   TEXT NOT NULL,
            updated_at   TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def create_note(title, content, summary="", key_concepts="", tags=""):
    """Insert a new note and return its new id."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn = get_connection()
    cursor = conn.execute(
        """
        INSERT INTO notes (title, content, summary, key_concepts, tags, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (title, content, summary, key_concepts, tags, now, now),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id


def get_all_notes():
    """Return every note, newest first."""
    conn = get_connection()
    notes = conn.execute("SELECT * FROM notes ORDER BY updated_at DESC").fetchall()
    conn.close()
    return notes


def get_note(note_id):
    """Return one note by id, or None if it does not exist."""
    conn = get_connection()
    note = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    conn.close()
    return note


def update_note(note_id, title, content, summary=None, key_concepts=None, tags=None):
    """Update a note. Any field passed as None keeps its old value."""
    note = get_note(note_id)
    if note is None:
        return False

    new_title = title if title is not None else note["title"]
    new_content = content if content is not None else note["content"]
    new_summary = summary if summary is not None else note["summary"]
    new_concepts = key_concepts if key_concepts is not None else note["key_concepts"]
    new_tags = tags if tags is not None else note["tags"]
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    conn = get_connection()
    conn.execute(
        """
        UPDATE notes
        SET title = ?, content = ?, summary = ?, key_concepts = ?, tags = ?, updated_at = ?
        WHERE id = ?
        """,
        (new_title, new_content, new_summary, new_concepts, new_tags, now, note_id),
    )
    conn.commit()
    conn.close()
    return True


def delete_note(note_id):
    """Delete a note by id."""
    conn = get_connection()
    conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()


def search_notes(keyword):
    """Find notes whose title, content, or tags contain the keyword."""
    like = f"%{keyword}%"
    conn = get_connection()
    notes = conn.execute(
        """
        SELECT * FROM notes
        WHERE title LIKE ? OR content LIKE ? OR tags LIKE ?
        ORDER BY updated_at DESC
        """,
        (like, like, like),
    ).fetchall()
    conn.close()
    return notes


def count_notes():
    """Return how many notes are stored (used for the stats on the home page)."""
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM notes").fetchone()[0]
    conn.close()
    return total
