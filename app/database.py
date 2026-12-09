"""Save complete fixes in a small SQLite database."""

import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path


CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS saved_fixes (
    lookup_key TEXT PRIMARY KEY NOT NULL,
    explanation TEXT NOT NULL,
    steps_json TEXT NOT NULL,
    final_check TEXT NOT NULL
)
"""
SELECT_FIX = """
SELECT explanation, steps_json, final_check
FROM saved_fixes WHERE lookup_key = ?
"""


def _connect() -> sqlite3.Connection:
    # Open the configured file and create its folder and table on first use.
    path = Path(os.environ.get("DATABASE_PATH", "data/fixes.db"))
    path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(path)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute(CREATE_TABLE)
    except sqlite3.Error:
        connection.close()
        raise
    return connection


def _row_to_fix(row: sqlite3.Row) -> dict:
    # Decode the saved steps into the same shape as a new fix.
    return {
        "explanation": row["explanation"],
        "steps": json.loads(row["steps_json"]),
        "final_check": row["final_check"],
    }


def read_fix(lookup_key: str) -> dict | None:
    # Read an exact key, returning None when no fix has been saved.
    with closing(_connect()) as connection:
        row = connection.execute(SELECT_FIX, (lookup_key,)).fetchone()
    return _row_to_fix(row) if row is not None else None


def save_fix(lookup_key: str, fix: dict) -> dict:
    # Save once in one transaction and return the first fix for this key.
    with closing(_connect()) as connection, connection:
        connection.execute(
            """
            INSERT INTO saved_fixes (lookup_key, explanation, steps_json, final_check)
            VALUES (?, ?, ?, ?)
            ON CONFLICT (lookup_key) DO NOTHING
            """,
            (lookup_key, fix["explanation"], json.dumps(fix["steps"]), fix["final_check"]),
        )
        row = connection.execute(SELECT_FIX, (lookup_key,)).fetchone()
        saved_fix = _row_to_fix(row)
    return saved_fix
