import sqlite3
from contextlib import closing
from datetime import datetime

DB_PATH = "history.db"


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            created_at TEXT NOT NULL,
            source TEXT,
            overall INTEGER,
            skill_score INTEGER,
            keyword_score INTEGER,
            quality INTEGER,
            matched_count INTEGER,
            missing_count INTEGER
        )
        """
    )
    return conn


def save_analysis(session_id, source, overall, skill_score, keyword_score,
                  quality, matched_count, missing_count):
    with closing(_connect()) as conn:
        conn.execute(
            """
            INSERT INTO analyses
            (session_id, created_at, source, overall, skill_score,
             keyword_score, quality, matched_count, missing_count)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                session_id,
                datetime.now().strftime("%d-%m-%Y %H:%M"),
                source,
                overall,
                skill_score,
                keyword_score,
                quality,
                matched_count,
                missing_count,
            ),
        )
        conn.commit()


def get_history(session_id, limit=10):
    with closing(_connect()) as conn:
        rows = conn.execute(
            """
            SELECT created_at, source, overall, skill_score,
                   keyword_score, quality, matched_count, missing_count
            FROM analyses
            WHERE session_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (session_id, limit),
        ).fetchall()
    return [dict(r) for r in rows]


def clear_history(session_id):
    with closing(_connect()) as conn:
        conn.execute("DELETE FROM analyses WHERE session_id = ?", (session_id,))
        conn.commit()