#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — a single home-recipe line.

Writes exactly one line (plus a trailing newline) to /output/entry.txt
by default, or to a destination given as the first argument, which
makes local testing easy without touching /output.
"""

import os
import sys

# The entry: a named dish, one concrete and doable trick (let the
# coconut milk split so the beef fries in its own dark, glossy oil),
# and a warm turn at the end. Kept to a single line under 200 chars.
ENTRY = (
    "Grandma's beef rendang: simmer coconut milk with spice paste until "
    "the oil splits dark and glossy, then fry the beef in that oil till "
    "mahogany — she timed it by soap operas, never a clock."
)


def main(argv):
    # Guard the brief's hard limits before writing anything: the
    # entry must stay one line and no longer than 200 characters.
    if "\n" in ENTRY or len(ENTRY) > 200:
        raise ValueError("entry must be a single line of at most 200 characters")

    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"

    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)

    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Make the output file readable by whoever grades it. Only the
    # file gets chmodded — never its directory.
    os.chmod(destination, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
