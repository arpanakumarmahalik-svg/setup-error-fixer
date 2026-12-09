"""Recognize supported setup errors without keeping the original paste."""

import re
from dataclasses import dataclass


class EmptyInputError(ValueError):
    code = "empty_input"

    def __init__(self):
        # Keep the design's message ready for the later API handler.
        super().__init__("Paste a setup error first.")


class UnsupportedError(ValueError):
    code = "unsupported_error"

    def __init__(self):
        # Use the same response for unknown and mixed diagnostics.
        super().__init__(
            "This error is outside the setup cases we cover. Paste one setup "
            "error from Python, pip, Git, Node.js, npm, or VS Code."
        )


@dataclass(frozen=True)
class NormalizedError:
    case_id: str
    detail: str | None
    lookup_key: str


def _hidden_path(path: str) -> str:
    # Keep only the filename needed to recognize npm's missing-file error.
    if path.replace("\\", "/").rstrip("/").lower().endswith("/package.json"):
        return "<path>/package.json"
    return "<path>"


def clean_text(text: str) -> str:
    # Remove identifying prompts and paths before recognizing diagnostics.
    text = text.strip()
    text = re.sub(r"(?m)^\s*(?:\([^\r\n)]+\)\s*)?(?:PS )?[A-Za-z]:[\\/][^\r\n>]*>\s*", "", text)
    text = re.sub(r"(?m)^\s*(?:\([^\r\n)]+\)\s*)?[^\s@]+@[^\r\n$#%]*[$#%]\s*", "", text)
    text = re.sub(r"(?m)^\s*(?:\([^\r\n)]+\)\s*)?(?:/|~/)[^\r\n$#]*[$#]\s*", "", text)
    text = re.sub(
        r"(['\"])((?:[A-Za-z]:[\\/]|/|~[\\/]|\\\\)[^'\"\r\n]*)\1",
        lambda match: match[1] + _hidden_path(match[2]) + match[1],
        text,
    )
    text = re.sub(
        r"(?<![\w<>])(?:[A-Za-z]:[\\/]|\\\\|~[\\/]|/)[^\s'\"<>|,;:]*",
        lambda match: _hidden_path(match[0]),
        text,
    )
    # Preserve line boundaries so a diagnostic must occupy a complete line.
    return "\n".join(" ".join(line.split()) for line in text.splitlines())


WINDOWS_END = (
    r" is not recognized(?: as an internal or external command,?"
    r"(?:\s+operable program or batch file\.?)?)?\.?"
)
PATTERNS = {
    "python_not_recognized": r"(?:python|'python'|\"python\")" + WINDOWS_END,
    "python_module_missing": r"ModuleNotFoundError: No module named (['\"])(?P<detail>[^'\"]+)\1",
    "pip_not_recognized": r"(?:pip|'pip'|\"pip\")" + WINDOWS_END,
    "pip_no_distribution": r"(?:ERROR: )?No matching distribution found for(?: (?P<detail>.*))?",
    "git_not_recognized": r"(?:git|'git'|\"git\")" + WINDOWS_END,
    "git_not_repository": r"fatal: not a git repository(?: \(or any of the parent directories\): \.git)?\.?",
    "node_command_missing": r"(?:(?:bash|zsh|sh|fish)(?:: \d+)?: )?node: command not found",
    "npm_package_json_missing": (
        r"(?:npm (?:ERR!|error) (?:enoent )?)?ENOENT: no such file or directory, "
        r"open (?:'<path>/package\.json'|\"<path>/package\.json\"|<path>/package\.json|['\"]?package\.json['\"]?)"
    ),
    "vscode_command_missing": r"(?:(?:bash|zsh|sh|fish)(?:: \d+)?: )?code: command not found",
    "vscode_select_python": r"Select Python Interpreter",
}

# Accept ordinary package names, optional extras, and comma-separated versions.
PACKAGE = r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?"
VERSION = r"(?:===|==|!=|~=|>=|<=|>|<)\s*v?[0-9][A-Za-z0-9.*+!_-]*"
REQUIREMENT = re.compile(
    PACKAGE + r"(?:\[" + PACKAGE + r"(?:," + PACKAGE + r")*\])?"
    + r"(?:\s*" + VERSION + r"(?:\s*,\s*" + VERSION + r")*)?"
)
# These markers also catch a second diagnostic outside the supported cases.
ERROR_MARKER = re.compile(
    r"\b(?:[A-Za-z_]*Error:|fatal:|ENOENT:|command not found\b|is not recognized\b)",
    re.IGNORECASE,
)


def normalize_error(text: str) -> NormalizedError:
    # Extract only a supported case and safe details; never return pasted text.
    if not text.strip():
        raise EmptyInputError()
    cleaned = clean_text(text)
    unmatched = cleaned
    matches = set()
    for case_id, pattern in PATTERNS.items():
        # Match whole diagnostics, including messages wrapped across lines.
        pattern = r"^" + pattern.replace(" ", r"\s+") + r"$"
        for match in re.finditer(pattern, cleaned, re.IGNORECASE | re.MULTILINE):
            detail = match.groupdict().get("detail")
            if case_id == "python_module_missing":
                if not all(part.isidentifier() for part in detail.split(".")):
                    raise UnsupportedError()
            elif case_id == "pip_no_distribution":
                detail = detail.strip() if detail else None
                if detail and ERROR_MARKER.search(detail):
                    raise UnsupportedError()
                if detail and REQUIREMENT.fullmatch(detail):
                    detail = re.sub(r"\s+", "", detail)
                else:
                    detail = None
            matches.add((case_id, detail))
        unmatched = re.sub(pattern, "", unmatched, flags=re.IGNORECASE | re.MULTILINE)
    if len(matches) != 1 or ERROR_MARKER.search(unmatched):
        raise UnsupportedError()
    case_id, detail = matches.pop()
    lookup_key = case_id if detail is None else f"{case_id}:{detail}"
    return NormalizedError(case_id, detail, lookup_key)
