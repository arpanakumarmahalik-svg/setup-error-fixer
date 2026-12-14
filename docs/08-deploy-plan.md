# Stage 7: Deploy preparation — task 3.1

Host: Render free web service (Python runtime).

Build command:
```sh
pip install -r requirements.txt
```

Start command:
```sh
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

## Environment variable names
- `GEMINI_API_KEY`
- `GEMINI_MODEL`
- `DATABASE_PATH`
- `PYTHON_VERSION`

Select Python 3.14 for the runtime. Enter configuration in Render settings during
 deployment; keep secrets out of code and documentation.

## SQLite and hosting limits
SQLite defaults to `data/fixes.db`, relative to the service working directory.
DATABASE_PATH can select another file; the app creates its parent folder.
On Render free hosting this file is on a temporary filesystem. A different path
will not make it persistent. Saved fixes can reset after a restart, redeploy,
or after the service sleeps. The first request after sleep is slow.
Free services sleep after 15 minutes without traffic and take about a minute
to wake. Persistent disks require paid compute.
Source: [Render free service limits](https://render.com/docs/free).

This choice accepts loss of saved fixes instead of meeting the plan's persistent
storage goal. Live deployment and live checks are still to be done.

## Dependency check
Checked all Python imports in app/: FastAPI, Pydantic, python-dotenv (dotenv),
and google-genai (google.genai). Added the missing explicit pydantic requirement.
The others were listed, along with uvicorn for serving and pytest/httpx for tests.
Other imports are standard-library modules or local app modules.
