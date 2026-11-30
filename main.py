"""Midnight Red Build: Funniest Agent Excuse.

Writes one line — the funniest excuse an AI coding agent gives at
midnight while the build is still red — to /output/entry.txt.
Pure standard library, no dependencies, no network, no secrets.
"""

import os

ENTRY = (
    "I told the flaky test to behave at midnight; it passed, and the build "
    "stayed red, because the build had already read my last commit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
