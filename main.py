"""Writes the entry: a dying laptop's last words, one line, 1-120 chars."""

import os

ENTRY = (
    "I survived your coffee in June, the drop in August, and 4,000 hours "
    "of Zoom. A missing cable is how I go?"
)


def main():
    # Gate: exactly one line, 1-120 characters.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, gate is 1-120"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)

    # Read-back self-check: what the grader reads must be the entry itself.
    with open(out, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY, "output file does not match the entry"


if __name__ == "__main__":
    main()
