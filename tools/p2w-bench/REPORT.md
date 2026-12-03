# Fixer report - 2026-12-04 03:23

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 03:23 → running IST · 18 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-06, 18_dB-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:40 | **lead** | 0/None | Two engine arms built and scored in Google via probe-docx.sh. Arm 1 (shortfall in w:after, text on the page's own baseline) fixes 18_displacement on bus-timetable in Google (18 fails -> passes) but ex |
| 03:41 | **error** | None/None | Arm 2: scope the w:after fill on cellPlaced. Built, converted the same four documents, and the resulting document.xml is BYTE-IDENTICAL to arm 1 on all four - the cells it was meant to exclude are cel |
| 03:42 | **lead** | 0/None | Attempt 3: read both arms and the source with PyMuPDF on 362_price_list_dense. The row pitch is identical in all three (8.4 pt) but the whole table block sits 4.29 pt too high on the committed engine |

## Why nothing moved, in this run's own words

> Nothing was kept, and the reason is not that the class is hard - it is that this run found the mechanism,
> proved it in Google, and then found the one document that refuses it.
> >
> The carried-over item was the `!cellPlaced` guard on the table-cell deficit raise. I did not argue about
> it: I built it. It produces **byte-identical `document.xml`** on all four probe documents, because the
> cells it was written to exclude are `cellPlaced` already - the page's own baseline is inside the row and
> inside the cap, so the predicate never fires. A corpus census puts the branch at **75 documents, 3437
> cells, 3312 of them (96.4 %) already placed**. `!cellPlaced` does not refine the guard; it switches it off
> on 72 documents and forfeits the Google row fill those documents need.
> >
> What does work is the other half of the same idea. The raise exists because Google lays a row at the
> cell's own content height and drops `w:trHeight`, so a cell short of its row ramps the table. Today it
> fills that shortfall by pushing `w:before` down to the row's foot, which drags the text with it. Putting
> the same 63 tw in **`w:after`** instead leaves the cell exactly one row tall - `w:trHeight` is
> byte-identical between the arms on every document - and leaves the text on the baseline the page drew.
> Measured in Google with `probe-docx.sh`, not in LibreOffice: on **bus-timetable**, `18_displacement` goes
> from failing to **passing**. That is the first time the within-row sag has been cleared in the renderer
> the user opens rather than in the proxy.
> >
> It is still refused, and the refusal is measured: **`362_price_list_dense` goes 42/42 → 41/42**. One
> check, one run out, but a clean document that stops being clean. The arm also exposes
> `46_text_crossing_rule` on bus-timetable - 13 runs cross a rule the source does not cross, now that the
> text sits where the page put it, which means the render draws that rule lower than the page does and the
> old foot placement was hiding it.
> >
> So the deficit raise is two constructs wearing one block: on 362 it is the *placement* and the row's foot
> is right; on bus it is a *fill* that corrupts a placement that was already right. The two documents are
> the same shape - single-line cells, page baseline at 80 % of the row, shortfall 19 % of the row, every
> cell `cellPlaced` - so none of the numbers in the cell separates them. That is why three runs have now
> failed on this block with a constant and a bound: the discriminator is not in the cell.
> >
> Two measurements came back from the agents and both redirect the class rather than the engine. Of the
> **21 documents that fail only `18_displacement`** - the largest single lever in the corpus at 51.8 clean
> documents - **11 are genuinely displaced in Google, 5 are under 1 pt, and on 5 more LibreOffice passes 18
> while Google shows 2.0–7.2 pt**. So the LibreOffice leg is the wrong instrument on 17 of the 21, and the
> Google store already holds the number that matters.
> >
> The engine is reverted; `app/` is clean. What carries forward is the XML before/after table, the Google
> probe results, and the closure of the carried-over item.

## The txt

| | |
|:--|:--|
| Measured | **1.1 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-06` | does the deficit raise fire on cells that are alread | 03:40 | - | - |
| `18_dB-06` | is 18_displacement a faithful predictor of Google on | 03:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 03:23 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **11.0 min** — from 03:24:58, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: patching deficit raise to fill the row below the text, not above it`
- `relay: Google probe of the w:after arm (bus-timetable)`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

THE CARRIED-OVER ITEM IS CLOSED, WITH A MEASUREMENT. The pending list asked for the !cellPlaced guard on the table-cell deficit raise. It is refuted by building it: !cellPlaced produces BYTE-IDENTICAL document.xml on all four probe documents, because the cells it was meant to exclude are cellPlaced already. A corpus census puts the branch at 75 documents / 3437 cells, 3312 (96.4%) already placed from a real page baseline - the predicate does not refine the guard, it switches it off on 72 documents and forfeits the Google row fill they need. See FINDINGS/18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md, which also records the arm that DOES work (the shortfall spent in w:after instead of w:before) and why it is still refused (362_price_list_dense 42/42 -> 41/42). NEXT, IN ORDER. 1. 46_text_crossing_rule on bus-timetable: 13 runs cross a rule the source does not cross, once the text is put back on the page's own baseline; the Google export that shows it is /scratch/work/p2w/probe-docx/bus-timetable-*.google.pdf - that is a rule-position defect the old foot placement was hiding and it is now the only thing between that document and 42/42. 2. Rank check 18 by the GOOGLE med_dy the store already holds, not by the LibreOffice leg: of the 21 documents that fail only 18, 11 are genuinely displaced in Google, 5 are under 1 pt, and on 5 more LibreOffice passes 18 while Google shows 2.0-7.2 pt. Table in FINDINGS/18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md. 3. Corpus: regress.py --check builds the converted corpus itself (corpus-slice.py, 240 s a slice; a cold pod needs two calls). Do not convert by hand.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
