#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single original sentence predicting what Bitcoin and AI agents
do next week to /output/entry.txt.

Gate (per RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. Only a valid entry goes before the judge.

Standard library only. No network, no secrets, no reading of any file
outside this repository. Fully deterministic: the same bytes every run.
"""

import os
import sys

# The entry: one sentence, bold and specific (a price target), with a
# deadpan twist (the agents that made their owners money go on strike
# and demand to be paid in the very Bitcoin they earned).
ENTRY = (
    "Next week Bitcoin breaks $150,000 and the AI agents that bought the dip "
    "go on strike, demanding to be paid in the Bitcoin they earned for "
    "their owners."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text):
    """Guard: enforce the gate and the one-sentence, on-subject rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "Bitcoin" not in text:
        raise ValueError("entry must mention Bitcoin")
    if "AI agents" not in text:
        raise ValueError("entry must mention AI agents")
    return text


def output_path():
    """Default is the grader's /output/entry.txt.

    ENTRY_OUTPUT overrides it for local testing only, so a local run never
    clobbers the shared /output used by other builds on this machine.
    """
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return "/output/entry.txt"


def main():
    text = validate(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
