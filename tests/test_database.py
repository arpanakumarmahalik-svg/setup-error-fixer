import json
import sqlite3
from contextlib import closing

import pytest

from app.database import read_fix, save_fix


@pytest.fixture
def database_path(tmp_path, monkeypatch):
    # Each test gets a new file, including a folder that does not exist yet.
    path = tmp_path / "saved" / "fixes.db"
    monkeypatch.setenv("DATABASE_PATH", str(path))
    return path


@pytest.fixture
def fix():
    # Use the response shape required by the design.
    return {
        "explanation": "Command Prompt cannot find pip.",
        "steps": ["Open Command Prompt.", "Run py -m pip --version."],
        "final_check": "Check that a pip version appears.",
    }


def test_save_and_read_fix(database_path, fix):
    # Save the complete fix and decode its steps on an exact lookup.
    assert save_fix("pip_not_recognized", fix) == fix
    assert database_path.is_file()
    assert read_fix("pip_not_recognized") == fix


def test_missing_fix(database_path):
    # A new database and a missing key are ordinary cache misses.
    assert read_fix("missing") is None


def test_reopen_database(database_path, fix):
    # The public functions close their connections; a fresh one sees the data.
    save_fix("pip_not_recognized", fix)
    with closing(sqlite3.connect(database_path)) as reopened:
        row = reopened.execute(
            "SELECT explanation, steps_json, final_check FROM saved_fixes WHERE lookup_key = ?",
            ("pip_not_recognized",),
        ).fetchone()
    assert row == (fix["explanation"], json.dumps(fix["steps"]), fix["final_check"])
    assert read_fix("pip_not_recognized") == fix


def test_schema_matches_design(database_path):
    # Keep exactly the four required TEXT columns and their constraints.
    read_fix("missing")
    with closing(sqlite3.connect(database_path)) as connection:
        columns = connection.execute("PRAGMA table_info(saved_fixes)").fetchall()
    assert [(row[1], row[2], row[3], row[5]) for row in columns] == [
        ("lookup_key", "TEXT", 1, 1),
        ("explanation", "TEXT", 1, 0),
        ("steps_json", "TEXT", 1, 0),
        ("final_check", "TEXT", 1, 0),
    ]


def test_duplicate_save_keeps_first_fix(database_path, fix):
    # A later generation for the same key must return the original saved fix.
    save_fix("pip_not_recognized", fix)
    different_fix = {**fix, "explanation": "Another answer."}
    assert save_fix("pip_not_recognized", different_fix) == fix
    assert read_fix("pip_not_recognized") == fix


def test_queries_treat_quotes_as_data(database_path, fix):
    # SQL-looking keys and quoted text must never change the query itself.
    key = "python_module_missing:x'); DROP TABLE saved_fixes; --"
    quoted_fix = {**fix, "explanation": "Python can't find 'PIL'."}
    save_fix(key, quoted_fix)
    assert read_fix(key) == quoted_fix
    assert read_fix("another_key") is None


def test_failed_save_leaves_no_partial_fix(database_path, fix):
    # Constraint failures roll back without damaging an existing answer.
    save_fix("existing", fix)
    with pytest.raises(sqlite3.IntegrityError):
        save_fix("incomplete", {**fix, "final_check": None})
    assert read_fix("incomplete") is None
    assert read_fix("existing") == fix


def test_default_database_path(tmp_path, monkeypatch, fix):
    # Local use defaults to data/fixes.db when no path is configured.
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("DATABASE_PATH", raising=False)
    save_fix("pip_not_recognized", fix)
    assert (tmp_path / "data" / "fixes.db").is_file()
    assert read_fix("pip_not_recognized") == fix
