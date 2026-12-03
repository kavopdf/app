# Fixer report - 2026-12-03 06:01

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 06:01 → running IST · 41 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **4960** of 5259 (94.3%) on 123 documents |
| Check-instances still failing | **299** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **33** of the **121** re-measured on this engine - **85** of the 206 scored are still on an older engine, and **19** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 85 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (58 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:20 | **lead** | 0/214 | Page-top gap root-caused and measured 1:1 in Google (416: 1790 tw = 89.50 pt asked, 87.25 pt dropped on 299 of 300 pages; 412: 1227 tw = 61.35 pt asked, 61.0 dropped on 4 of 4). Two repairs refuted in |
| 06:38 | **lead** | 0/214 | ENGINE PATCH BUILT AND MEASURED IN GOOGLE, then reverted to PATCHES/PAGE-TOP-MARGIN-03DEC.patch (169 lines). The page-top gap is carried by w:pgMar instead of a page-top w:before: 416_many_tiny_pages |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> **Because the one repair that does move a document was finished with 35 minutes left, and landing it
> needs about 50.**
>
> The page-top gap is root-caused and the repair is measured, twice over: by hand on the shipped bytes
> and then through the built engine. `416_many_tiny_pages` and `412_page_labels_roman` both go
> **40/42 → 42/42 in Google** on the patched engine, every page inside tolerance. That patch is
> `PATCHES/PAGE-TOP-MARGIN-03DEC.patch`, and it is not in `app/` because the engine fingerprint moves
> with it: the LibreOffice table and the `.txt` table then both have to be re-measured and re-stamped,
> which is `score-slice.py` to DONE (~43 min) plus `restamp_txt.py --run --apply`. `regress.py --check`
> refused it as an unmeasured engine, and it was right to — non-negotiable 2 says an unmeasured change
> is not a pass. Committing it would have been the exact thing the gate exists to stop.
>
> So this run is two leads and a patch, not a keep. What is different from every earlier run on this
> class is that the next one does not have to find the mechanism: it is measured 1:1 on two documents,
> both candidate repairs that fail are recorded with their numbers, and the landing sequence is written
> down. A run that starts from this patch lands two documents in about fifty minutes.

### The run before this one said

> # Why nothing moved
>
> **Because the one repair that does move a document was finished with 35 minutes left, and landing it
> needs about 50.**
>
> The page-top gap is root-caused and the repair is measured, twice over: by hand on the shipped bytes
> and then through the built engine. `416_many_tiny_pages` and `412_page_labels_roman` both go
> **40/42 → 42/42 in Google** on the patched engine, every page inside tolerance. That patch is
> `PATCHES/PAGE-TOP-MARGIN-03DEC.patch`, and it is not in `app/` because the engine fingerprint moves
> with it: the LibreOffice table and the `.txt` table then both have to be re-measured and re-stamped,
> which is `score-slice.py` to DONE (~43 min) plus `restamp_txt.py --run --apply`. `regress.py --check`
> refused it as an unmeasured engine, and it was right to — non-negotiable 2 says an unmeasured change
> is not a pass. Committing it would have been the exact thing the gate exists to stop.
>
> So this run is two leads and a patch, not a keep. What is different from every earlier run on this
> class is that the next one does not have to find the mechanism: it is measured 1:1 on two documents,
> both candidate repairs that fail are recorded with their numbers, and the landing sequence is written
> down. A run that starts from this patch lands two documents in about fifty minutes.
>
>
>
>
> **Nothing landed, and the slot spent itself separating two levers the last run had merged.**
> >
> The 02:56 run reported that declaring each pitch-bound row 2 twips short lands
> `bus-timetable-station-left-times-right` at 42/42 in Google, and it measured that with the
> cell-box rewrite applied *as well*. This slot separated them, and both halves are refuted:
> emitting the 32 interior rules the page draws takes the document **41/42 → 40/42** (the rules
> sit 5.4 pt above each baseline, so per-cell bottom borders cross the text and
> `46_text_crossing_rule` goes 0 → 1), and the 2-twip charge on every pitch-bound row changes
> `med_dy 4.2 → 4.1` and `worst_dy 5.9 → 5.8` — **0.01 pt** for 33 rows declared 0.1 pt shorter
> each. Google floors the row height and ignores the declaration; the same document exported at
> 328 and at 326 produces the same page. The control arm reproduced the store's 4.2 / 5.9 exactly,
> so the baseline is not in doubt.
> >
> **What the drift actually is, measured from the two PDFs.** Per-run dy goes **0.12 pt** at the top
> of the page to **5.81 pt** at the foot of the table — 0.158 pt a row, i.e. rows laid at 331 twips
> against a 328 declaration. So the drift is real and it accumulates; what is false is that the
> *declaration* is the lever.
> >
> **The txt half was scored with one document missing its .txt.** The conversion cache treated a
> `.docx` on disk as proof that the pair was written. On this slot's 214-document slice the corpus
> held **214 `.docx` and 213 `.txt`**: `041122-Account_Opening_Form` had no `.txt` at all and its
> cache key was written from the `.docx`, so every later slice skipped it for ever. Fixed in
> `corpus-convert.py:_docx_ok`; one 18 s slice wrote the missing file and the corpus is 214 / 214.
> That is the one change this run kept, and it is an instrument change: it moves no document's score,
> it makes a score about a missing document stop being possible.
> >
> **Two more instrument facts, both measured rather than trusted.** `restamp_txt.py --run` scored 214
> documents and exited 2 with the new refusal, then `--apply` published 211 of 214 clean — unchanged,
> which is what a correct publish looks like. And the Google loop works from a scheduled run:
> 3 documents, 9 calls, 0 failures; `GOOGLEDRIVE_UPLOAD_FILE` returns the file object itself, not a
> `{'content': [{'text': ...}]}` envelope, which is a correction to the previous LAST-MESSAGE and
> costs a run its Drive leg if it is believed.
> >
> **The t06 lead is now precise.** The 127 U+FFFD in `041122-Account_Opening_Form` are **ligature
> glyphs** — `ﬁll`, `aﬃx`, `oﬃce`, `Staﬀ`, `Diﬀerently` — and PyMuPDF reads the same PDF with zero
> replacement characters. The engine loses them at `PdfToWord.processTextPosition`: `isJunk()`
> rejects only control characters, so U+FFFD is accepted as the page's own text. Two of the three
> candidate repairs built and were measured inert; the third needs a `PDFont` encoding accessor that
> did not compile on the first try, and it was reverted rather than left unverified in the tree.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

Accounts share 35% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.8 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `ExplA-01` | measure which Google-carried font family is closest  | 06:39 | - | - |
| `ExplA-02` | run the Condensed-face refutation test on the corpus | 06:42 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:01 → running · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 77 |
| Longest silence | **10.0 min** — from 06:10:52, after `attempt.py: recording an attempt` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| build - compiling the engine | **9 min** | `#####` |
| fix - diagnose and change the engine | **12 min** | `######` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| report - the report and the chain | **2 min** | `#` |
| other - not attributed to a tool | **8 min** | `#####` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `google round trip: collecting 3 docs`
- `building hand-edited probe for page-top before-gap`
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. APPLY THE PAGE-TOP PATCH FIRST - it is measured twice and costs ~50 min to land. git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch, then corpus-convert.py --force, score-slice.py to DONE, rank.py, regress.py --stamp --only docx, restamp_txt.py --run --apply, regress.py --check. It takes 416_many_tiny_pages and 412_page_labels_roman to 42/42 in Google on the built engine (both 40/42 today) and pays the page-top gap down on every multi-page document whose first line sits below the sheet's top edge. Do not re-derive the mechanism - FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md has the 1:1 measurement on two documents and both refuted repairs. DO NOT take 60_text_column_right_edge or 47_margins: the font wall is now CLOSED by measurement - zero of the 214 PDFs use a Condensed DejaVu face and 76 carry a DejaVu face, so no legal metric-identical rename exists (FINDINGS/ExplA-01-ExplA-02-NO-GOOGLE-FAMILY-IS-WITHIN-13-6-PERCENT-OF-DEJAVU-AND-NO-DOC-IS-CONDENSED-03DEC-fixer.md). The one live case is DejaVuSansMono -> Courier New at 0.9968 width, mono to mono, which needs a SAME_FACE entry with a proof obligation. After the patch, the next class is 18_displacement FILTERED to documents that declare only Google-carried faces: 4 of them, med_dy inside +-3.6 pt with no drift. INSTRUMENT: RUN.json's attempt counter disagreed with the ledger (3 vs 2) because a rebase merged two runs' RUN.json and the newer started_ts window over-counted; re-derived to 2. It is a derived value, so a merge can make it wrong again - report.py's self-check catches it.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
