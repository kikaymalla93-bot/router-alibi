"""The Router's Alibi — a make.fun one-liner entry.

A small program with a single job: confess, in the router's own voice,
why the Wi-Fi died at the worst possible moment, and leave that
confession in /output/entry.txt for the judge.
"""

from pathlib import Path

ALIBI = "I dropped your interview call because the router next door winked at me and I forgot how packets work."

MAX_CHARS = 140


def validate_alibi(text: str) -> str:
    alibi = text.strip()
    if not alibi or len(alibi) > MAX_CHARS or "\n" in alibi:
        raise ValueError("Alibi must be a single line of 1 to 140 characters.")
    return alibi


def main() -> None:
    alibi = validate_alibi(ALIBI)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(alibi, encoding="utf-8")


if __name__ == "__main__":
    main()
