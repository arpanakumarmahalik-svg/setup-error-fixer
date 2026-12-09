# AGENTS.md

## Project
Setup Error Fixer: a web app where a beginner pastes a setup error
(for example "pip is not recognized") and gets simple, step-by-step fixes.

## Tech
- Backend: Python + FastAPI
- Database: SQLite (saves past errors and fixes)
- AI: Google Gemini API
- Frontend: one simple HTML page (HTML, CSS, JavaScript)
- Tests: pytest

## Rules
- Keep the code simple. The owner is a beginner.
- Add short comments to explain each function.
- Never put API keys in code. Use a .env file, and keep it in .gitignore.
- Write tests for every new feature.
- Fixes shown to users must use simple English and numbered steps.
- Make small changes. Run tests after each change.
- If docs/02-plan.md and docs/03-design.md disagree, follow docs/03-design.md.

## Lifecycle stages
Understand, Plan, Design, Build, Test, Review, Deploy, Automate.
Log every Codex session in EVIDENCE.md (prompt, result, model, effort, reason).

## Commands
- Run app: uvicorn app.main:app --reload
- Run tests: pytest