# Codex Evidence Pack

## Stage 1: Understand
- Prompt: Read AGENTS.md and README.md. List ten beginner setup errors, describe who encounters them and when, write three user stories, and define the scope of a three-day build. Save the result in docs/01-understand.md and do not write app code.
- What Codex did: Wrote the Understand-stage document with ten setup cases across the requested tools, an audience description, three user stories, and an in-scope and out-of-scope list.
- Model / effort: GPT-6 Codex. The effort setting was unavailable.
- Why this model/effort: Used the session's assigned model for repository reading and a short documentation task.
- Screenshot:

## Stage 2: Plan
- Prompt: Read `AGENTS.md`, `README.md` and `docs/01-understand.md`. Break the project into ordered tasks under one hour each and state their dependencies. Split them into Day 2 (Build, Test, Review) and Day 3 (Deploy, Automate, Submit). List the three biggest risks and one simple fix for each. Write a Definition of Done checklist. Save the plan in `docs/02-plan.md` and update this evidence log. Do not write app code.
- What Codex did: Wrote `docs/02-plan.md` with 15 tasks, time estimates, dependencies, three risk mitigations, and a Definition of Done checklist. Updated this evidence entry. No app code was written.
- Model / effort: GPT-6 Codex. The effort setting was unavailable.
- Why this model/effort: Used the session's assigned model to turn the agreed scope into a two-day plan.
- Screenshot:

## Stage 3: Design
- Prompt: Read `AGENTS.md`, `README.md`, `docs/01-understand.md`, and `docs/02-plan.md`. Show the full planned app tree, define each endpoint and its request and response bodies, design the SQLite table and lookup key, specify error normalization, write the exact Gemini system prompt, sketch the page, and list failures and user messages. Save the design in `docs/03-design.md` and update this evidence log. Do not write app code.
- What Codex did: Wrote `docs/03-design.md` with the planned file tree, two endpoints, the SQLite schema, normalization and matching rules for all ten cases, the Gemini system prompt, the page layout, and user-facing error messages. Updated this evidence entry. No app code was written.
- Model / effort: GPT-6 Codex. The effort setting was unavailable.
- Why this model/effort: Used the session's assigned model to turn the agreed scope and plan into a design for implementation.
- Verification: Checked the seven design sections and ran Git's whitespace check. This stage has no app tests, and pytest is not installed in the local Python environment.
- Screenshot:

## Stage 4: Build

### Gate 1: Tasks 2.1 and 2.2

- Prompt:
  > Read AGENTS.md, README.md and all files in docs/.
  > Stage: Build. Do tasks 2.1 and 2.2 from docs/02-plan.md only.
  >
  > Task 2.1:
  > - Write docs/04-build-notes.md with a table that maps each of the 10 supported cases (case IDs from docs/03-design.md) to the example error messages the app should recognize. Include both the full and the short form for the Windows cases.
  >
  > Task 2.2:
  > - Create the folder structure from docs/03-design.md (app/, tests/, data/).
  > - Create requirements.txt (fastapi, uvicorn, google-genai, python-dotenv, pytest, httpx).
  > - Create .gitignore (ignore .env, data/*.db, __pycache__, .venv, .pytest_cache).
  > - Create .env.example with GEMINI_API_KEY=your_key_here, GEMINI_MODEL= and DATABASE_PATH=data/fixes.db.
  > - Create app/main.py with a FastAPI app (docs and openapi routes disabled) and GET / that returns a simple placeholder page from app/templates/index.html.
  > - Create tests/test_app.py with one test that checks GET / returns 200.
  > - Create a virtual environment in .venv, install requirements, and run pytest.
  >
  > Keep the code simple, with short comments on each function.
  > Do not build the fix endpoint, database or Gemini code yet.
  > Update EVIDENCE.md under "Stage 4: Build" with this prompt, result, model and effort.
- What Codex did: Read the project instructions, README, and all existing docs. Mapped the ten design case IDs to example messages, including full and short Windows forms. Created the app, templates, tests, and data folders (with data/.gitkeep), the six requested dependencies, ignore rules, sample environment configuration, and the placeholder GET / page. Disabled docs, ReDoc, and OpenAPI routes. Added one root-page test and created .venv. Deferred later-task modules and features.
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were unavailable.
- Why this model/effort: Used the session's assigned model for the small documentation and FastAPI scaffold tasks.
- Verification: Installed requirements successfully in .venv (Python 3.14.3). Ran `.venv\Scripts\python.exe -m pytest`: 1 passed in 3.82s. Git whitespace check passed. Initial sandboxed pip download was blocked by network permissions; the approved retry succeeded.
- Screenshot:

### Gate 2: Tasks 2.3 and 2.4

- Prompt:
  > Read AGENTS.md, docs/02-plan.md, docs/03-design.md and docs/04-build-notes.md.
  > If the plan and design disagree, follow docs/03-design.md.
  > Stage: Build. Do tasks 2.3 and 2.4 only.
  >
  > Task 2.3 (app/errors.py):
  > - Write a function that cleans the pasted text and recognizes one of the
  >   10 case IDs, following section 4 "Error normalization" of docs/03-design.md.
  > - Hide Windows and Linux/macOS paths as <path> (keep package.json).
  >   Keep it simple. Do not over-engineer the path rules.
  > - Return the case ID and the detail (module name or package requirement)
  >   and a lookup key built from them.
  > - Blank input, unsupported errors and multiple different errors must raise
  >   clear, separate exceptions (empty_input, unsupported_error).
  > - Write tests/test_errors.py: one test for each of the 10 cases (full and
  >   short form for the Windows cases), blank input, an unsupported error,
  >   and two requests with different usernames in the path giving the same key.
  >
  > Task 2.4 (app/database.py):
  > - Create the saved_fixes table exactly as in section 3 of docs/03-design.md.
  > - Add functions to read a saved fix and save a fix. Use parameterized queries
  >   and save in one transaction.
  > - Use DATABASE_PATH from the environment. Create the folder if it is missing.
  > - Write tests/test_database.py using a temporary database file: save and read
  >   a fix, read a missing fix, and reopen the database and read it again.
  >
  > Run pytest after each small change. All tests must pass.
  > Do not build Gemini code or the /api/fix endpoint yet.
  > Update EVIDENCE.md under "Stage 4: Build" by adding this prompt, result,
  > model and effort for Gate 2. Keep the Gate 1 entry.
- What Codex did: Added `app/errors.py` with `normalize_error`, a result containing the case ID, safe detail, and lookup key, and separate `empty_input` and `unsupported_error` exceptions using the design's messages. Added simple path and shell-prompt cleanup, all ten diagnostic patterns, case-sensitive module details, usable pip requirements, generic pip fallback, and rejection of conflicting diagnostics. Added `app/database.py` with the exact four-column schema, environment-based path selection (default `data/fixes.db`), automatic folder creation, parameterized reads and saves, and one transaction per save. Duplicate keys return the first saved fix. Added tests using temporary database files. Kept the existing app and Gate 1 entry; no Gemini integration or fix endpoint was added.
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were unavailable.
- Why this model/effort: Used the session's assigned model for the two scoped Python modules, their regression tests, and the evidence update.
- Verification: The plain `pytest` command was unavailable on PATH, so all test runs used `.venv\Scripts\python.exe -m pytest`. The baseline passed (1 test). Ran the suite after each small implementation change; an initial path-cleanup failure was corrected and retested. Final suite: 63 passed. Coverage includes all ten cases, full and short Windows forms, blank and unsupported input, mixed errors, private paths sharing a key, module spelling, package details, SQLite schema, save/read/miss/reopen, duplicate keys, SQL-looking text, rollback after a failed save, and the default path. Git whitespace check passed.
- Screenshot:

## Stage 5: Test
- Prompt:
- What Codex did:
- Model / effort:
- Why this model/effort:
- Verification:
- Screenshot:

## Stage 6: Review
- Prompt:
- What Codex did:
- Model / effort:
- Why this model/effort:
- Verification:
- Screenshot:
