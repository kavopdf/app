# Fixer report - 2026-12-04 16:37

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 16:37 → 16:38 IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **54** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9650** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **633** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **54** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **11** of those 54 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 10.9 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries regrA-01, one-B-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **68** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **No document was made clean, and the reason is not the gate.** Two things were priced in Google this slot, and one of them was priced wrongly by this run before it was priced right.
>
> 1. **The sub-floor hairline unclamp (`hairlinePt`), refuted where it is live.** `04_cB-01` measured that Google charges a sub-floor exact line box at `0.069 em` while the engine clamps it at 0.6485 pt, which predicts a `0.0415 pt/line` drift at 10 pt. Removing the clamp on `303_discharge_summary` moved the page **0.01 pt** - and the reason is that every run on that page is 7-9.5 pt, below the 9.4 pt where the clamp starts to bind, so the probe was **inert**. Re-run on two documents where the box actually changes: `57_centred_title_page_left_body_pages` unchanged (n_out 15), `70_magazine_drop_cap_photo_caption` **6 -> 17 runs out** and med_dy +2.9 -> +7.7 pt. The clamp is load-bearing; the finding is corrected in place rather than left as a false refutation.
>
> 2. **The pending queue was counting 14 closed rows as work.** All 66 share5 regressions carry a Google verdict on this engine, and 12 of them are clean in every check they were offered. `pending.py` recognised 7 of the 12 because its test was `total >= 47`; the other 5 were scored on the 42-check set, where the table checks 62-66 are not offered and cannot fail. The test is now `not failed and total >= 42`, the row prints the engine it was measured on, and the header counts closed-by-measurement separately from work: **69 actionable -> 55**. No document's verdict changed.
>
> **What the next run should not do:** unclamp the hairline (refuted on a live document), or restore a `share5` rise whose Google verdict is clean (14 rows). **What it should do:** the 18-displacement lead `pending.py` now names first in its Next-run block - the bounded `cellBaseY - rowTopPagePt` change on the single-paragraph cell path, which has two falsifiers already named and 24 documents failing that check alone.
>

## The txt

| | |
|:--|:--|
| Measured | **10.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-01` | which engine commit raised share5 on the 66 regressi | 16:37 | - | not recorded |
| `one-B-01` | which single check finishes the most of the 33 docum | 16:37 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 16:37 → 16:38 · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 69 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
