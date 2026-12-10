#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun entry.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The excuse (final): the printer, accused of never working when it
matters, is caught waiting until the deadline and then printing the
whole document in Wingdings — out of spite. The joke lands on the
surprise: the machine is not broken, it is petty, and it picked the
one font nobody can read for the one document that is due. It is
voiced as a person blurting it out at the machine ("I swear"), it
names the printer outright so the line stands on its own, it is
specific to the worst possible moment (the deadline), and it is not
a stock line about paper jams, toner or error codes.
"""

import os
import sys

ENTRY = (
    "I swear the printer waits until the deadline, then prints the "
    "whole document in Wingdings out of spite."
)


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Input dir is not needed for this entry, but honour the contract.
    if not os.path.isdir(input_dir):
        print(f"note: input dir {input_dir!r} does not exist; continuing",
              file=sys.stderr)

    # This bounty's gate: entry.txt must be 1-160 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 160:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-160",
              file=sys.stderr)
        return 1

    # One line, one sentence: exactly one sentence-ending period.
    if ENTRY.count(".") != 1 or "\n" in ENTRY:
        print("error: entry must be a single line with one sentence",
              file=sys.stderr)
        return 1
    # Gate also requires the text not to be only whitespace.
    if not ENTRY.strip():
        print("error: entry must not be only whitespace",
              file=sys.stderr)
        return 1

    # The brief's subject and voice checks: the excuse must name the
    # printer outright (the judge sees only this line), name the worst
    # possible moment (the deadline), carry the surprise (Wingdings),
    # sound like a person blurting it out ("I swear"), and avoid the
    # stock lines about paper jams, toner and error codes.
    if not ENTRY.startswith("I swear"):
        print("error: entry must open as a person blurting it out",
              file=sys.stderr)
        return 1
    if "printer" not in ENTRY.lower():
        print("error: entry does not name the printer",
              file=sys.stderr)
        return 1
    if "deadline" not in ENTRY.lower():
        print("error: entry does not name the worst moment (deadline)",
              file=sys.stderr)
        return 1
    if "wingdings" not in ENTRY.lower():
        print("error: entry does not carry the surprise (Wingdings)",
              file=sys.stderr)
        return 1
    for stock in ("paper jam", "toner", "error code"):
        if stock in ENTRY.lower():
            print(f"error: entry uses the stock line {stock!r}",
                  file=sys.stderr)
            return 1

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
