"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single excuse for being late to work to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output).

The excuse is one mechanism: the satnav sends me to our old office,
which is being demolished, and the demolition crew puts me to work
there instead. One concrete detail (the hi-vis vest and clipboard)
sells it; the reversal is that I arrived at work and ended up working
at the wrong site.

Python 3.13 standard library only. No network, no randomness, no
clock: the same bytes are produced on every run.
"""

import os
import sys

# The entry: 118 characters, one line, said straight-faced at the door.
ENTRY = (
    "Sorry I'm late \u2014 my satnav took me to our old office, "
    "where the demolition crew handed me a hi-vis vest and clipboard."
)


def check_entry(text):
    """Self-check gate: the bounty rules for /output/entry.txt.

    The gate requires UTF-8 text of 1 to 120 characters, not only
    whitespace, on a single line, and the line must read as an excuse
    for being late to work. Raises ValueError on any violation.
    The check never changes the output bytes: it only validates.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a str, got %r" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > 120:
        raise ValueError(
            "entry is %d characters, outside the 1-120 range" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    for char in text:
        if ord(char) < 0x20 and char != "\t":
            raise ValueError("entry holds a control character: U+%04X" % ord(char))
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    # On subject: it must name the lateness and the workplace.
    lowered = text.lower()
    if "late" not in lowered:
        raise ValueError("entry must name the lateness")
    if "office" not in lowered:
        raise ValueError("entry must name the workplace")
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Outputs are collected as another user, so leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Read it back and confirm the file holds exactly the gated text.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written entry.txt does not match the gated text")
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
