# Fixer report - 2026-12-03 05:30

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 05:30 → running IST · 6 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **2455** of 2612 (94.0%) on 62 documents |
| Check-instances still failing | **157** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **12** of the **60** re-measured on this engine - **146** of the 206 scored are still on an older engine, and **40** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 146 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `t06_encoding` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t06_encoding` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:37 | **lead** | 0/None | The 127 U+FFFD in 041122-Account_Opening_Form are LIGATURE glyphs, not an unrecoverable ToUnicode CMap: every one sits where the page drew a ligature (fill up, affix, office, Staff, Differently), and |

## Why nothing moved, in this run's own words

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

## The txt

| | |
|:--|:--|
| Measured | **1.7 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

Two deployed and landed before any attempt of this run's own, both read-only over the public repo.

| Agent | What it answered |
|:--|:--|
| Explore | The measured history of `18_displacement` and `59_shape_anchor`: 24 refuted constructs, every calibrated constant, and the 15 LibreOffice regressions that refused the wide patch. It found the census that contradicts the narrow guard. |
| general-purpose | Whether any engine-side predicate admits `bus-timetable` and no clean document. **Yes** — require `t.rowStroke[i] != null` for every interior separator, i.e. the page drew a rule the engine failed to emit. It also named `DocxWriter.java:6679` as a second, independent defect. I verified that line in the code, converted the document, and measured it in Google: **refuted** (see the diagnosis). |

## Timing

| | |
|:--|:--|
| Slot window | 05:30 → running · 6 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Longest silence | **3.4 min** — from 05:33:36, after `relay: committing findings and the txt table` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| other - not attributed to a tool | **6 min** | `######################` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `relay: txt half, the two form documents`
- `relay: gate after the cache fix`
- `relay: committing findings and the txt table`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

**The one thing to do first: `t06_encoding`, and the lead is now exact.** The 127 U+FFFD in
`041122-Account_Opening_Form` are ligature glyphs (`ﬁll`, `aﬃx`, `oﬃce`, `Staﬀ`, `Diﬀerently`) and
PyMuPDF reads the same PDF with zero of them. The engine loses them at
`PdfToWord.processTextPosition` — `isJunk()` rejects only control characters, so U+FFFD is accepted as
the page's own text. Re-decoding on U+FFFD and expanding U+FB00–U+FB06 both built and were **inert**
(the CMap answers U+FFFD as a valid string, so the re-decode never ran); the repair that should work
is to ask the font's own encoding for the glyph name and run it through the Adobe Glyph List. My first
attempt at that did not compile (2 errors, `PDFont`'s encoding accessor) and was reverted rather than
left in the tree. Score the whole `.txt` half before and after — `restamp_txt.py --run` does 214
documents in 46 s — because `t03_symbols` and `t07_symbol_count` read glyph truth.

**Do not re-apply either refuted lever for 18_displacement.** The 2-twip row charge is inert (0.01 pt
measured) and emitting the page's interior rules costs `46_text_crossing_rule`. The drift is real —
0.158 pt a row, rows laid at 331 tw for a 328 declaration — but the *declaration* is not the lever;
the only change measured to reach these rows is the cell-box rewrite the gate refuses.

**Two instruments were fixed this slot and need no more work.** `restamp_txt.py --run` now exits 2
when the pass is complete but unpublished (unit-tested on five cases, and exercised end to end:
`--run` refused, `--apply` published 211 of 214 clean, unchanged). `corpus-convert.py:_docx_ok` now
requires both halves, which repaired a document that had no `.txt` at all.

**The gate is clean.** `regress.py --check` PASS, `google-safe` no construct spread, `app/` at HEAD.
The docx table is on `e2e92d44fae74de4`; 146 of the 206 scored gverify rows are still on an older
engine, so the Google leg needs about 3 more gverify runs before "fixed" means anything again.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
