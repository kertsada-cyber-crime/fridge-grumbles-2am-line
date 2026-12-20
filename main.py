#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Writes one line — a complaint from a refrigerator at 2 AM, in the
fridge's own voice — to /output/entry.txt. One line, 1-139 characters,
UTF-8 plain text, no trailing newline.
"""

import os

# Gate from RULES.txt: the entry must be exactly one line of plain
# UTF-8 text, between MIN_CHARS and MAX_CHARS characters long.
MIN_CHARS = 1
MAX_CHARS = 139
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_path() -> str:
    """Return the entry file path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)

LINE = (
    'You whisper "just looking" at 2 AM like I cannot hear you, '
    "like I have not watched you eat the good cheese standing "
    "up in the dark."
)


def validate_line(text: str) -> str:
    """Return the stripped line if it passes the RULES.txt gate.

    The entry must be a single line of 1-139 characters: no newline
    inside the text and no leading/trailing whitespace in the file.
    Raises AssertionError with the offending length when it fails.
    """
    cleaned = text.strip()
    assert cleaned, "line must not be empty or only whitespace"
    assert "\n" not in cleaned, "line must not contain a newline"
    assert MIN_CHARS <= len(cleaned) <= MAX_CHARS, (
        f"line must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(cleaned)}"
    )
    return cleaned


def main() -> None:
    line = validate_line(LINE)
    output_path = resolve_output_path()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {output_path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
