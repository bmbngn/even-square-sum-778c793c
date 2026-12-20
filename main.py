# SPDX-License-Identifier: MIT
"""Even-square sum, tally-first edition.

Reads the single ``<id>.in`` file the grader mounts (``MAKEFUN_INPUT_DIR``
when set, else ``/input``) and writes the sum of the squares of its even
integers to the matching ``<id>.out`` (``MAKEFUN_OUTPUT_DIR`` when set,
else ``/output``), followed by one line feed.

Strategy, chosen for the shape of the data (up to 500,000 integers, some
of them 1,000 digits long, many lines heavy with repeats):

1. Work on raw bytes. Splitting bytes on whitespace never decodes, and a
   token's parity is visible in its final byte alone: ASCII digits run
   48..57, so the low bit of the last byte is exactly the low bit of the
   last digit, sign or no sign. Odd tokens -- including thousand-digit
   odd monsters -- are discarded without ever building a big integer.
2. Tally the surviving even tokens in a frequency table keyed by their
   byte spelling. A value repeated thousands of times is converted and
   squared once, then weighted by its count; duplicates still count in
   full, they are just paid for once.
3. Only distinct even spellings go through ``int()``, so all arithmetic
   is exact Python big-integer work: no float, no fixed width, negative
   evens square to the same positive value as their mirror image, and
   zero contributes its square, 0. A line with no even integer at all
   therefore still answers ``0``.
"""

import os


def locate_case():
    """Return (input_path, output_path) for the one mounted case."""
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(in_dir))
    case = None
    for name in names:
        if name.endswith(".in"):
            case = name
            break
    if case is None:
        # The contract promises exactly one .in file; if a stray mount
        # ever breaks that, take the sole file rather than dying.
        case = names[0]
    stem = case[:-3] if case.endswith(".in") else case
    return os.path.join(in_dir, case), os.path.join(out_dir, stem + ".out")


def tally_evens(raw):
    """Frequency table {even token bytes: occurrences} for one line.

    ``bytes.split()`` with no argument splits on any run of whitespace
    and drops empties, so a missing final line feed, a trailing space or
    a stray tab all read the same as the canonical layout.
    """
    table = {}
    get = table.get
    for token in raw.split():
        # Last byte is an ASCII digit; its low bit is the digit's parity.
        if token[-1] & 1 == 0:
            table[token] = get(token, 0) + 1
    return table


def weighted_square_sum(table):
    """Sum count * value**2 over the table, exact at any magnitude."""
    total = 0
    for token, count in table.items():
        if token == b"0":
            continue  # zero is even, and its square adds nothing
        value = int(token)
        total += count * value * value
    return total


def main():
    in_path, out_path = locate_case()
    with open(in_path, "rb") as handle:
        raw = handle.read()
    answer = weighted_square_sum(tally_evens(raw))
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as handle:
        handle.write(str(answer).encode("ascii"))
        handle.write(b"\n")


if __name__ == "__main__":
    main()
