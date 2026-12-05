# A position check was built, and it is NOT validated - do not use its numbers

The user's ask is exact position for every word. Twelve checks read the .txt and compare TEXT; none
compare a word's COLUMN with the column the page drew it in. So one was built:
`tools/p2w-bench/txt-position.py`.

## What it does

For every PDF word it computes `expected = round(x / charW)`, finds the word in the .txt, and
reports the difference in characters - median, p90, max, and how many words sit more than 3 columns
from where they were drawn. Lost words are counted separately, so a document that drops text cannot
score well.

## Why it is not a check

First run over the corpus:

    1 pass, 212 fail, 31 not measured

That cannot be true. The corpus is not that broken - the same corpus reports 219 of 244 clean on the
text checks. A test that fails 212 of 213 is measuring its own ruler.

Two things were tried and neither fixed it:

    origin = 0 instead of the page's left text edge      -> 1 pass, 212 fail
    origin = the page's left text edge                    -> 0 pass, 213 fail, medians WORSENED to 12-39

So the txt DOES preserve the page's left margin as leading columns, and the origin is not the error.
The error is the ruler.

## The ruler is where it breaks

The writer's ruler is `documentCharWidth()` in TxtWriter: it takes the dominant font size weighted
by each TRIMMED LINE's length. The probe weights the dominant size by each WORD's length. The two
are close but not equal, and a small ruler error accumulates across a page - which is exactly the
median of 7-14 columns that made everything "fail".

CELL_RATIO = 0.6f is confirmed correct, so the factor is not the bug. The WEIGHTING is.

## What has to happen before this can be a check

1. Reproduce `documentCharWidth()` exactly in Python - dominant size weighted by trimmed line
   length, from the same Para/line structures, not from PyMuPDF words.
2. Re-run and require that a document the user has personally opened and called correct comes out
   PASS. `406_passport_mrz_page` is the calibration case: the user's screenshot shows its label and
   value columns reproduced faithfully, so it must pass. It currently reads median 1, p90 7 - close,
   which suggests the ruler is nearly right and the weighting is the last error.
3. Only then may a verdict be taken from it.

## State

The file is committed as a PROBE with this status written into its own docstring, so nobody can
quote a number from it believing it is a measurement. It is not wired into any gate and no cron
calls it.
