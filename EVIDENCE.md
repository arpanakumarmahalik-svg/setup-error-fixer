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
- Prompt:
- What Codex did:
- Model / effort:
- Why this model/effort:
- Verification:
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