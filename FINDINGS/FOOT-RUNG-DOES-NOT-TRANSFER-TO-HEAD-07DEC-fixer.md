# THE 04 DEC FOOT-RUNG PATCH DOES NOT TRANSFER TO HEAD — TWO ARMS MEASURED, BOTH DEAD

07 Dec, fixer slot 12:10 IST. Engine HEAD `fcd536d1c5423b13`. Pod prepared from a cold clone:
`corpus-fetch.sh` (244 PDFs, 244 scored, 0 missing), `jdk-fetch.sh`, `build-engine.sh` (37 s).
Every number below is `p2w.measure_doc()` on the same instrument that produces `RANKING.csv`,
converted by this pod's own build of the tree.

## What was in hand

`FINDINGS/18-FOOT-RUNG-BOUNDED-AND-MEASURED-47-OF-47-NOT-COMMITTED-04DEC-fixer.md` left a written,
compiled, Google-measured rule that was blocked only by an unfinished re-score: walk UP from the
foot of a tall-row table, charge `ROW_RUNG_LOWER_TW = 5` to each tall row passed, stop when the
excess reaches 30 tw. Its own arm table measured the last 2, 3 and 5 of `table-with-no-header-row`'s
10 tall rows at **47/47 in Google**, and the forward walk (charge once the running excess crosses a
budget) at **46/47**.

`git apply` of `FINDINGS/18-FOOT-RUNG-BOUNDED-04DEC.patch` **fails against HEAD** on
`DocxWriter.java:52` — the region moved. So the rule was re-implemented against HEAD's row loop
rather than applied.

## Why the patch no longer matches: the forward walk already landed

HEAD carries the forward walk itself, at `DocxWriter.java:7160-7172` —
`ROW_EXCESS_BUDGET_TW = 120`, `ROW_RUNG_DOWN_TW = 5`, `ROW_EXCESS_MIN_ROWS = 4`,
`ROW_EXCESS_MAX_OVER_TW = 60`, landed by `89263eab` (4 Dec). The 04 Dec finding's "control" arm was
the tree *before* that commit. The patch and the tree are two answers to the same question, and the
tree's answer is already in.

## Arm 1 — replace the forward walk with the foot walk

Change: the foot pre-pass from the 04 Dec patch (modal declared pitch over `rowEdge`, walk up from
the foot, bound the accumulated excess at 30 tw, `ROW_EXCESS_FOOT_MIN_ROWS = 8`), and the forward
charge removed.

| document | HEAD share5 | arm 1 | delta |
|:--|--:|--:|--:|
| very-long-single-column-table | 38.84 | **41.14** | **+2.30** |
| table-with-no-header-row | 46.58 | 47.29 | +0.71 |
| balance-sheet-and-profit-loss | 36.69 | 36.69 | 0.00 |
| table-across-page-break-repeated-header | 33.52 | 33.52 | 0.00 |

**41.14 is the pre-`89263eab` number for `very-long-single-column-table`**, recorded in
`FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md` as the 27 Nov value. Removing the
forward walk puts the document back exactly where it was before the forward walk fixed 2.30 of it.
The foot rule fires on nothing on the other three.

Verdict: **worse on two documents, neutral on two.** Dropped.

## Arm 2 — keep the forward walk, add the foot charge only to rows it did not charge

Change: arm 1 plus the forward block restored, and a `rowCharged` flag so the foot charge applies
only where the forward walk did not already spend a rung. This is the narrow form the 04 Dec finding
implied ("the excess has to be bounded at the FOOT" without giving up the budget walk).

| document | HEAD share5 | arm 2 | delta |
|:--|--:|--:|--:|
| very-long-single-column-table | 38.84 | 38.84 | 0.00 |
| table-with-no-header-row | 46.58 | 46.58 | 0.00 |
| balance-sheet-and-profit-loss | 36.69 | 36.69 | 0.00 |
| table-across-page-break-repeated-header | 33.52 | 33.52 | 0.00 |

Four documents, four identical scores. The foot charge is **inert**: on every row the pre-pass
names, the forward walk has already charged it, so `rowCharged` is true and the second rung is never
spent.

Verdict: **byte-neutral on all four.** A change that moves no document cannot be justified as a fix
and was not committed.

## What this run now knows that it did not

1. The 04 Dec foot-rung rule is **not transferable** to HEAD. Its control arm no longer exists: the
   forward walk (`89263eab`) landed in the same code path five days later and already buys the
   document the foot rule was written for.
2. The forward walk is **load-bearing on `very-long-single-column-table`** to the tune of 2.30
   share5 (41.14 -> 38.84). Any future arm that removes it must replace at least that.
3. The foot predicate is **not independent** of the forward predicate: the rows a foot walk selects
   are a subset of the rows the forward walk has already reached. Bounding the excess at the foot
   and walking the excess from the head are not two levers on this corpus; they are one lever drawn
   twice.

## The row-rung line is now closed

`skip.py --status` had `regression/row-rung-zero-arm` at 1/3 and `row-rung-one-bucket` SKIPPED
(3/3). With these two arms the zero-arm reaches 3/3 without closing. `18_displacement` is already
SKIPPED at 3/3. **No further row-rung arm is worth a slot**: the construct has been attacked from
the head (forward walk), the foot (this file), a one-bucket guard (fires on 0 of 365 rows), a
per-document trade (`ROW-RUNG-IS-A-PER-DOCUMENT-TRADE-NOT-ONE-CONSTANT-28NOV.md`), and a full
zero-rung revert (20 documents worse, and 15 of the 84 queue rows are Google-clean proxy rows
anyway).

## Where the next attempt belongs

Not here. `FINDINGS/ROW-RUNG-IS-RIGHT-FOR-GOOGLE-AND-SHARE5-IS-INVERTED-ON-IT-07DEC-fixer.md` puts
59 of the 69 genuinely-failing regression rows on `18_displacement`, but `18_displacement` is SKIPPED
at 3/3 and its displacement is a **page-level** offset, not a row-pitch one: the four documents
measured here sit at a 3.8-4.8 pt median on EVERY page, and `very-long-single-column-table`'s Google
`worst_dy` is 650.5 pt on pages 2-3 — a whole-page shift, an order of magnitude larger than any
rung.

The cheapest unfinished work in the queue is not a regression row. It is the **four `[page-count]`
rows whose LibreOffice share5 is already at or under 0.19**:

    document                             source pages  rendered pages  share5
    60_page_border                              1            4        0.06
    401_trifold_brochure                        1            2        0.03
    350_question_paper                          1            4        0.11
    05_round_company_seal_curved_text           1            4        0.19

Four documents that are already visually right and are excluded from every clean count only because
the render spilled onto extra pages. Each is worth a CLEAN document, and none of them needs the row
rung. `60_page_border` and `05_round_company_seal_curved_text` spill the same way: a curved seal's
characters come out one per paragraph (`O`, `F`, `T`, `E`, `C`, ... as separate lines on pages 3-4),
which is a rotated/curved-text construct, not a flow bug.

## Reproduce

    bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/jdk-fetch.sh && bash tools/p2w-bench/build-engine.sh
    # arm 1: add the foot pre-pass, delete the forward charge (see the diff in this file's table)
    # arm 2: restore the forward charge, gate the foot charge on `!rowCharged`
    python3 tools/p2w-bench/corpus-slice.py --only very-long-single-column-table
    python3 -c "import sys;sys.path.insert(0,'benchmarks');import p2w;\
print(p2w.measure_doc('/scratch/work/p2w/corpus/very-long-single-column-table.pdf',\
'/scratch/work/p2w/out/very-long-single-column-table.docx')['share5'])"
    git checkout -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
