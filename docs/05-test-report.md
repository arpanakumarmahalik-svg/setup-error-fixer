# Stage 5: Test — Task 2.8

Date: 2026-12-09. Read AGENTS.md, the plan and design, and every source file in app/ and tests/. Only tests and the requested documentation were changed. Gemini was mocked and SQLite files were temporary; no live Gemini requests were made.

## Full-suite results

- Initial sandboxed run: **87 passed, 34 setup errors** in 10.51s. Windows denied access to pytest's configured `.pytest_tmp` directory; these were infrastructure errors, not failing app assertions.
- Baseline retry with approved filesystem access: **121 passed**, 1 cache warning in 6.99s.
- Added seven test functions (11 parametrized cases) to tests/test_app.py. Ran the full suite after this single test change.
- The first expanded run reached all 132 tests without assertion failures, but exited with an error while writing optional JUnit XML into `.pytest_cache` (PermissionError). This was not counted as a successful suite run.
- Final command: `.venv\Scripts\python.exe -m pytest` with approved filesystem access. **132 passed, 0 failed, 0 errors**, 1 warning in 8.38s; exit code 0.
- Remaining warning: pytest could not create/write its node-ID cache path (`PytestCacheWarning`, WinError 183). App tests still passed. No app files or pytest configuration were changed to work around it.

## Test results

Each row names a pytest function; all of its parameter combinations passed. File names distinguish functions with the same name. “New” identifies this session's additions.

| Test name | What it checks | Pass or fail | Notes |
| --- | --- | --- | --- |
| test_app.py::test_home_returns_200 | Local page loads with title, label, textarea and button | Pass | Static HTML assertions; no browser execution |
| test_app.py::test_successful_fix | Cache miss generates, returns and saves a complete fix | Pass | Mocked Gemini |
| test_app.py::test_same_error_twice | Repeat skips Gemini and uses SQLite | Pass | Second generation would raise |
| test_app.py::test_blank_input | Blank inputs receive the exact 400 message | Pass | No Gemini or database creation |
| test_app.py::test_unsupported_error | Unknown and mixed errors receive exact 422 message | Pass | No generation/storage |
| test_app.py::test_invalid_request_body | Missing fields, wrong types and malformed JSON | Pass | Exact 400 response |
| test_app.py::test_gemini_failure_saves_nothing | Failed generation gets retry message, no saved row | Pass | Exact 503 response |
| test_app.py::test_database_open_failure | Unopenable database returns database error | Pass | Gemini not called |
| test_app.py::test_database_read_failure | Failed reads stop generation and saving | Pass | SQLite and OS failures |
| test_app.py::test_database_save_failure | Failed write returns database error without partial row | Pass | SQLite trigger rejects insert |
| test_app.py::test_returns_first_saved_fix | Competing save returns the first stored answer | Pass | Simulated competing request |
| test_app.py::test_private_paths_share_cache | Private Windows/Linux paths reuse one fix | Pass | Only normalized key saved |
| test_app.py::test_module_details_have_separate_fixes | Distinct modules get separate cache entries | Pass | Includes PIL.Image |
| test_app.py::test_two_different_errors_are_unsupported | Two different diagnostics receive unsupported_error | Pass | New; two mixed pairs, no AI/storage |
| test_app.py::test_different_usernames_use_same_key | Same Windows path with Ana/Sam uses one key | Pass | New; one Gemini call and one database row |
| test_app.py::test_input_over_5000_characters | Long supported and unsupported pastes | Pass | New; 5,622 characters returns 200 and saves pip fix; 5,614 returns 422 and stores nothing |
| test_app.py::test_html_only_input_is_unsupported | Script-only, HTML-wrapped diagnostic and script module name | Pass | New; 422, no AI/storage or script reflection |
| test_app.py::test_script_context_is_not_sent_to_gemini | Script text beside a valid pip diagnostic is excluded from AI arguments | Pass | New; 200, only case ID and None sent; does not prove browser XSS safety |
| test_app.py::test_dotted_capitalized_module_preserves_key | MyPackage.Tools retains dots/case and differs from mypackage.tools | Pass | New; exact Gemini arguments and SQLite keys; repeat cached |
| test_app.py::test_gemini_failure_then_success | First request fails, second works, third is cached | Pass | New; empty table immediately after first 503; saved fix after second 200; two AI calls total |
| test_errors.py::test_windows_cases | Full and short Python/pip/Git diagnostics | Pass | Six combinations |
| test_errors.py::test_supported_cases | Other seven supported cases and their keys | Pass | Together covers all ten cases |
| test_errors.py::test_blank_input | Blank normalizer input has its own exception | Pass | empty_input |
| test_errors.py::test_unsupported_or_multiple_errors | Unknown, partial and conflicting diagnostics | Pass | Includes different missing modules |
| test_errors.py::test_private_paths_share_one_key | Usernames and quoted paths do not affect npm key | Pass | Windows, Linux and macOS |
| test_errors.py::test_path_and_prompt_cleanup | Paths and shell prompt identities are hidden | Pass | Includes spaces and virtual environments |
| test_errors.py::test_module_spelling_and_details | Module details preserve spelling | Pass | Includes dotted, uppercase and Unicode names |
| test_errors.py::test_package_requirements | Package/version details or generic pip fallback | Pass | Rejects unsafe/unusable details |
| test_errors.py::test_case_and_whitespace_normalization | Recognition ignores case and extra whitespace | Pass | Wrapped diagnostic included |
| test_errors.py::test_traceback_context | Traceback still extracts one exact module name | Pass | Private path excluded |
| test_errors.py::test_npm_log_context | npm metadata still matches package.json error | Pass | Surrounding log lines |
| test_database.py::test_save_and_read_fix | Complete fix round trip | Pass | Temporary file/folder |
| test_database.py::test_missing_fix | Missing key returns None | Pass | New database |
| test_database.py::test_reopen_database | Saved answer survives reopening SQLite | Pass | Does not test deployed host persistence |
| test_database.py::test_schema_matches_design | Four TEXT columns and required constraints | Pass | Matches design |
| test_database.py::test_duplicate_save_keeps_first_fix | Duplicate key retains first answer | Pass | Same transaction behavior |
| test_database.py::test_queries_treat_quotes_as_data | SQL-looking key and quoted explanation are data | Pass | Parameterized queries |
| test_database.py::test_failed_save_leaves_no_partial_fix | Failed save rolls back | Pass | Existing answer survives |
| test_database.py::test_default_database_path | Default path is data/fixes.db | Pass | Isolated working directory |
| test_gemini.py::test_valid_reply | Valid response, exact prompt, model and timeout | Pass | Mocked SDK client |
| test_gemini.py::test_api_failure | Timeout and API exception become GeminiUnavailable | Pass | No live API |
| test_gemini.py::test_invalid_json | Invalid JSON, fences and absent response text | Pass | All rejected |
| test_gemini.py::test_missing_field | Every required response field must exist | Pass | Three combinations |
| test_gemini.py::test_invalid_fix_fields | Blank/wrong types, step limits and extra keys | Pass | All rejected |
| test_gemini.py::test_reply_must_be_object | Non-object JSON rejected | Pass | Four combinations |
| test_gemini.py::test_five_steps_allowed | Upper valid step-count boundary | Pass | Five nonblank steps |
| test_gemini.py::test_missing_configuration | Missing/blank key or model fails before SDK creation | Pass | Test placeholders only |
| test_gemini.py::test_only_case_and_detail_sent | SDK receives safe details, no original paste or path | Pass | Four normalized inputs |

## Definition of Done coverage

All eight checklist items are mapped below. Partial coverage means some part of that item has no test, even though related unit or endpoint tests pass.

| Definition of Done item | Existing/new test coverage | Items with no test or verification |
| --- | --- | --- |
| Public URL opens one page with textbox, button and result area | test_home_returns_200 checks local page and form controls | Public deployment reachability and result-area behavior have no automated test. |
| All ten cases; one pasted error at a time | test_windows_cases, test_supported_cases, unsupported/mixed-error tests | No gap identified for the specified recognition behavior in these examples. |
| Short explanation, numbered simple-English steps, final check | Gemini schema/prompt tests validate shape and nonblank fields; success endpoint tests return fixture fields | No browser test proves ordered-list rendering; no test evaluates actual generated English, brevity, accuracy, or whether final_check gives both an action and observable success. This needs sample review. |
| Gemini on cache miss, SQLite on repeat; README warns about host reset | test_successful_fix, test_same_error_twice, database round-trip/reopen tests | No test of the README warning or real Gemini service. README currently contains no host-reset explanation. |
| Clear blank/unsupported/service-failure messages; failed responses never saved | Exact API-message assertions, mocked Gemini rejection tests, no-save and new failure-then-success tests | No browser test of message display, input retention, network failures or retry interaction. Invalid SDK reply rejection and endpoint no-save behavior are tested at separate layers. |
| pytest passes locally and in GitHub Actions; mocked required scenarios | Final local run passes 132 cases; SDK/endpoint calls mocked | GitHub Actions run has not been tested/verified in this task. |
| Short function comments; ignored .env; deployed host secret | No tests for this checklist item as a whole | Function comments, Git ignoring .env and deployed secret settings have no test. Missing-configuration tests do not verify secret storage. |
| README setup/tests/live URL; evidence; submission links | No tests for this checklist item | README completeness, evidence completeness and repository/live submission links have no test. README currently only describes the problem and solution. Evidence was updated manually this session. |

Task 2.9 sample-fix review, deployment, automation, and README work were not performed. These gaps prevent claiming that the complete release Definition of Done is satisfied.

## Browser flow and limits

A temporary local Uvicorn server was started on 127.0.0.1:8765 using a temporary SQLite database and a mocked pip answer. Its final check said: “Run py -m pip --version. A pip version means it worked.” This provides an action and an observable success condition, but it is a fixture, not a real generated answer.

Browser execution could not be completed: browser access reported “The browser access host is unavailable.” Native Chrome fallback was interrupted with “user input was detected in this window”; a fresh observation then reported that the window was minimized. No browser success was observed. The server was stopped afterward.

| Browser test name | What it checks | Pass or fail | Notes |
| --- | --- | --- | --- |
| browser_pip_fix | Supported paste renders explanation, numbered steps and final check | Not run | Browser access blocked; not an app test failure |
| browser_repeat | Repeat submission displays cached fix | Not run | API cache reuse passed separately |
| browser_blank | Blank input message and textarea focus | Not run | API blank-input test passed; JavaScript not executed |
| browser_unsupported | Unsupported input message and retained paste | Not run | API unsupported-input test passed separately |

No executed browser check is claimed as passed. Browser rendering, script execution safety, loading/disabled states, focus and network-error handling remain unverified.

## Bugs found

No app bugs were demonstrated by the 132 automated tests. No failing regression test was removed, weakened, skipped or marked xfail. Long input acceptance is an observation, not a bug against this design, which defines no 5,000-character limit. The tests do not establish performance for arbitrarily large input.

Test-environment issues: temporary-directory permissions caused initial setup errors; pytest cache writes warned; optional XML output failed with PermissionError. Browser access was blocked as described above. These are reported separately from application defects and were not fixed in app/.
