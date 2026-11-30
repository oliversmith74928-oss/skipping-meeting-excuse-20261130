"""The Funniest Excuse for Skipping a Meeting.

Writes one funny one-line excuse for skipping a meeting to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
The output is fully deterministic: every run writes the same bytes.
"""

import os

ENTRY = (
    "Sorry \u2014 my smoke alarm has been beeping once an hour "
    "since Tuesday, and today I finally snapped and took it personally."
)


def build_entry():
    """Return the entry line exactly as it will be written."""
    return ENTRY


def validate_entry(text):
    """Check the entry against the gate: 1-140 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate_entry(build_entry())
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
