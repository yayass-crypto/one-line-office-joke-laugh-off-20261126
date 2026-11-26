"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line office joke (138 chars) to /output/entry.txt.
The joke: one badge swipe for a coworker, and the access log now believes
the narrator worked 96 hours this week -- Security wants to meet the other me.
"""

import os

ENTRY = (
    "I swiped Brenda in with my badge once, and now the access log says "
    "I've worked 96 hours this week and Security wants to meet the other me."
)


def gate(text: str) -> str:
    """Enforce the competition gate: UTF-8, 1-200 chars, not only whitespace."""
    assert isinstance(text, str)
    text.encode("utf-8")
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    text = gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
