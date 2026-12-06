"""47 Tabs, One Typo -- make.fun entry.

Writes one line to /output/entry.txt and prints it: the funniest reason
an AI agent gives for opening 47 browser tabs to fix a single typo.
"""

import os
import sys

LINE = (
    "I opened 47 tabs to fix one typo because closing any of them "
    "felt like deleting a witness."
)

MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def validate_line(text):
    """Check the entry is one line of 1-200 chars, no edge whitespace."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must have no edge whitespace")
    return text


def write_output(text):
    """Write the line where the grader looks, with a local fallback."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        out_path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(text)
        # The grader reads /output as another user: leave it world-readable.
        os.chmod(out_path, 0o644)
    except OSError:
        out_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", OUTPUT_FILENAME
        )
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(out_path, 0o644)
    return out_path


def read_back(path):
    """Read the written file back, tolerating a BOM and CRLF endings."""
    with open(path, encoding="utf-8-sig") as handle:
        return handle.read().replace("\r\n", "\n")


def main():
    """Validate the line, write it out, and verify the round trip."""
    try:
        text = validate_line(LINE)
        out_path = write_output(text)
        if read_back(out_path) != text:
            raise ValueError("entry.txt round-trip mismatch")
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"wrote {len(text)} chars to {out_path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
