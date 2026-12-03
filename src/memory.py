import sqlite3
from pathlib import Path


DB_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "students.db"
)


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            target_university TEXT,
            major TEXT,
            study_progress TEXT
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(id)
        )
    """)

    conn.commit()
    conn.close()

def add_student(name, target_university, major, study_progress):
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.execute("""
        INSERT INTO students
        (name, target_university, major, study_progress)
        VALUES (?, ?, ?, ?)
    """, (name, target_university, major, study_progress))

    student_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return student_id

def get_student(student_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    row = conn.execute("""
        SELECT * FROM students WHERE id = ?
    """, (student_id,)).fetchone()

    conn.close()

    return dict(row) if row else None

def save_message(student_id, role, content):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")

    conn.execute("""
        INSERT INTO conversations
        (student_id, role, content)
        VALUES (?, ?, ?)
    """, (student_id, role, content))

    conn.commit()
    conn.close()

def get_history(student_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute("""
        SELECT role, content
        FROM conversations
        WHERE student_id = ?
        ORDER BY id ASC
    """, (student_id,)).fetchall()

    conn.close()

    return [dict(row) for row in rows]

def update_student_progress(student_id, study_progress):
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        UPDATE students
        SET study_progress = ?
        WHERE id = ?
    """, (study_progress, student_id))

    conn.commit()
    conn.close()