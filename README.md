# Setup Error Fixer

[![Tests](https://github.com/arpanakumarmahalik-svg/setup-error-fixer/actions/workflows/tests.yml/badge.svg)](https://github.com/arpanakumarmahalik-svg/setup-error-fixer/actions/workflows/tests.yml)

## What the app does
Paste one setup error to get an explanation, numbered steps in simple English,
and a final check. Gemini generates fixes. SQLite saves successful fixes for reuse.

## The 10 supported errors
1. `python is not recognized` (Windows).
2. `ModuleNotFoundError: No module named 'requests'` (or another module).
3. `pip is not recognized` (Windows).
4. pip: `No matching distribution found for ...`.
5. `git is not recognized` (Windows).
6. `fatal: not a git repository`.
7. `node: command not found`.
8. npm cannot open `package.json` (ENOENT, no such file or directory).
9. `code: command not found`.
10. VS Code: `Select Python Interpreter`.

## Run locally
Use Python 3.14. Open PowerShell in the project folder:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit .env locally to add your Gemini API key and model. Keep this file private.
Then run:
```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8000
```
Open http://localhost:8000. Press Ctrl+C to stop.

## Run tests
With the virtual environment active:
```powershell
pytest
```
Tests mock Gemini and use temporary databases.

## Known limits
- Render free hosting has no persistent filesystem. Saved fixes can reset after a restart, redeploy, or sleep. The first request after sleep is slow. See [Render limits](https://render.com/docs/free).
- Only the 10 error types above are supported. Paste one error at a time.
- The free Gemini quota can run out, so requests may fail until quota is available again.

Live URL: [https://setup-error-fixer.onrender.com/]

The free host sleeps when idle, so the first visit can be slow.

See [the deploy plan](docs/08-deploy-plan.md).
