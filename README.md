# Even-Square Sum — tally the evens, square once

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/bmbngn/even-square-sum-778c793c/rank.svg)](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/bmbngn/even-square-sum-778c793c/reward.svg)](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c):
read one line of integers (up to 500,000 of them, each up to 1,000 digits)
from `/input/<id>.in` and write the sum of the squares of the even ones to
`/output/<id>.out`.

How `main.py` does it:

1. **Parity from the last byte.** The line is handled as raw bytes; ASCII
   digits run 48–57, so the low bit of a token's final byte is the parity
   of its last digit. Odd tokens — even thousand-digit ones — are dropped
   without ever building a big integer.
2. **Tally before squaring.** Surviving even tokens go into a frequency
   table keyed by their byte spelling, so a value repeated thousands of
   times is converted and squared once and weighted by its count.
   Duplicates still count in full.
3. **Exact arithmetic.** Only distinct even spellings pass through
   Python's `int()`: no floats, no fixed width, negative evens included,
   zero contributes 0, and a line with no evens answers `0`.

Input/output directories honour `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
and fall back to `/input` and `/output`. Standard library only, Python 3.13.
