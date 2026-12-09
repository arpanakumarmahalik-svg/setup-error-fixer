from pathlib import Path
import re

import pytest

from app.errors import normalize_error
from scripts import review_samples


@pytest.fixture(autouse=True)
def prevent_generation(monkeypatch):
    # These tests must never run the collector or call Gemini.
    def unexpected_call(*args, **kwargs):
        # Fail immediately if a formatting test accidentally asks for a fix.
        pytest.fail("Sample collection is reserved for the user's manual run.")

    monkeypatch.setattr(review_samples, "generate_fix", unexpected_call)


@pytest.mark.parametrize("case_id, example", review_samples.SAMPLES)
def test_sample_matches_build_notes(case_id, example):
    # Each sample must be the documented first example and normalize correctly.
    notes = (Path(__file__).resolve().parents[1] / "docs" / "04-build-notes.md").read_text(encoding="utf-8")
    rows = [line for line in notes.splitlines() if line.startswith("| `")]
    documented = {re.findall(r"`([^`]+)`", row)[0]: re.findall(r"`([^`]+)`", row)[1] for row in rows}
    assert len(review_samples.SAMPLES) == len(documented) == 10
    assert {case for case, _ in review_samples.SAMPLES} == set(documented)
    assert documented[case_id] == example
    normalized = normalize_error(example)
    assert normalized.case_id == case_id
    assert "/home/sam" not in (normalized.detail or "")


def test_format_sample_has_numbered_steps_and_final_check():
    # Preserve every fix field and safely display HTML-like generated text.
    fix = {
        "explanation": "The command <pip> was not found.",
        "steps": ["Open Command Prompt.", "Run this command:\npy -m pip --version"],
        "final_check": "A version means it worked. <script>alert(1)</script>",
    }
    text = review_samples.format_sample("pip_not_recognized", fix)
    assert "## `pip_not_recognized`" in text
    assert "The command &lt;pip&gt; was not found." in text
    assert "1. Open Command Prompt.\n2. Run this command:\n   py -m pip --version" in text
    assert "**Check that it worked**\n\nA version means it worked." in text
    assert "&lt;script&gt;" in text
    assert "<script>" not in text


def test_format_sample_records_failure_without_inventing_fix():
    # A failed case remains visible without fabricated steps or exception text.
    text = review_samples.format_sample("pip_not_recognized", None)
    assert "## `pip_not_recognized`" in text
    assert "Gemini did not return a fix." in text
    assert "1. " not in text
    assert "**Check that it worked**" not in text
