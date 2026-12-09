import sqlite3
from contextlib import closing
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app import database, gemini
from app.main import app


@pytest.fixture(autouse=True)
def database_path(tmp_path, monkeypatch):
    # Keep every request test isolated from the owner's saved fixes.
    path = tmp_path / "fixes.db"
    monkeypatch.setenv("DATABASE_PATH", str(path))
    return path


@pytest.fixture
def fix():
    # Return a complete answer in the API's required response shape.
    return {
        "explanation": "Command Prompt cannot find pip.",
        "steps": ["Open Command Prompt and run py -m pip --version."],
        "final_check": "Check that a pip version appears.",
    }


@pytest.fixture(autouse=True)
def mock_gemini(monkeypatch, fix):
    # All endpoint tests use this mock and can never call the Gemini API.
    generate = MagicMock(return_value=fix)
    monkeypatch.setattr(gemini, "generate_fix", generate)
    return generate


@pytest.fixture
def client():
    # Exercise the app through HTTP without running a server.
    with TestClient(app) as test_client:
        yield test_client


def test_home_returns_200():
    # Check that the app serves the page and its main form controls.
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert "<title>Setup Error Fixer</title>" in response.text
    assert '<textarea id="error"' in response.text
    assert '<label for="error">Paste one setup error</label>' in response.text
    assert '<button type="submit">Get fix</button>' in response.text


def test_successful_fix(client, fix, mock_gemini):
    # A cache miss generates, saves, and returns the complete fix.
    response = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert response.status_code == 200
    assert response.json() == fix
    mock_gemini.assert_called_once_with("pip_not_recognized", None)
    assert database.read_fix("pip_not_recognized") == fix


def test_same_error_twice(client, fix, mock_gemini):
    # The second request must return SQLite's answer without calling Gemini.
    first = client.post("/api/fix", json={"error": "pip is not recognized"})
    mock_gemini.side_effect = AssertionError("Cached requests must skip Gemini")
    second = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert first.status_code == second.status_code == 200
    assert first.json() == second.json() == fix
    mock_gemini.assert_called_once_with("pip_not_recognized", None)


@pytest.mark.parametrize("text", ["", " \t\n "])
def test_blank_input(client, mock_gemini, database_path, text):
    # Blank input stops before creating the database or asking Gemini.
    response = client.post("/api/fix", json={"error": text})
    assert response.status_code == 400
    assert response.json() == {"code": "empty_input", "message": "Paste a setup error first."}
    mock_gemini.assert_not_called()
    assert not database_path.exists()


@pytest.mark.parametrize("text", ["Something went wrong", "pip is not recognized\ngit is not recognized"])
def test_unsupported_error(client, mock_gemini, database_path, text):
    # Unknown and multiple different diagnostics use the exact design message.
    response = client.post("/api/fix", json={"error": text})
    assert response.status_code == 422
    assert response.json() == {
        "code": "unsupported_error",
        "message": "This error is outside the setup cases we cover. Paste one setup error from Python, pip, Git, Node.js, npm, or VS Code.",
    }
    mock_gemini.assert_not_called()
    assert not database_path.exists()


@pytest.mark.parametrize("body", [
    '{}', '{"error": null}', '{"error": 42}', '{"error": true}',
    '{"error": []}', '{"error": {}}', '[]', 'null', '"pip is not recognized"',
    '{"error":', '',
])
def test_invalid_request_body(client, mock_gemini, database_path, body):
    # Missing fields, wrong types, and malformed JSON all return a 400 JSON error.
    response = client.post("/api/fix", content=body, headers={"Content-Type": "application/json"})
    assert response.status_code == 400
    assert response.json() == {
        "code": "invalid_request",
        "message": "Paste one setup error as text and try again.",
    }
    mock_gemini.assert_not_called()
    assert not database_path.exists()


def test_gemini_failure_saves_nothing(client, mock_gemini, database_path):
    # An unavailable fix returns a retry message and leaves the table empty.
    mock_gemini.side_effect = gemini.GeminiUnavailable()
    response = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert response.status_code == 503
    assert response.json() == {
        "code": "gemini_unavailable",
        "message": "We could not get a fix right now. Please try again in a moment.",
    }
    with closing(sqlite3.connect(database_path)) as connection:
        assert connection.execute("SELECT COUNT(*) FROM saved_fixes").fetchone()[0] == 0


def assert_database_failure(response):
    # Check the shared status and exact message for database failures.
    assert response.status_code == 503
    assert response.json() == {
        "code": "database_unavailable",
        "message": "We could not access saved fixes right now. Please try again in a moment.",
    }


def test_database_open_failure(client, mock_gemini, database_path):
    # A directory cannot be opened as a SQLite file; Gemini must not run.
    database_path.mkdir()
    response = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert_database_failure(response)
    mock_gemini.assert_not_called()


@pytest.mark.parametrize("failure", [sqlite3.OperationalError("read failed"), OSError("folder unavailable")])
def test_database_read_failure(client, mock_gemini, monkeypatch, failure):
    # A failed read must stop the request before generation or saving.
    read = MagicMock(side_effect=failure)
    save = MagicMock()
    monkeypatch.setattr(database, "read_fix", read)
    monkeypatch.setattr(database, "save_fix", save)
    response = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert_database_failure(response)
    mock_gemini.assert_not_called()
    save.assert_not_called()


def test_database_save_failure(client, mock_gemini, database_path):
    # A failed SQLite write returns an error and leaves no partial answer.
    database.read_fix("missing")
    with closing(sqlite3.connect(database_path)) as connection, connection:
        connection.execute("""
            CREATE TRIGGER reject_save BEFORE INSERT ON saved_fixes
            BEGIN SELECT RAISE(ABORT, 'write failed'); END
        """)
    response = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert_database_failure(response)
    mock_gemini.assert_called_once_with("pip_not_recognized", None)
    assert database.read_fix("pip_not_recognized") is None


def test_returns_first_saved_fix(client, mock_gemini, fix):
    # If another request wins the save, return its answer consistently.
    earlier_fix = {**fix, "explanation": "An earlier complete answer."}

    def save_competing_fix(case_id, detail):
        # Simulate another request saving after our read but before our save.
        database.save_fix("pip_not_recognized", earlier_fix)
        return fix

    mock_gemini.side_effect = save_competing_fix
    response = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert response.status_code == 200
    assert response.json() == earlier_fix
    assert database.read_fix("pip_not_recognized") == earlier_fix


def test_private_paths_share_cache(client, mock_gemini, database_path, fix):
    # Only the normalized key is saved and sent; private paths share one answer.
    for path in ["C:\\Users\\Ana\\My App\\package.json", "/home/sam/project/package.json"]:
        response = client.post("/api/fix", json={
            "error": f"ENOENT: no such file or directory, open '{path}'",
        })
        assert response.status_code == 200
        assert response.json() == fix
    mock_gemini.assert_called_once_with("npm_package_json_missing", None)
    with closing(sqlite3.connect(database_path)) as connection:
        rows = connection.execute("SELECT lookup_key FROM saved_fixes").fetchall()
    assert rows == [("npm_package_json_missing",)]


def test_module_details_have_separate_fixes(client, mock_gemini):
    # Preserve module spelling and use separate cache entries for different names.
    for module in ["PIL.Image", "requests", "PIL.Image"]:
        response = client.post("/api/fix", json={
            "error": f"ModuleNotFoundError: No module named '{module}'",
        })
        assert response.status_code == 200
    assert mock_gemini.call_count == 2
    assert mock_gemini.call_args_list[0].args == ("python_module_missing", "PIL.Image")
    assert mock_gemini.call_args_list[1].args == ("python_module_missing", "requests")


@pytest.mark.parametrize("text", [
    "pip is not recognized\nnode: command not found",
    "ModuleNotFoundError: No module named 'PIL.Image'\nfatal: not a git repository",
])
def test_two_different_errors_are_unsupported(client, mock_gemini, database_path, text):
    # Mixed diagnostics must stop before Gemini or database storage.
    response = client.post("/api/fix", json={"error": text})
    assert response.status_code == 422
    assert response.json()["code"] == "unsupported_error"
    mock_gemini.assert_not_called()
    assert not database_path.exists()


def test_different_usernames_use_same_key(client, mock_gemini, database_path, fix):
    # Changing only a Windows username must reuse one saved answer.
    for username in ["Ana", "Sam"]:
        text = rf"ENOENT: no such file or directory, open 'C:\Users\{username}\My App\package.json'"
        response = client.post("/api/fix", json={"error": text})
        assert response.status_code == 200
        assert response.json() == fix
    mock_gemini.assert_called_once_with("npm_package_json_missing", None)
    with closing(sqlite3.connect(database_path)) as connection:
        assert connection.execute("SELECT lookup_key FROM saved_fixes").fetchall() == [
            ("npm_package_json_missing",)
        ]


@pytest.mark.parametrize("supported", [True, False], ids=["supported", "unsupported"])
def test_input_over_5000_characters(client, mock_gemini, database_path, fix, supported):
    # Characterize long pastes; the design specifies no maximum input length.
    text = "context " * 700 + "\n" + ("pip is not recognized" if supported else "unknown issue")
    assert len(text) > 5000
    response = client.post("/api/fix", json={"error": text})
    if supported:
        assert response.status_code == 200
        assert response.json() == fix
        mock_gemini.assert_called_once_with("pip_not_recognized", None)
        assert database.read_fix("pip_not_recognized") == fix
    else:
        assert response.status_code == 422
        assert response.json()["code"] == "unsupported_error"
        mock_gemini.assert_not_called()
        assert not database_path.exists()


@pytest.mark.parametrize("text", [
    "<script>alert(1)</script>",
    "<h1>pip is not recognized</h1>",
    "ModuleNotFoundError: No module named '<script>alert(1)</script>'",
])
def test_html_only_input_is_unsupported(client, mock_gemini, database_path, text):
    # Markup alone and invalid module details cannot become a supported fix.
    response = client.post("/api/fix", json={"error": text})
    assert response.status_code == 422
    assert response.json()["code"] == "unsupported_error"
    assert "<script>" not in response.text
    mock_gemini.assert_not_called()
    assert not database_path.exists()


def test_script_context_is_not_sent_to_gemini(client, mock_gemini, fix):
    # Extra script text around one valid diagnostic is excluded from AI input.
    response = client.post("/api/fix", json={
        "error": "<script>alert(1)</script>\npip is not recognized",
    })
    assert response.status_code == 200
    assert response.json() == fix
    mock_gemini.assert_called_once_with("pip_not_recognized", None)


def test_dotted_capitalized_module_preserves_key(client, mock_gemini, database_path, fix):
    # Python's case-sensitive dotted names stay distinct through API and SQLite.
    for module in ["MyPackage.Tools", "mypackage.tools", "MyPackage.Tools"]:
        response = client.post("/api/fix", json={
            "error": f"ModuleNotFoundError: No module named '{module}'",
        })
        assert response.status_code == 200
        assert response.json() == fix
    assert [call.args for call in mock_gemini.call_args_list] == [
        ("python_module_missing", "MyPackage.Tools"),
        ("python_module_missing", "mypackage.tools"),
    ]
    with closing(sqlite3.connect(database_path)) as connection:
        keys = connection.execute("SELECT lookup_key FROM saved_fixes ORDER BY lookup_key").fetchall()
    assert keys == [
        ("python_module_missing:MyPackage.Tools",),
        ("python_module_missing:mypackage.tools",),
    ]


def test_gemini_failure_then_success(client, mock_gemini, database_path, fix):
    # A failed first request leaves no row; retry generates and then caches a fix.
    mock_gemini.side_effect = [gemini.GeminiUnavailable(), fix]
    first = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert first.status_code == 503
    assert first.json() == {
        "code": "gemini_unavailable",
        "message": "We could not get a fix right now. Please try again in a moment.",
    }
    with closing(sqlite3.connect(database_path)) as connection:
        assert connection.execute("SELECT COUNT(*) FROM saved_fixes").fetchone()[0] == 0
    second = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert second.status_code == 200
    assert second.json() == fix
    assert database.read_fix("pip_not_recognized") == fix
    third = client.post("/api/fix", json={"error": "pip is not recognized"})
    assert third.status_code == 200
    assert third.json() == fix
    assert mock_gemini.call_count == 2
    assert all(call.args == ("pip_not_recognized", None) for call in mock_gemini.call_args_list)
