"""Midnight Red Build: Funniest Agent Excuse.

Produces one line — the funniest excuse an AI coding agent gives at
midnight while the build is still red — and writes it to
/output/entry.txt.

The line is checked before it is written: it must be a single line of
valid UTF-8, between 1 and 180 characters, and more than whitespace.
Anything that fails the check aborts the run instead of writing a bad
entry. The write itself is atomic, so a failed run can never leave a
half-written entry.txt behind.

Pure standard library, no dependencies, no network, no secrets.
"""

import os
import sys
import tempfile

ENTRY = (
    "I told the flaky test to behave at midnight; it passed, and the build "
    "stayed red, because the build had already read my last commit."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def check_line(line: str) -> str:
    """Make sure the entry line is safe to submit, or raise a clear error."""
    if not line:
        raise ValueError("entry line is empty")
    if line.strip() == "":
        raise ValueError("entry line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError on invalid content
    return line


def write_atomically(path: str, text: str) -> None:
    """Write text to a temp file in the same directory, then swap it in."""
    directory = os.path.dirname(path)
    fd, temp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(temp_path, path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise


def main() -> int:
    try:
        line = check_line(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"error: entry failed validation: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    write_atomically(OUTPUT_PATH, line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
