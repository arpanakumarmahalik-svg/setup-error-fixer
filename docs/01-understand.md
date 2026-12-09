# Stage 1 — Understand

## Who gets stuck, and when?

First-time programmers, students following a course, and people setting up their first project often hit errors before they can run any project code. This happens on a new computer, while following a tutorial, or when switching to a new project or terminal.

For example, a learner may have installed Python but be using a terminal that cannot find it. They usually have an error message and a tutorial step, but may not know which tool produced the error or what to try next. Setup Error Fixer gives them a short list of steps and a way to check whether the fix worked.

## 10 common setup errors

| Tool | Example error | When it happens |
| --- | --- | --- |
| Python | `'python' is not recognized as an internal or external command` | Running Python in Windows Command Prompt when it cannot find the installation. |
| Python | `ModuleNotFoundError: No module named 'requests'` | Running a tutorial script with a Python environment that lacks the required package. |
| pip | `'pip' is not recognized as an internal or external command` | Trying to install a package in Windows Command Prompt when it cannot find pip. |
| pip | `ERROR: No matching distribution found for ...` | Installing a misspelled package or a version unavailable for the current Python version or platform. |
| Git | `'git' is not recognized as an internal or external command` | Trying to clone a project in Windows Command Prompt when it cannot find Git. |
| Git | `fatal: not a git repository` | Running a command such as `git status` outside the project repository. |
| Node.js | `node: command not found` | Trying to run Node.js from a terminal that cannot find it. |
| npm | `ENOENT: no such file or directory, open '.../package.json'` | Running `npm install` in a folder that does not contain the project's `package.json`. |
| VS Code | `code: command not found` | Trying to open the current folder with `code .` when the terminal cannot find the VS Code command. |
| VS Code | `Select Python Interpreter` | The Python extension prompts for an interpreter before the learner can run a Python file. |

## User stories

1. As a beginner, I want to paste the error from my terminal, so that I can get help without having to identify the cause first.
2. As a beginner, I want numbered steps in simple English and a final check, so that I can try the fix and tell whether it worked.
3. As a beginner, I want an immediate answer when the same error has already been solved, so that I can get back to my tutorial quickly.

## Three-day build scope

### In scope

- One web page with an error text box, a submit button, and a result area.
- Start with the ten setup cases above. Accept one pasted error at a time.
- Show a short explanation, numbered steps in simple English, and a final check.
- Use FastAPI and Gemini to generate fixes for supported errors without a saved answer. Save successful responses in SQLite and reuse them for repeat submissions with the same error text.
- Show clear messages for empty input, unsupported errors, and temporary service failures.
- Use pytest to cover a successful lookup, reuse of a saved answer, and invalid input. Mock Gemini in tests.
- Deploy the app to a public live URL (Render or Vercel) so anyone can try it.

### Out of scope

- User accounts, profiles, and a personal history screen.
- Automatic command execution, remote troubleshooting, or changes to the user's computer.
- File uploads, screenshots, and diagnosis of entire logs.
- General code debugging, advanced environment problems, and tools outside the initial list.
- Analytics and complex deployment pipelines. (A simple GitHub Actions check that runs the tests is allowed.)
