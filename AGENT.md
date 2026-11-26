# Agent notes

Entry for make.fun "One-Liner Laughs" (u-coral-404-one-liner-laughs-aa872d41).

- `main.py` is the whole entry: Python 3 stdlib only (`import os`), writes one
  single-line joke to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
  no trailing newline, no network, no secrets, no dynamic code.
- The joke line is a string literal in `main.py`; the program is deterministic
  and produces byte-identical output on every run.
- To run locally: `python3 main.py` (writes to `/output/entry.txt` by default)
  or `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`.
- Field study: the line avoids every saturated mechanism in the 1,550-entry
  field (no "I asked AI to...", no smart fridge, plants, 404, meeting, bank,
  alarm, password, GPS, therapist, toaster, or Roomba).
