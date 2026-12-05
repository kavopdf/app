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

## Second attempt at calibration - ruler reproduced, still not validated

Reproduced `documentCharWidth()`'s weighting exactly: words grouped into lines by baseline, each
line weighted by its TRIMMED length, dominant size then times 0.6.

    406_passport_mrz_page    med=1  p90=7   UNCHANGED

So the weighting was not the error either. med=1 is good; p90=7 is not.

Then the tolerance was made proportional - a word is displaced when it is further than 3 columns
AND further than 2% of its own column - on the reasoning that a one-character-wide ruler cannot be
exact to the point, and a 1% error is 3 columns at column 300 and 0 at column 0.

    406_passport_mrz_page        26.1% displaced, med=1, p90=7
    script-devanagari-heavy-08   69.6% displaced, med=9.0
    journal-2col-with-footnotes  58.2% displaced, med=5
    391_survey_questionnaire_grid 38.8% displaced, med=2.0

## The uncomfortable possibility, stated plainly

`406_passport_mrz_page` still shows 26.1% of words outside tolerance, and that may be REAL. The
manual audit of that document found its `Sex` label on line 7 and its value `F` on line 10, with
two lines of gap between them - a genuine vertical displacement the text checks do not see.

So there are two readings and this turn did not settle which:

    the probe is still measuring its own ruler  -> its numbers mean nothing
    the probe is right                          -> the writer displaces a quarter of the words on
                                                   a page the user's screenshot shows as correct

The second reading is plausible and would be a very large finding, which is exactly why it must not
be believed on one turn's work.

## What settles it

One document, by hand, word by word: take a page, list ten words with their x, compute x/charW,
and read the actual column out of the .txt. If the ten agree within a column or two, the probe is
right and the corpus really is displaced. If they do not, the probe is wrong. That is a fifteen
minute job and it is the only thing that ends this.

Until then the file stays a PROBE, its docstring says so, and no gate or cron reads it.
