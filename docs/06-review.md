# Stage 6: Review — Task 2.9

Date: 2026-12-09. Followed AGENTS.md and docs/03-design.md where it takes precedence over the plan. Read the plan, design, build notes, test report, all six source files in app/ (including the empty __init__.py and the HTML page), and all four existing test files.

No code blockers or missing function comments were found. No app files were changed. The minor findings below are left unchanged because this task permits only blocker fixes and missing function comments. Real Gemini sample review remains pending.

## Findings

| File | Issue | Severity (blocker / minor) | What to do |
| --- | --- | --- | --- |
| app/main.py | The home() comment still calls the finished page a placeholder. | minor | Update the wording in a later documentation cleanup. The function already has an explanatory comment, so leave it unchanged in this task. |
| app/database.py | _row_to_fix() assumes saved steps_json is valid JSON. If someone edits or damages a stored row, decoding can raise JSONDecodeError, which the endpoint does not translate to database_unavailable. | minor | Consider handling invalid saved rows as database failures in a later task. Normal app writes encode validated Gemini steps, so this requires damaged or externally edited data. |

## Code and security checks

| File | Review result |
| --- | --- |
| app/__init__.py | Empty package marker; no functions or secrets. |
| app/errors.py | All handwritten functions have comments. Only recognized case IDs and validated module/package details leave normalization. Paths and shell prompts are cleaned; raw pasted text is neither returned for storage nor sent to Gemini. Mixed-error and HTML-input regression tests pass. |
| app/database.py | Functions have comments. Lookup keys and fix values use SQL parameters. Saves use one transaction, connections close, and competing saves retain the first answer. Only keys and completed fixes are stored. The damaged-row edge case is listed above. |
| app/gemini.py | Functions have comments. Configuration comes from the environment via dotenv. The system prompt matches the design; only case ID/detail are sent. A finite timeout is configured, replies require exactly three fields and one to five steps, and failures expose only a generic message. No API key is hardcoded. |
| app/main.py | Functions have comments. Strict string validation, clear API errors, cache-before-Gemini flow, no generation after a database read failure, and no saving after Gemini failure are covered. No explicit logging of user text was found. The stale comment is listed above. |
| app/templates/index.html | The submit function has a comment. Replies and messages use textContent and DOM elements, with an ordered list for numbered steps. No innerHTML, eval, external scripts, or explicit logging of pasted text were found. This is source review; browser execution remains unverified as reported in Stage 5. |

Secret checks:

- `git check-ignore -v .env` reported `.gitignore:1:.env`; `git ls-files -- .env` returned no files. `.env` is ignored and untracked.
- `git log --all --format="%h" -- .env` returned no commits touching that path.
- The requested `git log --all -S "AIza" --format="%h" --no-patch` returned no commits.
- Filename-only `git grep` searches found no Google/Gemini, OpenAI-style, GitHub-token, or AWS-access-key patterns in tracked files or in any of the 13 reachable commits. Searches excluded the current `.env` path; the required history search above included all paths. No matching secret values were printed.
- `.env` was not opened or printed. Every pytest process used `PYTHON_DOTENV_DISABLED=1`, which prevents the app's import-time dotenv loading during this review.

## Verification

- Initial sandboxed baseline: 87 passed and 45 setup errors, caused by denied access to the configured .pytest_tmp directory. These were infrastructure errors, not app assertion failures.
- Approved baseline retry: **132 passed**, one pre-existing pytest cache warning, in 9.03 seconds.
- Added scripts/review_samples.py and 12 offline tests in tests/test_review_samples.py. Tests check all ten examples against the first example in each build-notes row, normalization, numbered report formatting, HTML escaping, and a failure marker. They import the module and test its data/formatter only; they never call main() or the collector's Gemini function.
- Ran pytest after adding the script/tests: **144 passed**. Fixed a docstring escape-sequence warning and reran: **144 passed**, one pre-existing pytest cache warning, in 8.29 seconds. No original test was weakened, removed, or skipped.
- After writing the review documents and evidence: **144 passed**, one pre-existing pytest cache warning, in 7.82 seconds.
- The collector was not executed, no real Gemini calls were made, and no sample answer is claimed as reviewed. Existing app source and tests remain unchanged. Git whitespace validation is recorded in EVIDENCE.md.

## Pending real sample review

The user must run the following from the repository folder with their local Gemini configuration:

```powershell
.venv\Scripts\python.exe scripts/review_samples.py
```

The script normalizes one documented example for each of the ten cases, calls the real app/gemini.py generate_fix() once per example without using SQLite, prints the case ID and fix, and replaces docs/07-sample-fixes.md with all results. GeminiUnavailable failures are recorded with a safe message; remaining cases continue without retries, and the script exits with status 1 if any case failed. Successful collection exits with status 0.

Review every generated answer for simple English, one to five numbered actions, exact commands, safe steps, and a final check that states both what to do and what success looks like. The python/pip/git not-recognized cases need Windows Command Prompt instructions. The npm sample has a Unix-style path. For the other cases, confirm the shell/OS fit, with labeled alternatives when needed; a shell message alone does not distinguish macOS from Linux. Check the exact requests module and requests==999.0 requirement in their respective examples, without guessing a replacement version.

Task 2.9's real-answer quality and operating-system review is still open until the user generates and reviews these samples. Deployment and automation were not started.
