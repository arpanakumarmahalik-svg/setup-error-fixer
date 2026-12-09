# Stage 2 — Plan

Setup Error Fixer will let beginners paste one setup error and get a short explanation, numbered steps in simple English, and a final check. The first release covers the ten cases in [Stage 1](01-understand.md) and uses SQLite to reuse successful answers.

## Day 2 — Build, Test, Review (5 hours 30 minutes)

| ID | Stage | Task | Estimate | Depends on |
| --- | --- | --- | --- | --- |
| 2.1 | Build | Sketch the one-page flow and agree on the FastAPI request, fix format, and error responses. Map the ten Stage 1 cases to the messages the app should recognize. | 20 min | Stage 1 |
| 2.2 | Build | Set up the FastAPI app, dependencies, and pytest. Add an ignored `.env` for local secrets and a sample config with placeholders. Test that the app starts. | 30 min | 2.1 |
| 2.3 | Build | Validate the pasted text and match the ten supported cases. Add pytest cases for each supported example, blank input, and an unsupported error. | 40 min | 2.2 |
| 2.4 | Build | Add SQLite storage keyed by the lookup key from docs/03-design.md (case ID plus details). Test saving and reading a fix, including reopening the database. | 35 min | 2.2 |
| 2.5 | Build | Add the Gemini call and validate the returned explanation, steps, and final check. Mock the API in tests for success, a timeout, and a malformed reply. | 45 min | 2.2 |
| 2.6 | Build | Wire the fix endpoint to check SQLite first, call Gemini on a miss, and save successful fixes. Test that repeat submissions skip Gemini and failed calls leave no saved answer. | 40 min | 2.3, 2.4, 2.5 |
| 2.7 | Build | Create the single HTML page with a text box, submit button, and result area. Render answers as text and show readable messages when input or the service fails. Add a pytest check that the page loads. | 45 min | 2.6 |
| 2.8 | Test | Run `pytest` and try the full flow in a browser with `pip is not recognized`, a repeat submission, blank input, and an unsupported error. Check that the final step tells the beginner how to verify the fix. | 30 min | 2.7 |
| 2.9 | Review | Read one sample fix per supported case and check that the steps fit the operating system shown in the example. Review function comments and secret handling, fix release blockers, rerun `pytest`, and log results in `EVIDENCE.md`. | 45 min | 2.8 |

Run `pytest` after each small change once the test setup is in place. Keep automated tests independent of a live Gemini key by mocking the API.

## Day 3 — Deploy, Automate, Submit (3 hours 30 minutes)

| ID | Stage | Task | Estimate | Depends on |
| --- | --- | --- | --- | --- |
| 3.1 | Deploy | Choose a host from the Stage 1 options after checking that it can run FastAPI and keep the SQLite file across restarts. Identify the database path and required environment variables. | 35 min | 2.9 |
| 3.2 | Deploy | Configure the start command, set the Gemini key in the host's secret settings, point SQLite at persistent storage, and deploy to a public URL. | 45 min | 3.1 |
| 3.3 | Deploy | Open the live URL, submit a supported error that has no saved fix, and check the answer. Submit the same error twice and confirm the second answer is instant. Check that blank and unsupported inputs show clear messages. | 35 min | 3.2 |
| 3.4 | Automate | Add one GitHub Actions workflow that runs `pytest` on pushes and pull requests. Verify a passing run without a Gemini key. | 40 min | 3.3 |
| 3.5 | Submit | Update the README with local setup, test instructions, and the live URL. Record the deployment and test evidence in `EVIDENCE.md`. | 35 min | 3.3, 3.4 |
| 3.6 | Submit | Check every item below, open the repository and live links, and submit both links with the evidence. | 20 min | 3.5 |

## Three biggest risks

| Risk | Simple fix |
| --- | --- |
| Gemini times out, hits a quota, or returns an incomplete fix. | Show a plain-language retry message and save only complete, successful fixes. |
| The deployed app loses saved fixes when it restarts. | Put the SQLite file on persistent storage and test a repeat submission after a restart. |
| A generated answer gives confusing or incorrect instructions. | Review a sample fix for each of the ten cases using the beginner's likely operating system and check that each answer ends with a way to confirm the fix. |

## Definition of Done

- [ ] The public URL opens one page with an error text box, submit button, and result area.
- [ ] The app recognizes all ten cases in Stage 1 and accepts one pasted error at a time.
- [ ] Each supported error shows a short explanation, numbered steps in simple English, and a final check.
- [ ] A supported error without a saved answer gets a fix from Gemini. A repeat of the same text uses the SQLite answer without a second Gemini call while the app is running. (The README explains that a free host may reset saved fixes after a restart.)
- [ ] Blank input, unsupported errors, and temporary Gemini failures show clear messages. Failed Gemini responses are never saved as fixes.
- [ ] `pytest` passes locally and in GitHub Actions. Tests mock Gemini and cover a successful lookup, saved-answer reuse, invalid input, and service failure.
- [ ] Functions have short explanatory comments. The local `.env` is ignored by Git, and the deployed key is stored in the host's secret settings.
- [ ] The README includes local setup, test instructions, and the live URL. `EVIDENCE.md` records the work and verification, and the submission includes the repository and live links.
