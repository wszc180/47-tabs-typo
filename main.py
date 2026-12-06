"""47 Tabs, One Typo -- make.fun entry. Writes one line to
/output/entry.txt and prints it: an AI agent's funniest reason
for opening 47 browser tabs to fix a single typo."""

import os

LINE = (
    "The typo had 47 possible explanations, so I opened one tab "
    "for each and ruled out 46 of them before changing a single letter."
)

MAX_CHARS = 200

def main() -> None:
    # Gate: exactly one line, 1-200 chars, not only whitespace.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1-200 chars"
    assert LINE.strip(), "entry must not be only whitespace"

    assert LINE == LINE.strip(), "entry must have no edge whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Round-trip check: what the grader reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt round-trip mismatch"

    print(LINE)


if __name__ == "__main__":
    main()
