# 20 Dec - the corpus was never built, and the carry-forward left the page stamp behind

Relay run, :50/:10 slot. Phase `fix`. Refusals were already 0 on both renderers when it claimed,
so the work was STAGE B - the pending list. It could not be worked as printed, for three mechanical
reasons, and all three were the pipeline's own, not a document's.

## 1. No run builds the corpus, so no number was true

`gverify.py --report` on the fresh pod:

    57 verified | 0 pass every check offered | 57 fail at least one | 0 refused (page count)
    NOT BUILT HERE: 244 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on
    this pod

`corpus-fetch.sh` (244 PDFs, 0 missing, ~30 s) and `corpus-convert.py --ensure` (244 .docx, 1.7 min)
turn the same store into:

    227 verified | 13 pass every check offered | 214 fail at least one | 0 refused (page count)

The commands are in `FIXER-BRIEF.md` and were still not run. **Cost of not running them: a run
plans against a corpus nobody measured.** Every run pays it again because the pod is ephemeral.

## 2. grestamp.py refuses its own stale proof, so the carry-forward never happens

`--stamp` printed `the proof describes 76ea28c21e01ef34, the tree is a252139c6eb989ca - re-prove,
do not guess`, and nothing re-proved. 187 of 244 Google rows sat on the previous engine while the
documented order (`corpus-changed --record`, `grestamp --stamp`, measure) was never executed.

Re-proving is one worktree and one build: `git worktree add` at f8e22bf28 (= 76ea28c), the old
engine, convert to a separate cache dir, then `--prove /scratch/work/out_old /scratch/work/out_new`.
Result: **181 unchanged, 63 changed, 0 missing**. 181 verdicts carried on a byte proof instead of
~900 Drive calls.

## 3. grestamp.py moved `engine` and left `page_engine` - and never checked the row's own bytes

Two holes in the same function:

* A row carries TWO stamps: `engine` (the 42 checks) and `page_engine` (the page count). Only the
  first was moved. 27 rows were restamped and still read `page_engine: 76ea28c`, so `--report`
  counted 233 of 244 current while the stamp said 244.
* The row was held to "this document's name is in `unchanged`", which answers *the two engines agree
  with each other*. It does not answer *the verdict was taken on these bytes*. Measured:
  `table-across-page-break-repeated-header` carried `docxml 20c50434`, which **neither** 76ea28c nor
  a252139c emits (both emit d677f6a8), and it was restamped anyway.

Both are fixed in `grestamp.py` in this run: the page stamp carries on the same proof, and a row
whose `docxml` disagrees with the build the proof names is refused.

## 4. regress.py trusted the engine stamp over the row's own bytes

`_verdict_on_this_build()` returned True the moment the engine hash matched and consulted `docxml`
only when it did not - the defect `gverify._record_current` was cured of on 19 Dec, which this
helper never got. So HEAD's wrong row (engine a252139c, docxml 20c50434) was accepted as a baseline,
the honest re-render read 2 -> 3 failing, and the gate refused a store that had just become true.

The gate now applies the same rule as gverify, and a row with no valid baseline is named
`NO BASELINE` and leaves the comparison - it is not silently dropped, and a row measured on these
bytes is still vetoed per document.

## What it was worth, measured

| | before this run | after |
|---|---|---|
| Google rows current on the tree engine | 57 of 244 | **244 of 244** |
| LibreOffice rows current | 234 of 244 | **244 of 244** |
| Google pass every check offered | 13 of 244 | **21 of 244** |
| LibreOffice pass every check offered | 62 of 244 (mixed engines) | **70 of 244 (one engine)** |
| Refused (page count), Google / LO | 0 / 0 | **0 / 0** |
| Pending rows | 153, of which 35 closeable and 118 with no verdict | **185, of which 160 closeable and 25 with no verdict** |

The pending list GREW from 153 to 185 and that is the point: 118 rows were unworkable because nobody
knew what they did. 164 of them now carry a verdict on the engine in the tree.

The 21 clean include 8 documents (`hand-note-*`, `scan-form-*`, `scan-receipt-07`, `scan-tilted-08`)
whose committed verdict was a failure taken on bytes no engine emits; re-rendered, all 8 pass all 41
checks offered.

## What would overturn this

* A byte proof that says 181 unchanged is wrong - refuted by re-running `--prove` with two fresh
  builds; the proof compares every zip entry by content and names every document it refuses.
* A `NO BASELINE` row hiding a real regression - it cannot: the row has no valid prior number, and
  its new number is written, reported and counted in pending.
