"""
database.py
-----------
SQLite database setup and access.
- Creates the DB and tables on first run.
- Seeds data from mock_data.py if the tables are empty.
- Provides load_* functions used by prompts.py.
"""

import sqlite3
import json
import os
from mock_data import lecturers, exams, faqs

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "campus.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create tables and seed data if the database is empty."""
    conn = get_connection()
    cur = conn.cursor()

    cur.executescript("""
        CREATE TABLE IF NOT EXISTS lecturers (
            id              INTEGER PRIMARY KEY,
            name            TEXT NOT NULL,
            department      TEXT,
            email           TEXT,
            office          TEXT,
            office_hours    TEXT,
            phone           TEXT,
            courses         TEXT  -- JSON array stored as text
        );

        CREATE TABLE IF NOT EXISTS exams (
            id               INTEGER PRIMARY KEY,
            course_name      TEXT NOT NULL,
            course_id        TEXT,
            lecturer_id      INTEGER,
            date             TEXT,
            time             TEXT,
            location         TEXT,
            type             TEXT,
            duration_minutes INTEGER
        );

        CREATE TABLE IF NOT EXISTS faqs (
            id       INTEGER PRIMARY KEY,
            category TEXT,
            question TEXT NOT NULL,
            answer   TEXT,
            keywords TEXT  -- JSON array stored as text
        );
    """)

    # Seed only if empty
    if cur.execute("SELECT COUNT(*) FROM lecturers").fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO lecturers VALUES (?,?,?,?,?,?,?,?)",
            [
                (
                    l["id"], l["name"], l["department"], l["email"],
                    l["office"], l["office_hours"], l["phone"],
                    json.dumps(l["courses"]),
                )
                for l in lecturers
            ],
        )

    if cur.execute("SELECT COUNT(*) FROM exams").fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO exams VALUES (?,?,?,?,?,?,?,?,?)",
            [
                (
                    e["id"], e["course_name"], e["course_id"], e["lecturer_id"],
                    e["date"], e["time"], e["location"], e["type"],
                    e["duration_minutes"],
                )
                for e in exams
            ],
        )

    if cur.execute("SELECT COUNT(*) FROM faqs").fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO faqs VALUES (?,?,?,?,?)",
            [
                (
                    f["id"], f["category"], f["question"],
                    f["answer"], json.dumps(f["keywords"]),
                )
                for f in faqs
            ],
        )

    conn.commit()
    conn.close()
    print(f"[DB] Database ready: {DB_PATH}", flush=True)


def load_lecturers() -> list[dict]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM lecturers").fetchall()
    conn.close()
    result = []
    for r in rows:
        d = dict(r)
        d["courses"] = json.loads(d["courses"])
        result.append(d)
    return result


def load_exams() -> list[dict]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM exams").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def load_faqs() -> list[dict]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM faqs").fetchall()
    conn.close()
    result = []
    for r in rows:
        d = dict(r)
        d["keywords"] = json.loads(d["keywords"])
        result.append(d)
    return result


# Auto-initialize on import so load_* functions always work
init_db()
