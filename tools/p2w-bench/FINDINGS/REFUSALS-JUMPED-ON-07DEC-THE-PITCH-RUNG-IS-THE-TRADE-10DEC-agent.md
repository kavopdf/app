# Refusals went 8 -> 191 on 07 Dec, and the pitch rung is the trade

**10 Dec, agent.** The user asked why almost every document is now refused and why the
reports print 0. This is the measurement. The gate hole that let it happen is closed in
`29179b1d2`; the engine trade below is NOT mine to take - it is the fixer's class.

## When it happened

Counted `"status": "page_count_refused"` in `benchmarks/gverify/` at every commit that
touched that directory:

    22 Nov - 06 Dec   refused 8        (flat for two weeks)
    07 Dec 04:26      8
    07 Dec 14:24     57
    07 Dec 15:31    116
    07 Dec 16:28    142
    07 Dec 17:46    159
    07 Dec 18:24    191
    today           190

So the user is right: until the afternoon of 07 Dec refusals were negligible. It is not
a measurement bug and it is not this session - the same 190 is present 60, 100, 140 and
300 commits back.

## What changed

`fa45d2bad` (07 Dec 13:03) - "rung refused on tables longer than the 5pt tolerance
(10 rows)". The pitch rung lowers a pitch-bound row's `w:trHeight` by 10 twips so
Google's staircase lands the row on the page's pitch. That commit refuses the rung on
any table over ten rows.

Its own message records the LibreOffice gain:

    very-long-single-column-table, 99 rows over 3 pages
      share5   38.84 with the rung  ->  2.36 with the rung refused
      max_pt   15.36                ->  5.76

and it ends `regress.py --check: PASS - nothing got worse in both formats`.

## Why the gate said PASS while 150 documents broke

`regress.py` skipped every `page_count_refused` document out of the regression loop.
That is right on its own terms - a refused document's LibreOffice score measures a
rendering nobody opens - but it also made the gate blind to the refusal itself. So a
change that improved the proxy and destroyed the renderer the user opens passed cleanly.

That is now closed: a document that HAD a row in the previous table and is refused now
is a regression, proved by flipping one scored document to `page_count_refused` and
watching `--check` print `1 REGRESSION(S)` and REFUSED.

## The trade the fixer has to take

Reverting or narrowing `fa45d2bad` puts the rung back and should recover Google's page
count on the documents it broke, at the price of `very-long-single-column-table` going
from 2.36 back toward 38.84 on the proxy.

That is a real trade and it needs a measurement on BOTH legs, not a guess:

    - build with the rung restored on tables over ten rows
    - measure Google page count on the documents refused today (the class is 190)
    - measure LibreOffice share5 on the long-table documents that commit improved
    - land it only if the Google page count is recovered and no document rises on the
      proxy beyond the frozen debt

The gate now refuses a change that adds a refusal, so the direction is safe to explore:
a wrong answer will be refused instead of landing.
