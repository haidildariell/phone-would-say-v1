"""Entry generator for "The Funniest Thing Your Phone Would Say".

Writes the chosen one-liner to <output>/entry.txt as UTF-8 text with a
trailing newline. The competition gate requires 1-200 characters.
"""

import os
import sys

ENTRY_TEXT = "You pay a therapist $150 an hour to ask 'and how does that make you feel?' when I could've given you the exact date, time, and search history where it all started."

MAX_CHARS = 200


def get_entry_text():
    """Return the chosen entry text exactly as selected."""
    return ENTRY_TEXT


def validate_entry(text):
    """Check the entry against the competition gate: 1-200 chars."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text is %d chars, over the 200-char limit" % len(text))
    return text


def resolve_output_dir():
    for arg in sys.argv[1:]:
        if arg.startswith("--output-dir="):
            return arg.split("=", 1)[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

def main():
    text = validate_entry(get_entry_text())
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("wrote: " + path)
    print("chars: " + str(len(text)))

if __name__ == "__main__":
    main()
