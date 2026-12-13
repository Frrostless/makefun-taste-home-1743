#!/usr/bin/env python3
"""Taste of Home one-liner, version 3.

Writes exactly one home-cooking line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

Version 3 settles the account in folds: Auntie's dumplings get
exactly seven pleats, she counts yours out loud, and the eight-
fold failures are fed to the dog as practice. The numbers do
the arithmetic and the auntie does the judging, in the kitchen.

Seven pleats is a real sealing standard, not decoration: enough
folds to close the wrapper without tearing it, few enough that
the edge stays tender. The dog receiving the rejects is the
household quality system every dumpling family recognises.
"""

import os
import sys

ENTRY = 'Auntie\'s dumplings: pleat 7 folds, no more; she counted yours out loud and fed the 8-fold ones to the dog as "practice dumplings."'

STOCK_PHRASES = (
    "secret ingredient is love",
    "made with love",
    "just like grandma used to make",
    "a pinch of love",
    "tastes like childhood",
)

MIN_BYTES = 60
MAX_BYTES = 199


def entry_bytes(line):
    """Return the UTF-8 byte length of the entry line."""
    return len(line.encode("utf-8"))


def check_single_line(line):
    """The bounty wants one line: no embedded line breaks."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have padding"
    return line


def check_length(line):
    """Keep the line short enough to land in one breath."""
    size = entry_bytes(line)
    assert MIN_BYTES <= size <= MAX_BYTES, size
    return size


def check_not_stock(line):
    """Reject the greeting-card phrases everyone else submits."""
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        assert phrase not in lowered, phrase
    return line


def check_punctuation(line):
    """A home-cooking line ends flat, with a full stop."""
    assert line.endswith((".", '."')), line[-2:]
    return line


def check_named_dish(line):
    """The brief wants a named dish before the trick."""
    assert ":" in line, "entry needs a named dish and a trick"
    dish = line.split(":", 1)[0]
    assert len(dish.split()) >= 2, dish
    return line


def check_trick_concrete(line):
    """The one trick must name a doable kitchen action."""
    verbs = ("whisked", "sear", "soak", "pleat", "whisk")
    lowered = line.lower()
    assert any(verb in lowered for verb in verbs), line
    return line


def validate(line):
    """Run every entry check and return the line unchanged."""
    check_single_line(line)
    check_length(line)
    check_not_stock(line)
    check_punctuation(line)
    check_named_dish(line)
    check_trick_concrete(line)
    return line


def output_path():
    """Resolve where entry.txt belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(line):
    """Write the validated line with no trailing newline."""
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    line = validate(ENTRY)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
