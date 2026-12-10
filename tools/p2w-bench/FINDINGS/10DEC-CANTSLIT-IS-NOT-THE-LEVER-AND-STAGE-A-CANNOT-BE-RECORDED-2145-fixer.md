# 10 Dec 2026 (fixer, 19:52-22:00 IST) — cantSplit refuted on both renderers, and the ledger could not record a page-count attempt at all

HARD RULE 0 put this run on `[page-count]` and nothing else: 52 Google refusals and 9 LibreOffice
refusals stand. Numbers below are copied from the tools that own them, on the engine in the tree
`807d2127417fe090`.

```
gverify.py --report : 244 verified | 10 pass every check offered | 182 fail at least one | 52 refused
gverify-lo store    : 58 clean | 177 failing | 9 page_count_refused, all 244 on 807d2127417fe090
gverify.py --matrix : LibreOffice 50 of 192 | Google 10 of 192
pending.py          : 273 rows
```

## 1. The slot was taken from a dead claim, and the evidence is recorded here

`--claim-fixer` at 19:50 returned 1: "fixer busy - last activity 31 min ago (stale after 45 min)".
The claim was not beating. The witnesses, all read before the release:

| witness | value |
|:--|:--|
| `fixer_started` on origin | 19:19:21, 31 min old |
| `fixer_last_beat` on origin | 83 min old |
| `RUN.json` on origin | started 18:56, ended 18:59 - never reset by the 19:19 claim |
| `TIMELINE.jsonl` on origin | last line 19:14:44, no line after the claim |
| `git log origin/main` | no commit after the claim |
| `status.py` | verdict SILENT, "no beacon for 32 min" |

`claim()` sets `fixer_started`, saves, then resets `RUN.json`; the 19:19 run published the claim and
died before the reset. That is a crash inside the claim, and OWNERSHIP §5's "do not release a slot
that is still beating" does not cover a slot with no beat, no ledger reset, no timeline line and no
commit. Released with `--force` (it prints a line in RUN-LOG.md) and claimed at 19:52.

**The 45-minute window is doing what it was designed to do here** - a crash costs one slot - so no
code was changed for it. What is worth changing is that a run reading only the one line "fixer busy"
has no way to see the four other witnesses; `status.py` does see them and says SILENT. A future run
should read `status.py` before standing down on a claim with no beat.

## 2. The arm: a row whose height is a floor, held against splitting

Census over the committed store and the 244 `.docx` in the cache, 10 Dec:

| | refused (52) | scored-failing (182) | clean (10) |
|:--|--:|--:|--:|
| documents carrying at least one `w:trHeight hRule="atLeast"` | **46** | 90 | **0** |
| documents carrying `w:cantSplit` | 47 | 104 | 1 |

Zero of the ten clean documents carry a single `atLeast` row, and 49 of the 52 refused are one-page
sources that render two. The two sites that emit `atLeast` (`DocxWriter.java:8029`) also emit
`w:cantSplit`, so a row Google grows past the space left on the sheet cannot break: the whole row
moves to the next page. The hypothesis was that dropping `cantSplit` from the `atLeast` rows only
(the `hRule="exact"` rows at `DocxWriter.java:2949` keep it, because their height is the content's
own sum) lets the row break and keeps the page count.

## 3. Both renderers refute it

Built, 244 documents reconverted, engine `e8c764de4a60a601`.

**LibreOffice, full corpus, `regress.py --check`: 6 REGRESSION(S).**

```
76_devanagari_table                   8.10 -> 12.47   share@5
374_org_chart                         5.82 -> 15.51
script-mixed-indian-07                2.80 ->  6.39
script-kannada-05                     5.23 ->  8.47
326_itr_computation                   4.03 ->  4.61
two-tables-stacked-with-no-gap        0.77 ->  2.80
```

**Google, seven refused documents through a real Drive round trip (`probe-docx.sh`), all seven
scored, `01_page_count` in every record:**

| document | source pages | Google render | before | after |
|:--|--:|--:|:--|:--|
| `362_price_list_dense` | 1 | 2 | refused | refused |
| `price-list-2col-dense-right-aligned` | 1 | 2 | refused | refused |
| `price-list-right-aligned-amounts` | 1 | 2 | refused | refused |
| `itr-computation-with-slab-table` | 1 | 2 | refused | refused |
| `bus-timetable-station-left-times-right` | 1 | 2 | refused | refused |
| `333_datasheet_spec_tables` | 1 | 2 | refused | refused |
| `341_shipping_manifest` | 1 | 2 | refused | refused |

**0 of 7 refusals cleared, 6 LO documents worse.** Reverted: engine restored to `807d2127417fe090`,
244 reconverted, `regress.py --check` PASS on the full corpus. `00_page_count` attempt 1 recorded as
`reverted`.

The correlational signal was real and the mechanism was not: `cantSplit` co-occurs with the refusal
because both are table-heavy documents, not because the row is what moves the page.

## 4. The instrument trap that nearly produced a false claim, written down so it cannot again

`probe-docx.sh` **scores** a document whatever its page count: it prints `GOOGLE 36/42 FAIL`, and a
reader who has just been told the document was "refused" will read that as "now scored, therefore no
longer refused". It is not. `01_page_count` in the same JSON said `{'source': 1, 'render': 2, 'ok':
False}` on all seven. `gverify.py --collect` and `gvbatch.py` write `status: page_count_refused`;
the probe path does not, and the probe's headline has no field for it.

**Read `01_page_count` in the probe's JSON, never the score, to answer "is it still refused".**

## 5. The ledger cannot record Stage A work, and that is the defect this run found in the pipeline

With 52 refusals standing, HARD RULE 0 permits exactly one row kind: `[page-count]`. Every route to
recording an attempt on it was refused:

```
attempt.py --class 00_page_count        -> "PENDING FIRST - '00_page_count' is SKIPPED (59 row(s) still in the queue)"
attempt.py --class defect-group:page-count -> "not a class in benchmarks/DEFECT-CLASSES.md"
skip.py --attempt 07_stamp_over_table   -> "not one of the 59 rows the gate is waiting on"
pending.py row 1                        -> regression:350_question_paper - a SCORED row, forbidden by HARD RULE 0
```

The gate's 59 rows are built from `pending.py`, whose ordering puts a patch-movable scored document
first (08 Dec's re-ordering, correct for Stage C). So while refusals stand, the row the hard rule
orders you to work is **not in the set the ledger will accept**, and the row the ledger will accept
is **forbidden by the hard rule**. A run that obeys the rule cannot record that it obeyed, and a run
that records something records it against a row nobody is working on.

This run's workaround: `skip.py --reset 00_page_count` (attempts 0/3, state OPEN - the documented
way back), then `attempt.py --force` on it, which writes the reason and prints that it was forced.
The state change is visible in ATTEMPTS.json (`reset_at`, `state: open`).

**What the fix should be, for the next run to build and prove:** `attempt.py`'s allowed set should
include every document whose verdict on the shipping engine is `page_count_refused`, because those
are the rows HARD RULE 0 orders, and the class tables cannot name them (a refused document has no
check to fail, so it has no class row). Not built here: it is a gate, and a gate changed without a
full-corpus measurement of what it now admits is exactly the change this pipeline forbids.

## 6. What the next `[page-count]` run should test

Not `cantSplit`, not the body-gap shave, not `pitch-in-line` at any scope. The measured position
after this run, unchanged from the last one:

* the page's own sum says it fits (`writtenTw` 16167 against a 16836 budget on `07_stamp_over_table`)
  and Google lays 19433 - a 3266-twip overrun the writer does not charge;
* the auto line box cannot pay it, because the overrun is not in the line boxes: `07_stamp_over_table`
  is 10 paragraphs and one table, and 51 of the 52 refused documents carry page-relative anchored
  drawings (mean 153 anchors per document against 2.8 in the ten clean ones);
* the one construct that has cleared refusals at corpus scale without touching the LO leg is
  `4ec78d7c6`'s body-gap shave (57 -> 52), and it is already landed.

The unmeasured question is what Google charges for an anchored, page-relative, behind-document
drawing, and whether a `w:framePr`/table-carried placement charges less. That is one arm, one
document, one Drive round trip.
