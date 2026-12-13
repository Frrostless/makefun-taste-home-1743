#!/usr/bin/env python3
"""Taste of Home one-liner, version 5 (final).

Writes exactly one home-cooking line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

The final pick: Mom's beef stew, where the beef is seared until
the pan looks ruined and two sliced onions melt in the brown
bits she called gravy with a memory. Appetite first, her words
second, and a trick anyone can do tonight with one heavy pan.

Searing past the point of politeness is the irreversible small
act: the fond that looks like a ruined pan is the flavour, and
the onions are the solvent that lifts it into gravy. Nothing
here is a stock phrase; the memory is in the brown bits, where
any home cook who has scraped a pan already knows it lives.
"""

import os
import sys

ENTRY = 'Mom\'s beef stew: sear the beef until the pan looks ruined, then melt two sliced onions in those brown bits—she called it "gravy with a memory."'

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
