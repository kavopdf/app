# A report report.py had just written could not pass lastmessage.py — the span counted the reader's own beats

**07 Dec 2026, fixer slot 18:50 IST.**

`lastmessage.py --file` re-runs `report.py` and compares every number-bearing row of the `Timing` and
`.txt` tables against it. One row never matched, on three regenerations in a row:

```
  Timing: this row from report.py is missing or altered:
      | Time with no tool call | **2 min of 4 = 61%** ...
```

The message had been written from `report.py`'s output seconds earlier. The next reading said
`2 min of 5 = 43%`, then `2 min of 6 = 39%`. Retrying could not converge, because **each retry moved the
number it was trying to match.**

## Cause

`report.py` computes the row from `gap_min`, `span_min` and `gap_pct`, and `span_min` was taken over
**every row in the timeline window** — including `report.py`'s and `lastmessage.py`'s own beats. The
`beats` count had already been fixed for exactly this reason (`_work(r)` filters the reader's own
footsteps out), but the gap list and the span were left spanning all rows. So every validation appended
a row at its own `now`, the span grew by however long the two calls took, and the integer minutes in the
row drifted.

This is the same defect the file already documents twice — "a report is not work, and counting it makes
the count unsettled" — left in place on the one row that had no exemption.

## The fix

`gaps` and `span_min` are now computed over the same `_work` rows that `beats` counts, which is what the
comment above them already claimed they were ("computed over the same window and the same rows as
`longest`"). The invariant is unchanged: the gaps and the span still come from one list of rows, so
`gap_pct` cannot disagree with `gap_min`.

Verified: `report.py` then `lastmessage.py --file` on the same message in one breath now answers

```
numbers: 9 Progress row(s) match report.py
facts: header clock, corpus size, .txt and agent timings all match report.py
```

## The rule

**A measurement that the act of reading it changes is not a measurement.** A validator that re-runs the
producer must compare against a number the producer would give again, so every quantity in the compared
tables has to be taken over the run's own work rows and never over the window, the clock, or the reader.
