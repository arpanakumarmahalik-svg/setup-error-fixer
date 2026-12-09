# Stage 4: Build notes

## Task 2.1: Supported messages

The case IDs and matching rules follow [the design](03-design.md). These are examples for the later matcher, not matching code.

| Case ID | Example messages to recognize |
| --- | --- |
| `python_not_recognized` | Full: `'python' is not recognized as an internal or external command`; short: `python is not recognized` |
| `python_module_missing` | `ModuleNotFoundError: No module named 'requests'`; `ModuleNotFoundError: No module named 'flask'` (any valid module name, including dotted names) |
| `pip_not_recognized` | Full: `'pip' is not recognized as an internal or external command`; short: `pip is not recognized` |
| `pip_no_distribution` | `ERROR: No matching distribution found for requests==999.0`; `No matching distribution found for example-package` (package details are optional) |
| `git_not_recognized` | Full: `'git' is not recognized as an internal or external command`; short: `git is not recognized` |
| `git_not_repository` | `fatal: not a git repository`; `fatal: not a git repository (or any of the parent directories): .git` |
| `node_command_missing` | `node: command not found`; `bash: node: command not found` |
| `npm_package_json_missing` | `ENOENT: no such file or directory, open '/home/sam/my-app/package.json'`; `ENOENT: no such file or directory, open 'C:\Users\Ana\My App\package.json'` |
| `vscode_command_missing` | `code: command not found`; `bash: code: command not found` |
| `vscode_select_python` | `Select Python Interpreter` |

The later matcher will accept one supported diagnostic at a time and use the normalization rules in design section 4. The full and short Windows forms share a lookup key. Module spelling and usable pip requirements remain relevant details; local paths do not.

The page flow, request and fix format, and error responses are already defined in design sections 2, 6, and 7. Task 2.2 creates only a placeholder page and its startup test. The fix endpoint, matching, database, Gemini integration, and interactive page remain for later tasks.
