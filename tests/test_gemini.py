import json
from pathlib import Path
from unittest.mock import MagicMock

import httpx
import pytest

from app import gemini
from app.errors import normalize_error


@pytest.fixture(autouse=True)
def mock_api(monkeypatch):
    # Replace the SDK client in every test so no request can reach Gemini.
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "test-model")
    factory = MagicMock()
    monkeypatch.setattr(gemini.genai, "Client", factory)
    return factory


@pytest.fixture
def api(mock_api):
    # Access the mocked client returned by the SDK's context manager.
    return mock_api.return_value.__enter__.return_value.models.generate_content


@pytest.fixture
def fix():
    # Use a complete fix with the same fields the page will receive.
    return {
        "explanation": "Command Prompt cannot find pip.",
        "steps": ["Open Command Prompt and run py -m pip --version."],
        "final_check": "Check that a pip version appears.",
    }


def test_valid_reply(api, mock_api, fix):
    # Use environment configuration, a finite timeout, and the exact prompt.
    api.return_value.text = json.dumps(fix)
    assert gemini.generate_fix("pip_not_recognized", None) == fix
    assert mock_api.call_args.kwargs["api_key"] == "test-key"
    assert mock_api.call_args.kwargs["http_options"].timeout == 15_000
    kwargs = api.call_args.kwargs
    assert kwargs["model"] == "test-model"
    assert json.loads(kwargs["contents"]) == {"case_id": "pip_not_recognized", "detail": None}
    design = (Path(__file__).resolve().parents[1] / "docs" / "03-design.md").read_text(encoding="utf-8")
    prompt_section = design.split("## 5. Gemini system prompt")[1]
    expected_prompt = prompt_section.split("```text\n")[1].split("\n```")[0]
    assert kwargs["config"].system_instruction == expected_prompt
    assert kwargs["config"].response_mime_type == "application/json"
    mock_api.return_value.__exit__.assert_called_once()


@pytest.mark.parametrize("failure", [httpx.ReadTimeout("timed out"), RuntimeError("API rejected request")])
def test_api_failure(api, failure):
    # Both timeouts and API errors become the same public exception.
    api.side_effect = failure
    with pytest.raises(gemini.GeminiUnavailable, match="^We could not get a fix right now"):
        gemini.generate_fix("pip_not_recognized", None)


@pytest.mark.parametrize("reply", ["not JSON", '```json\n{}\n```', None])
def test_invalid_json(api, reply):
    # Invalid JSON, Markdown wrappers, and absent text are unavailable fixes.
    api.return_value.text = reply
    with pytest.raises(gemini.GeminiUnavailable):
        gemini.generate_fix("pip_not_recognized", None)


@pytest.mark.parametrize("field", ["explanation", "steps", "final_check"])
def test_missing_field(api, fix, field):
    # Every field must be present before the reply can be returned or saved.
    del fix[field]
    api.return_value.text = json.dumps(fix)
    with pytest.raises(gemini.GeminiUnavailable):
        gemini.generate_fix("pip_not_recognized", None)


@pytest.mark.parametrize("changes", [
    {"steps": []}, {"steps": ["step"] * 6}, {"steps": "step"},
    {"steps": [" "]}, {"steps": [1]}, {"steps": [None]},
    {"explanation": "\n "}, {"explanation": 1},
    {"final_check": " "}, {"final_check": None}, {"extra": "unexpected"},
])
def test_invalid_fix_fields(api, fix, changes):
    # Enforce the step limit, string types, nonblank values, and exact keys.
    api.return_value.text = json.dumps({**fix, **changes})
    with pytest.raises(gemini.GeminiUnavailable):
        gemini.generate_fix("pip_not_recognized", None)


@pytest.mark.parametrize("reply", [[], "answer", None, 1])
def test_reply_must_be_object(api, reply):
    # Valid JSON is still invalid unless its outer value is an object.
    api.return_value.text = json.dumps(reply)
    with pytest.raises(gemini.GeminiUnavailable):
        gemini.generate_fix("pip_not_recognized", None)


def test_five_steps_allowed(api, fix):
    # Accept the upper boundary of the design's one-to-five-step limit.
    fix["steps"] *= 5
    api.return_value.text = json.dumps(fix)
    assert gemini.generate_fix("pip_not_recognized", None) == fix


@pytest.mark.parametrize("setting", ["GEMINI_API_KEY", "GEMINI_MODEL"])
@pytest.mark.parametrize("value", ["", "  "])
def test_missing_configuration(monkeypatch, mock_api, setting, value):
    # Missing settings fail clearly without creating a network client.
    monkeypatch.setenv(setting, value)
    with pytest.raises(gemini.GeminiUnavailable):
        gemini.generate_fix("pip_not_recognized", None)
    mock_api.assert_not_called()


@pytest.mark.parametrize(("paste", "expected"), [
    ("C:\\Users\\Ana> pip is not recognized", {"case_id": "pip_not_recognized", "detail": None}),
    ("ModuleNotFoundError: No module named 'PIL.Image'", {"case_id": "python_module_missing", "detail": "PIL.Image"}),
    ("ERROR: No matching distribution found for requests==999.0", {"case_id": "pip_no_distribution", "detail": "requests==999.0"}),
    ("ENOENT: no such file or directory, open '/home/ana/project/package.json'", {"case_id": "npm_package_json_missing", "detail": None}),
])
def test_only_case_and_detail_sent(api, fix, paste, expected):
    # Neither the original diagnostic nor private paths enter the API input.
    api.return_value.text = json.dumps(fix)
    normalized = normalize_error(paste)
    gemini.generate_fix(normalized.case_id, normalized.detail)
    assert json.loads(api.call_args.kwargs["contents"]) == expected
