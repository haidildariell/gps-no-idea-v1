"""Write one GPS dialogue line to the entry file.

The program is deterministic: the same single line is written on every
run, with no trailing newline, and the text length is validated before
any file is created.
"""

import os
import sys

def build_entry_text():
    """Assemble the single GPS dialogue line from its two clauses."""
    first_clause = "In 300 feet, merge onto the Panorama Point overlook ramp,"
    second_clause = (
        "where your car will become a hood ornament "
        "for a very surprised marmot."
    )
    return first_clause + " " + second_clause


ENTRY_TEXT = build_entry_text()

MIN_LENGTH = 1
MAX_LENGTH = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output_path(argv):
    """Pick the output path from argv, env, or the default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT", DEFAULT_OUTPUT)


def validate_text(text):
    """Fail loudly unless the text is a single line of 1-200 chars."""
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry text must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    return text


def main(argv):
    text = validate_text(ENTRY_TEXT)
    output_path = resolve_output_path(argv)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
