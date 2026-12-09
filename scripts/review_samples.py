"""Run manually to collect one real Gemini fix per supported case.

From the project folder: .venv/Scripts/python.exe scripts/review_samples.py
This makes ten real Gemini calls and replaces docs/07-sample-fixes.md.
"""

from html import escape
from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.errors import normalize_error
from app.gemini import GeminiUnavailable, generate_fix


# Use the first example for each of the ten rows in docs/04-build-notes.md.
SAMPLES = [
    ("python_not_recognized", "'python' is not recognized as an internal or external command"),
    ("python_module_missing", "ModuleNotFoundError: No module named 'requests'"),
    ("pip_not_recognized", "'pip' is not recognized as an internal or external command"),
    ("pip_no_distribution", "ERROR: No matching distribution found for requests==999.0"),
    ("git_not_recognized", "'git' is not recognized as an internal or external command"),
    ("git_not_repository", "fatal: not a git repository"),
    ("node_command_missing", "node: command not found"),
    ("npm_package_json_missing", "ENOENT: no such file or directory, open '/home/sam/my-app/package.json'"),
    ("vscode_command_missing", "code: command not found"),
    ("vscode_select_python", "Select Python Interpreter"),
]


def format_sample(case_id: str, fix: dict | None) -> str:
    # Show each case with numbered steps, or a safe message for a failed call.
    lines = [f"## `{case_id}`", ""]
    if fix is None:
        lines += ["Gemini did not return a fix. Check the configuration or service and try again.", ""]
    else:
        lines += ["**What happened**", "", escape(fix["explanation"]), "", "**Steps to fix it**", ""]
        for number, step in enumerate(fix["steps"], start=1):
            lines.append(f"{number}. " + escape(step).replace("\n", "\n   "))
        lines += ["", "**Check that it worked**", "", escape(fix["final_check"]), ""]
    return "\n".join(lines) + "\n"


def main() -> int:
    # Call the real function once per normalized example and save every result.
    report_path = PROJECT_ROOT / "docs" / "07-sample-fixes.md"
    failed = False
    with report_path.open("w", encoding="utf-8") as report:
        report.write(
            "# Stage 6: Real Gemini sample fixes\n\n"
            "Status: awaiting human review. These are real Gemini results, not approved fixes.\n\n"
            "One example per case from docs/04-build-notes.md was normalized before calling "
            "app/gemini.py. SQLite was not used. Failed calls are recorded without retries.\n\n"
            "For every case, check simple English, one to five numbered steps, commands for "
            "the right operating system or labeled alternatives, safe instructions, and a "
            "final check with an action and an observable success result.\n\n"
        )
        for case_id, example in SAMPLES:
            normalized = normalize_error(example)
            try:
                fix = generate_fix(normalized.case_id, normalized.detail)
            except GeminiUnavailable:
                fix = None
                failed = True
            section = format_sample(case_id, fix)
            print(section, end="")
            report.write(section)
            report.flush()
    print(f"Saved results to {report_path}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
