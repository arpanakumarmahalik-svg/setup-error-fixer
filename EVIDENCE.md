# Codex Evidence Pack

## Lifecycle summary

This table uses only the existing stage entries and docs/. Models are copied as recorded; exact variants were unavailable. Effort is **not recorded** for every stage. Screenshot UI labels have not been used to infer settings.

| Stage | What Codex did | Model and effort used | Why | Evidence (doc or screenshot file) |
| --- | --- | --- | --- | --- |
| Understand | Documented ten setup cases, audience, three user stories and scope. | GPT-6 Codex; effort: not recorded | Assigned session model for repository reading and short documentation. | [Understand](docs/01-understand.md) |
| Plan | Wrote 15 ordered tasks with estimates, dependencies, three risks and Definition of Done. | GPT-6 Codex; effort: not recorded | Turn agreed scope into a two-day plan. | [Plan](docs/02-plan.md) |
| Design | Defined file tree, endpoints, SQLite schema, normalization, Gemini prompt, page and failures. | GPT-6 Codex; effort: not recorded | Turn scope and plan into an implementation design. | [Design](docs/03-design.md) |
| Build | Built scaffold, matcher, database, Gemini integration, fix endpoint and single-page interface; added tests. Final Build suite: 121 passed. | GPT-6 Codex; effort: not recorded | Complete scoped Build tasks and regression tests. | [Build notes](docs/04-build-notes.md); Stage 4 entries below |
| Test | Added seven endpoint test functions (11 cases), ran tests and reported coverage gaps. Final Test suite: 132 passed; Codex browser checks were blocked. | GPT-6 Codex; effort: not recorded | Verify requested scenarios and report gaps without app changes. | [Test report](docs/05-test-report.md) |
| Review | Reviewed source/security/comments; documented two minor findings; created sample collector and 12 offline tests. Suite: 144 passed. Codex did not run the real collector. | GPT-6 Codex; effort: not recorded | Perform scoped review and provide a manual review tool. | [Review](docs/06-review.md); [samples, awaiting human review](docs/07-sample-fixes.md) |
| Deploy | Prepared Render plan, checked dependencies, added explicit Pydantic, checked local GET / and updated README. Recorded the user's deployment and manual results; Codex did not deploy. | GPT-6 Codex; effort: not recorded | Prepare deployment, document limits and record user results. | [Deploy plan](docs/08-deploy-plan.md); [live app](screenshots/live-working.png); [Render](screenshots/render-live.png) |
| Automate | Added push/PR tests and badge; fixed pytest imports with pythonpath and python -m pytest. Local suite: 144 passed. Recorded existing SQLite fix reuse. | GPT-6 Codex; effort: not recorded | Automate checks and diagnose the first CI collection failure. | Stage 8 entries in this document: workflow, fix and verification |

**User work, not Codex work:** The user manually deployed to Render and reported browser checks for a pip fix, faster repeat, blank input and unsupported input. Codex recorded these reports and ran local automated tests. The real sample collector was assigned to the user; the later ten-of-ten note does not identify its reviewer and conflicts with the sample document's pending status. It is not Codex-verified approval.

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

### Gate 3: Tasks 2.5 and 2.6

- Prompt:
  > Read AGENTS.md, docs/02-plan.md, docs/03-design.md and docs/04-build-notes.md.
  > If the plan and design disagree, follow docs/03-design.md.
  > Stage: Build. Do tasks 2.5 and 2.6 only.
  >
  > Task 2.5 (app/gemini.py):
  > - Read GEMINI_API_KEY and GEMINI_MODEL from the environment (python-dotenv).
  > - Send the exact system prompt from section 5 of docs/03-design.md.
  > - Send only the case ID and the extracted detail as input. Never send the
  >   original pasted text or any local path.
  > - Set a request timeout.
  > - Parse the reply as JSON. Accept only an object with "explanation" (nonblank
  >   string), "steps" (1 to 5 nonblank strings) and "final_check" (nonblank string).
  > - Any timeout, API error or invalid reply must raise one clear exception
  >   (GeminiUnavailable).
  > - Write tests/test_gemini.py. Mock the API. Test: a valid reply, a timeout,
  >   invalid JSON, a missing field, and an empty steps list.
  >   Tests must never call the real Gemini API.
  >
  > Task 2.6 (app/main.py):
  > - Add POST /api/fix with the request and response shapes from section 2
  >   of docs/03-design.md.
  > - Flow: validate input, normalize and match the case, look in SQLite first,
  >   on a miss call Gemini, save only complete successful fixes, return the fix.
  > - Failures return JSON {"code": ..., "message": ...} with the HTTP status and
  >   exact messages from section 7 of docs/03-design.md
  >   (empty_input, invalid_request, unsupported_error, gemini_unavailable,
  >   database_unavailable).
  > - A database read failure must stop the request before calling Gemini.
  > - Update tests/test_app.py with a temporary database and mocked Gemini:
  >   a successful fix, the same error twice (the second call must not call Gemini),
  >   blank input, an unsupported error, invalid request body, Gemini failure
  >   (nothing is saved), and database failure.
  >
  > Run pytest after each small change. All tests must pass.
  > Do not change the HTML page yet.
  > Update EVIDENCE.md under "Stage 4: Build" with this prompt, result,
  > model and effort for Gate 3. Keep the earlier entries.
- What Codex did: Added `app/gemini.py` using python-dotenv and the environment's Gemini key and model, the exact design system prompt, a 15-second request timeout, and JSON input containing only the normalized case ID and extracted detail. Added strict validation for exactly the three required response fields, nonblank strings, and one to five steps. Configuration failures, timeouts, API errors, and invalid replies raise `GeminiUnavailable`. Added `POST /api/fix` with strict string input validation, normalization, SQLite lookup before Gemini, successful-fix saving, and the exact error statuses and messages. Database read failures stop before Gemini; failed writes return the database error. Added mocked Gemini tests and temporary-database endpoint tests. Kept the HTML page and all earlier evidence entries unchanged.
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were unavailable.
- Why this model/effort: Used the session's assigned model for the two scoped Build tasks, their automated tests, and the evidence update.
- Verification: Ran `.venv\Scripts\python.exe -m pytest` after each small code change. Baseline: 63 passed. The initial Gemini tests caught a test selecting the folder-tree text block instead of section 5's prompt; corrected that extraction and reran: 96 passed. After endpoint integration: 121 passed in 10.83s. Tests cover the exact prompt, environment settings, timeout configuration, valid and invalid JSON replies, missing and extra fields, blank and mistyped values, step limits, safe case/detail input, cache reuse, separate module keys, every specified API error, no saved row after Gemini failure, no Gemini call after database read failure, rollback on save failure, and returning the first saved fix. API clients are mocked; no real Gemini API calls were made. Git whitespace check passed.
- Screenshot:

### Gate 4: Task 2.7

- Prompt:
  > Read AGENTS.md, docs/03-design.md (sections 6 and 7) and app/main.py.
  > Stage: Build. Do task 2.7 only.
  >
  > Replace the placeholder in app/templates/index.html with the real page.
  > Put the HTML, CSS and JavaScript in this one file. Do not use any external
  > libraries, fonts or CDN links.
  >
  > The page must have:
  > - The title "Setup Error Fixer" and a short line: "Paste one setup error and get simple steps to fix it."
  > - A label and a multiline text box ("Paste one setup error"), and a "Get fix" button.
  > - On submit: clear the old result and message, show "Looking for a fix...",
  >   and disable the button until the request ends.
  > - Send the text to POST /api/fix as JSON {"error": "..."}.
  > - On success: show three parts - "What happened" (explanation),
  >   "Steps to fix it" (an HTML ordered list, one item per step) and
  >   "Check that it worked" (final_check).
  > - On failure: show the "message" from the JSON error body.
  >   If the browser cannot reach the app, show:
  >   "We could not reach the app. Check your connection and try again."
  > - Blank input: show "Paste a setup error first." and put the cursor back
  >   in the text box. Do not send a request.
  > - Keep the pasted text in the box after a failure.
  > - Show all text with textContent, never innerHTML, so the page is safe.
  > - Make it clean and simple, readable on a phone, with a light and clear layout.
  >
  > Update tests/test_app.py: check that GET / returns 200 and contains
  > the title, the text box and the "Get fix" button.
  > Run pytest. All tests must pass.
  > Do not change the backend logic.
  > Update EVIDENCE.md under "Stage 4: Build" with this prompt, result,
  > model and effort for Gate 4. Keep the earlier entries.
- What Codex did: Replaced the placeholder with a responsive, self-contained page using inline CSS and JavaScript, system fonts, a labeled textarea, and the requested submit button. Added loading and disabled-button states, blank-input focus handling, JSON submission, API and connection messages, and the three success sections with an ordered list. Response values use textContent. Pasted input remains available after failures. Updated the root-page test to check the title, textarea, label, and button. Backend logic and earlier evidence entries were preserved.
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were unavailable.
- Why this model/effort: Used the session's assigned model for the scoped single-file page, root-page test, and evidence update.
- Verification: Ran `.venv\Scripts\python.exe -m pytest`: 121 passed in 6.96s. Git whitespace check passed. Browser interactions were not tested by pytest.
- Screenshot:

## Stage 5: Test
- Prompt:
  > Read AGENTS.md, docs/02-plan.md (Definition of Done), docs/03-design.md
  > and all files in app/ and tests/.
  > Stage: Test. Do task 2.8 only.
  >
  > 1. Run the full pytest suite and report the result.
  > 2. Compare the tests against the Definition of Done in docs/02-plan.md.
  >    List any item that has no test.
  > 3. Add tests only (do not change files in app/) for these cases:
  >    - Input that has two different errors in one paste (must be unsupported_error)
  >    - The same error with different usernames in the path (same key)
  >    - A very long input (more than 5000 characters) and report what happens
  >    - Input with HTML or script text, such as <script>alert(1)</script>
  >    - A Python module name with dots and capital letters
  >    - Gemini failing on the first request, then working on the second
  >      (the first must not be saved)
  > 4. If a new test fails because of a real bug in the app, do NOT fix it.
  >    Keep the test, mark the failing result clearly, and report it.
  > 5. Write docs/05-test-report.md with a table: test name, what it checks,
  >    pass or fail, and notes. List all bugs found at the end.
  > Update EVIDENCE.md under "Stage 5: Test" with this prompt, result,
  > model and effort.
- What Codex did: Read all requested requirements and app/test sources. Added seven endpoint test functions (11 cases) for all six requested scenarios, using mocked Gemini and temporary SQLite files. Wrote docs/05-test-report.md with results for every test function, coverage gaps for all eight Definition of Done items, long-input observations, browser limitations and bugs found. No app/ files were changed. No app bug was demonstrated and no regression was skipped or marked xfail. Browser checks remain incomplete because browser access was unavailable and native Chrome fallback encountered user input followed by a minimized window. Stopped the temporary mocked local server.
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were not exposed in this session.
- Why this model/effort: Used the assigned session model for scoped regression tests and coverage reporting; did not change the model or effort setting.
- Verification: Initial sandboxed run: 87 passed, 34 temporary-directory setup errors. Approved baseline retry: 121 passed, one cache warning in 6.99s. First expanded run could not write optional JUnit XML, so reran without it. Final `.venv\Scripts\python.exe -m pytest`: 132 passed, one cache warning in 8.38s, exit code 0. Long supported paste (5,622 characters) returned 200; unsupported paste (5,614) returned 422. Final app diff was empty. Browser results are explicitly not claimed as passed.
- Screenshot: None; browser verification was blocked.

## Stage 6: Review
- Prompt:
  > Read AGENTS.md, docs/02-plan.md, docs/03-design.md, docs/05-test-report.md
  > and all files in app/ and tests/.
  > Stage: Review. Do task 2.9 only.
  >
  > 1. Code review: read every file in app/ and look for bugs, security problems
  >    (secrets, unsafe HTML, SQL, logging of user text), unclear code and
  >    missing function comments. Write findings in docs/06-review.md as a table:
  >    file, issue, severity (blocker / minor), and what to do.
  > 2. Fix only the blockers and missing function comments. Do not refactor
  >    or add features. Run pytest after each change. All tests must pass.
  > 3. Create scripts/review_samples.py. For each of the 10 example errors in
  >    docs/04-build-notes.md it must: normalize the error, call the real Gemini
  >    function from app/gemini.py once, and print the case ID and the fix.
  >    It must also write all results to docs/07-sample-fixes.md.
  >    Do NOT run this script yourself. Do NOT read or print .env.
  >    The user will run it.
  > 4. Check that .env is in .gitignore and that no API key appears in any
  >    tracked file or in the git history (search with git log -S "AIza").
  > 5. Update EVIDENCE.md under "Stage 6: Review" with this prompt, result,
  >    model and effort. Mention that real Gemini samples are still to be reviewed.
- What Codex did: Read every requested source and document, including the build notes. Wrote docs/06-review.md with a findings table and file-by-file security/comment review. Found no code blockers or missing function comments; left two minor findings unchanged and made no app changes. Added the manual ten-case Gemini sample collector and 12 offline tests for documented samples, normalization, report formatting and failure markers. Created docs/07-sample-fixes.md as an explicit pending placeholder, which the user's run will replace. Did not execute the collector entry point, make real Gemini calls, or open/print .env. Real Gemini samples are still to be generated and reviewed for accuracy, simple English, numbered steps, and operating-system fit. No Deploy or Automate work was done.
- Model / effort: GPT-6 Codex, the session's assigned model; the exact model variant and effort setting were not exposed.
- Why this model/effort: Used the assigned session model for the scoped code/security review, manual review tool and offline validation; did not select a different model or effort setting.
- Verification: Initial sandboxed baseline had 87 passes and 45 temporary-directory permission errors. Approved baseline retry: 132 passed, one cache warning, in 9.03s. After script/tests: 144 passed, including a docstring warning that was corrected. After that correction: 144 passed, one existing pytest cache warning, in 8.29s, exit code 0. After writing the review documents and evidence: 144 passed, one existing cache warning, in 7.82s. Each test process disabled dotenv loading with PYTHON_DOTENV_DISABLED=1; tests never called the collector entry point. Confirmed .env is ignored, untracked, and has no reachable path history. git log --all -S "AIza" returned no commits; filename-only key-pattern scans found no matches in tracked files or all 13 reachable commits. Git whitespace check passed, and app source/original tests have no diff. New files were also checked for trailing whitespace and final newlines.
- Screenshot: None; this task performed source review and offline pytest checks.
- Manual sample note (reviewer not recorded; not verified by Codex): Ran the real Gemini sample script. Reviewed 10 sample fixes. Result: 10 of 10 were good. Problems found: (write what you found, or "none"). This original claim remains unresolved because docs/07-sample-fixes.md says "awaiting human review" and the problems field is unfinished.

## Stage 7: Deploy

### Task 3.1: Preparation
- Prompt: Read AGENTS.md, docs/02-plan.md (Day 3), docs/03-design.md, README.md, requirements.txt, .env.example and app/main.py. Do task 3.1 only: write docs/08-deploy-plan.md for Render free hosting with the specified build/start commands, environment variable names and Python 3.14, SQLite location and free-host limits; start Uvicorn on port 8000, check GET / returns 200 and stop it without reading or printing .env; check all app imports against requirements and add missing packages; update README with app purpose, ten errors, local setup, tests, known limits and the pending live URL; run pytest; record prompt, result, model and effort in Stage 7 and add Stage 8 if missing. Do not change app code. Live deployment remains for later.
- Result: Created the deploy plan and rewrote README in simple English. Checked every Python import in app/: fastapi, pydantic, dotenv and google.genai map to FastAPI, Pydantic, python-dotenv and google-genai. Added pydantic explicitly; all other third-party packages were already listed. Standard-library and local imports need no packages. Uvicorn and test dependencies were already listed. No app code changed. Verified current free-host limits against https://render.com/docs/free. The free service cannot keep SQLite across restarts or sleep; this accepted limit is documented. Live deploy is still to be done. No automation was added.
- Model / effort: GPT-6 Codex; exact model variant and effort setting were not exposed.
- Reason: Used the assigned session model for the scoped deployment preparation and validation.
- Verification: Started uvicorn app.main:app --host 0.0.0.0 --port 8000 using the virtual environment; GET / returned 200, then stopped the server and confirmed its process was gone. Set PYTHON_DOTENV_DISABLED=1 for server and tests so .env was not loaded, read or printed. Initial sandbox tests hit temporary-file permission errors; approved retry completed with 144 passed, one existing pytest cache warning, in 34.66 seconds. Git diff whitespace check reported no errors. No live Gemini calls or live deployment were performed.

### Live deployment
- Prompt: Read README.md, docs/08-deploy-plan.md and EVIDENCE.md. Stage: Deploy. Record the live URL and idle-sleep note in README, add the user's manual deployment and test results here, and run pytest. Do not change app code.
- Result: The user deployed the app manually to a Render free web service at https://setup-error-fixer.onrender.com/. Codex did not deploy it. Updated README with the live URL and a note that the free host sleeps when idle, so the first visit can be slow.
- Build command: `pip install -r requirements.txt`, as in docs/08-deploy-plan.md.
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, as in docs/08-deploy-plan.md.
- User test results: The pip error gave a fix, repeating it was faster, and blank input and unsupported input showed the right messages.
- Screenshots: [Live app working](screenshots/live-working.png), [Render live service](screenshots/render-live.png).
- Model / effort: GPT-6 Codex; exact model variant and effort setting were not exposed.
- Reason: Used the assigned session model to document the user's deployment and run the existing tests without changing app code.
- Verification: Ran `.venv\Scripts\python.exe -m pytest` with dotenv loading disabled. The sandbox run had 99 passes and 45 temporary-file permission errors. The approved retry outside the sandbox passed all 144 tests in 10.92 seconds, with one existing pytest cache warning (exit code 0). No app code changed. Live test results above were reported by the user, not independently run by Codex.

## Stage 8: Automate

### Task 3.4: Automated tests
- Prompt: Read AGENTS.md, docs/02-plan.md (task 3.4), pytest.ini, requirements.txt, README.md and tests/. Stage: Automate; do task 3.4 only. Create .github/workflows/tests.yml for every push and pull request, with one ubuntu-latest job: checkout, Python 3.14, upgrade pip, install requirements.txt, run pytest. Check official release pages for current action majors. Set permissions: contents: read; use no secrets or API key. Run pytest locally without GEMINI_API_KEY, without reading or printing .env; fix only test setup if a test needs a real key or network. Add a Tests badge near the README top using git remote get-url origin. Update Stage 8 with prompt, result, model, effort and the SQLite reuse automation. Do not change app code.
- Result: Added the Tests workflow with the requested triggers, job, steps, Python version and read-only contents permission. No secrets or API keys were added. Added the linked README badge for arpanakumarmahalik-svg/setup-error-fixer, obtained from origin. Existing tests mock Gemini; no test setup or app changes were needed.
- Action versions: Used actions/checkout@v7 and actions/setup-python@v7 after checking https://github.com/actions/checkout/releases/latest (v7.0.1) and https://github.com/actions/setup-python/releases/latest (v7.1.0).
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were not exposed.
- Reason: Used the assigned session model for the scoped workflow, badge and offline test verification.
- Verification: Ran `.venv\Scripts\python.exe -m pytest` on Python 3.14.3 with GEMINI_API_KEY removed from the process environment and PYTHON_DOTENV_DISABLED=1 so .env was not loaded, read or printed. Existing unit tests supply dummy configuration only to mocked clients. Initial sandbox run: 99 passed and 45 temporary-directory permission errors. Approved retry outside the sandbox: 144 passed, one existing pytest cache warning, in 12.74 seconds (exit code 0). No real Gemini calls were needed. Git diff whitespace check passed. A hosted GitHub Actions run remains pending until these changes are pushed; no hosted passing run is claimed.
- Second automation: The app saves each completed fix in SQLite and automatically reuses it for repeat errors with the same lookup key, with no Gemini call.

### Fix the first failed Actions run
- Prompt: Inspect the workflow, pytest configuration, requirements and tests; reproduce the exit-code-2 import failure, fix test setup, run the full suite and record the result without reading .env or changing app code.
- Cause and fix: GitHub Actions stopped during collection with five `No module named 'app'` errors because plain pytest did not include the repository root on Python's import path. Added `pythonpath = .` to pytest.ini so both app and scripts imports resolve, and changed the workflow to `python -m pytest`. No app code, dependencies, secrets or API keys were added or changed.
- Verification: Before the fix, `.venv\Scripts\pytest.exe` reproduced all five collection errors locally. After the configuration change, all 144 tests passed with plain pytest (14.64 seconds). After the workflow change, `.venv\Scripts\python.exe -m pytest` also passed all 144 tests (12.64 seconds), exit code 0. The sandbox initially blocked temporary-directory access (99 passed, 45 permission errors); approved retries outside the sandbox passed with one existing cache warning. Runs used Python 3.14.3, removed GEMINI_API_KEY from the process environment and set PYTHON_DOTENV_DISABLED=1; .env was not read or printed and Gemini was mocked. A new hosted Actions run has not been verified.
- Model / effort: GPT-6 Codex; the exact model variant and effort setting were not exposed.
- Reason: Used the assigned session model to diagnose and verify the small test-configuration fix.

## Final audit

- Date: 2026-12-14.
- Prompt:
  > Read AGENTS.md, README.md, EVIDENCE.md, docs/ (all files), .github/workflows/tests.yml and list the screenshots/ folder.
  > Stage: Final audit. Do not change any app code.
  > 1. In EVIDENCE.md, add a summary table at the TOP: one row per stage (Understand, Plan, Design, Build, Test, Review, Deploy, Automate) with columns: what Codex did, model and effort used, why, and evidence (doc or screenshot file). Use ONLY facts already written in this file and in docs/. If the effort for a stage was not recorded, write "not recorded". Do not invent any model, effort or result.
  > 2. Mark clearly what was done by the user and not by Codex (for example: the Render deployment, and the manual browser tests).
  > 3. Check that every screenshot named in EVIDENCE.md exists in screenshots/. List any that are missing. Do not create fake screenshots.
  > 4. Check README.md: it has the live URL, the Tests badge, local setup, how to run tests, supported errors and known limits.
  > 5. Check that no API key or secret appears in any tracked file (do not read .env). Check .env is ignored.
  > 6. Check AGENTS.md describes the project, tech, rules and stages.
  > 7. Run pytest. All tests must pass.
  > 8. Write the findings in docs/09-final-audit.md as a checklist with pass / fail for each item, and list anything that needs the user's action.
  > Add this prompt, result, model and effort to EVIDENCE.md under "Final audit".
- Result: Added the eight-stage summary using only pre-audit evidence/docs, marked user deployment and browser tests, separated the malformed Stage 7 heading, and preserved the manual sample claim with its unresolved status clearly marked. Read requested files and listed all 15 screenshots. Both original screenshot links exist; no named screenshot is missing. Found one empty screenshot and documented it without replacing or fabricating evidence. Checked README, AGENTS and workflow. Wrote docs/09-final-audit.md with pass/fail checks and user actions. Only this evidence file and the new audit document changed.
- Model / effort: GPT-6 (session-assigned model); effort: not recorded (not exposed). No exact variant is claimed.
- Reason: Used the assigned session model for the documentation audit and existing-suite verification.
- Verification: Scanned all 44 tracked files for common credential patterns without opening .env; reviewed text candidates (example placeholder and environment lookups) and all 14 nonempty screenshots, finding no exposed secret. Confirmed .env is ignored by .gitignore line 1 and untracked. Disabled dotenv loading and removed GEMINI_API_KEY from the test process. Initial sandbox run: 99 passed, 45 temporary-folder permission errors in 13.41s. Approved retry of `.venv\Scripts\python.exe -m pytest`: **144 passed**, one existing cache warning, in 15.21s (exit code 0). The stored Actions screenshot shows a successful hosted run; no new hosted run or live browser test was performed. The top summary does not derive historical settings from screenshot labels.
- User actions: Replace or remove empty screenshots/stage4-gate4.png; reconcile sample-review approval and reviewer attribution with the pending documents; record any additional required manual browser checks. See docs/09-final-audit.md.
