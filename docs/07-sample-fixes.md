# Stage 6: Real Gemini sample fixes

Status: **not generated; real Gemini samples still need review**.

The collector has not been run. There are no real answers or approved sample fixes in this file.

Run from the repository folder with your local Gemini configuration:

```powershell
.venv\Scripts\python.exe scripts/review_samples.py
```

This makes one call to the real Gemini function for each of the ten normalized examples in docs/04-build-notes.md, prints each case ID and fix, and replaces this file with the results. Failed calls are recorded and are not retried. The script does not use SQLite.

After generation, review all ten cases using the checklist in [the review report](06-review.md#pending-real-sample-review). Check the operating system, simple English, numbered steps, safe commands, and a final check with an observable success result. Generation alone does not approve the answers.
