# Three frozen rows carry their attempts under two ledger keys, so the gate reads half the work

Measured 25 Dec 2026, 01:55 IST, by the fixer run that read `snapshot.status()` and
`ATTEMPTS.json` side by side. **Not fixed in this run** - recorded so the next run has the
number and the exact keys.

## What the gate reads

`snapshot.status()` matched a frozen id against the ledger by name as well as by full id
(`i in names or i.split(":", 1)[-1] in names`). The gate therefore FINDS all three rows.
What it cannot do is count them: `skip.py:cmd_attempt()` reads and increments the record
under **the exact key the run passed**, so two keys with the same trailing name are two
separate tallies, and the gate's number is the one under whichever key it happened to see.

## The three rows (ATTEMPTS.json, read this run)

| frozen id (the gate's name)        | ledger key that exists        | attempts | ledger key also present        | attempts |
|------------------------------------|-------------------------------|----------|--------------------------------|----------|
| `defect-group-big:header-footer`   | `defect-group-big:header-footer` | 1     | `defect-group:header-footer`   | 1        |
| `defect-group-big:stamp`           | `defect-group-big:stamp`       | 1        | `defect-group:stamp`           | 1        |
| `defect-group-big:margin`          | *no `defect-group-big:` key*  | -        | `defect-group:margin`          | 1        |

So `header-footer` and `stamp` have each had **two** attempts and the gate reads **one**;
`margin`'s one attempt sits under a key whose kind gives it a limit of **6** (`defect-group`)
while the frozen id's kind gives it **10** (`defect-group-big`). A run that obeys the gate
and records `defect-group-big:margin` opens a THIRD tally at 1 and the old attempt is then
invisible to the count.

`snapshot.status()["rekeyed"]` already prints exactly these three pairs:

    [('defect-group:header-footer', 'defect-group-big:header-footer'),
     ('defect-group:margin',        'defect-group-big:margin'),
     ('defect-group:stamp',         'defect-group-big:stamp')]

The gate knows the rows were re-keyed and the counter does not use that knowledge.

## Why it matters

A row closes on a landed fix or when its kind's attempt limit is reached. Understated
attempts make a row look further from its limit than it is, and the `margin` row is judged
against the wrong limit entirely. This is the same class as the `00_page_count` defect
`skip.py` records on 23 Dec (`limit_for` falling through to `MAX_ATTEMPTS`), one layer up:
there the LIMIT was resolved by name, here the COUNT is not.

## The fix, not made here

`skip.py:cmd_attempt()` / `attempt.py` should resolve `--class` to the key the gate names -
or sum every key sharing the trailing name - before comparing the tally to `limit_for`.
A test that fails now: record an attempt on `defect-group-big:margin`, then read
`snapshot.status()`; the row's attempt count is 1 and the ledger holds 2.

Nothing in this file is a measurement of the corpus: no engine source was touched, Google
clean stayed 28 and LibreOffice clean stayed 74 on engine `f909929be1cbc03c`.
