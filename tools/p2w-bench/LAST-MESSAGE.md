# P2W Fixer - Run Report

**03 Dec 2026 · slot 06:58 → running IST · 1h 08m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **7427** of 7881 (94.2%) on 183 documents |
| Check-instances still failing | **454** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries pageA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **47** of the **181** re-measured on this engine - **25** of the 206 scored are still on an older engine, and **5** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 25 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved

**Because the repair the last run handed over is refuted on the full corpus, and this run proved it instead
of landing it.**

The 02:56 run left a measured patch: carry the page-top gap in `w:pgMar` instead of a page-top `w:before`,
which takes `416_many_tiny_pages` and `412_page_labels_roman` from 40/42 to 42/42 in Google. It cost about
50 minutes to land and that run ended with 35 left. This one had the slot to land it.

It did not land, and the reason is a measurement, not a clock. An independent agent re-measured the patch on
all 22 multi-page documents in the corpus, unpatched against patched, in LibreOffice: 0 page-count changes,
but six documents moved the wrong way — `57_centred_title_page_left_body_pages` by 170 pt and
`12_stamp_across_page_break` to a first line 5 pt ABOVE the page top. The cause is structural: `w:pgMar` is
a section property and the gap is a page property, and the patch read the gap from the last page it wrote and
imposed it on the whole section.

So the run wrote the guard the patch needed — one gap per document, admitted only when every page draws it
within a point — and measured it twice. On the 22 multi-page documents it is exactly what it claims: 0 of 22
moved, 0 page counts changed, and the two target documents keep `w:top` at 1227 and 1790 twips. On the whole
corpus it is not: 213/213 documents scored on the guarded engine, and `regress.py --check` reports **142
documents worse on share@5**, `30_mixed_font_sizes_one_baseline_txtpos` from 1.90 to 59.06. The gate refused
the commit and was right to. The engine was reverted; `app/` is clean and the fingerprint is back to
`6c932780c45671c4`.

**Why the 22-document proof did not carry, and this is the finding worth the slot:** the sample was
multi-page and the damage is single-page. 192 of the 214 documents are one page, and on a one-page document a
uniformity guard admits trivially — there is only one page to agree with. The guard excluded exactly the
documents where the section/page mismatch bites and admitted the whole single-page majority. And the sample
was read with first-line y and page count while the corpus scores `share@5`: on the admitted multi-page
documents the first line did not move, because the transfer really is exact there, while the pixel metric on
single-page documents moves by tens of points. A construct that changes a page margin has to be judged on the
pixel metric.

One agent was deployed and it ran **24 minutes inside the turn**, not in the background: on an unattended run
`delegate_task` returns its finished result in the same turn, so a second agent would have spent the slot this
run needed to measure. It was worth its cost — it is the measurement that stopped a 142-document regression
being committed.

## The txt

| | |
|:--|:--|
| Measured | **4.2 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-01` | does the page-top patch regress page count and first | 08:07 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 06:58 → running · 1h 08m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 170 |
| Longest silence | **24.3 min** — from 06:58:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **11 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **45 min** | `###############` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **11 min** | `####` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `applying page-top patch with a uniformity guard`
- `building guarded engine`
- `fetching corpus`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: `FINDINGS/PAGE-TOP-MARGIN-GUARD-REFUTED-03DEC-fixer.md`. The page-top mechanism is still proved
and still worth landing, but not corpus-wide. Before touching `PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch`:
convert **20 single-page** documents on both engines and score `share@5`, not first-line y — that is the
measurement this run did not take and the reason the gate refused. Then decide between narrowing the guard to
multi-page uniform-gap documents (412, 416 and twelve others) and abandoning it.

Do not take `60_text_column_right_edge` or `47_margins`: the font wall is closed by measurement. After this,
the next class is `18_displacement` filtered to documents that declare only Google-carried faces.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl,
benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
