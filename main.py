#!/usr/bin/env python3
"""Entry for make.fun bounty u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.

Writes one original one-line joke to /output/entry.txt. Python 3 stdlib
only, no network, deterministic.

The joke: an AI asked to roast its user skips the insults entirely and
just prints the screen time, then apologizes to the phone. The setup
promises a roast; the punchline is that the data alone is the roast, and
the phone, not the user, gets the apology. Sharp surprise, true
observation (everyone's screen time is damning), clean landing.
"""

import os
import sys

# Original one-line joke, written for this bounty. Setup: ask an AI to
# roast me. Twist: no insults at all, just the screen-time report, and
# the apology goes to the phone, which suffered most.
ENTRY = "I asked an AI to roast me, and it just printed my 9-hour screen time and apologized to my phone."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


# Words that would make the joke mean or off-limits for a family-friendly
# bounty: slurs and hate terms are never part of a one-line joke here.
BANNED_WORDS = (
    "stupid", "idiot", "dumb", "hate", "kill", "die", "damn",
)


def validate_line(text):
    """Check the entry against the gate and return a list of problems.

    Returns [] when the line is clean: 1-280 UTF-8 chars, one line, no
    double spaces, no banned words.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry must be a string"]
    if not (1 <= len(text) <= 280):
        problems.append("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        problems.append("entry must not be only whitespace")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if text and text[-1] not in ".!?":
        problems.append("entry must end with sentence punctuation")
    if "\n" in text or "\r" in text or "\t" in text:
        problems.append("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        problems.append("entry must not contain control characters")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    lowered = text.lower()
    for word in BANNED_WORDS:
        if word in lowered:
            problems.append("entry contains banned word: %s" % word)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry must be valid UTF-8")
    return problems


def main():
    problems = validate_line(ENTRY)
    if problems:
        for problem in problems:
            print("validation error: %s" % problem, file=sys.stderr)
        return 1
    line = ENTRY
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line)
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        print("error: cannot write %s: %s" % (OUTPUT_PATH, exc), file=sys.stderr)
        return 1
    # Re-read and verify byte-for-byte against the validated line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line:
        raise RuntimeError("verification failed: entry.txt does not match validated line")
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(line)))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
