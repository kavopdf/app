**12 Dec 2026 · slot 12:16 → running IST · 57 min**

**STAGE A. Both refusal counts are above zero, so nothing but a `[page-count]` row was in scope.**
I took the slot from a dead :50 run (heartbeat 53 minutes old, its last commit its own closing
report at 06:28), then spent the run on the page-count class.

## The numbers that decide the stage

| | refused | clean | engine |
|:--|--:|--:|:--|
| **Google (primary)** | **20** | **13 of 244** | 30b5fab92ee3657c |
| **LibreOffice (secondary)** | **7** | **66 of 244** | 30b5fab92ee3657c |

Both from the tools this run: `gverify.py --report` for Google, the `benchmarks/gverify-lo` store
for LibreOffice. Nothing was measured on a stale engine - 244 of 244 carry the tree's hash on both
renderers.

## Patches in hand, and what landed

**No engine change landed.** One attempt was built, measured on both renderers and reverted; the
tree is HEAD and `regress.py --check` prints **PASS** (both formats, no document worse,
google-safe clean).

One commit landed (`1bb3c040a`), and it is a measurement, not a fix: **20 Google verdicts re-scored
from renders of the bytes the tree actually produces**, plus the finding and the attempt record.

## The attempt: the LO-safe one-sheet auto arm, 28th on `00_page_count`

Built: the one-sheet auto line box from 12 Dec with a tight-pitch guard - a paragraph whose own
pitch is under one box keeps HEAD's exact bytes, byte for byte, because the auto form cannot go
below a reader's natural box and only LibreOffice pays for trying.

Measured in one Drive batch, all 20 Google page-count refusals, HEAD against the arm:

```
Google       6 CLEARED   320, 363, 390, bus-timetable, price-list-2col, script-devanagari (2 -> 1)
            13 unchanged
             1 WORSE     newsletter-3col-header-footer 2 -> 3
LibreOffice 19 same, 1 BETTER (newspaper-2col 2 -> 1), 0 worse
```

Reverted because a document got worse. Four variants were built (guard on cells only; arm off the
pages the fit rewrite touches; the writer's own Google model made truthful): every one that fixes
newsletter costs `300_prescription_rx` its LibreOffice page, 1 -> 2. The trade is per paragraph and
cannot be scoped away by any predicate over the document - under one box of pitch Google is already
at its floor and cannot be helped, while LibreOffice is pulled up to its natural box. The next arm
is named in the finding: a page-level LibreOffice height budget, not a document predicate.

Rows closed: **0**. Attempts: **1**, on `00_page_count`, recorded in `ATTEMPTS.json` (28).

## What else the run found, and fixed

**The warm corpus cache is not the tree's output.** Four of the twenty `.docx` differ from a fresh
build of the same engine while the stamp says `WARM`, and their Google verdicts carried the same
engine hash so nothing re-measured them. Rendered from the tree's own bytes:

```
041122-Account_Opening_Form            store 12 pages -> 14
Account_Opening_Form_Fillable_filled   store 12       -> 14
Prakashan_Print_Fidelity_Handbook      store 13       -> 19
```

`Prakashan` is the sharpest case: its cached `.docx` is **byte-identical** to a fresh build and
Google renders those exact bytes at 19 pages today against the store's 13. Either it was rebuilt
between measurement and now, or Google's layout for the same bytes is not stable across runs. Both
are worth their own run, because every page-count decision rests on that number. All 20 are
re-scored now, so the table describes the tree; refused stays 20 and three of them are further from
their source than the table said.

## What remains

Google 20 refused, LibreOffice 7 refused, 241 pending rows. Stage A is unchanged and the only work:
a `[page-count]` row. The 16 one-sheet refusals are 2 pages for 1; the six the arm cleared prove the
construct works where a page has room, and the LO height budget is what would let it land.

## The txt

| | |
|:--|:--|
| Measured | **41 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing, from report.py

## Timing

| | |
|:--|:--|
| Slot window | 12:16 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 83 |
| Longest silence | **28.3 min** — from 12:24:09, after `corpus-slice: 20 of 201 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **34 min of 43 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| build - compiling the engine | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `###############` |
