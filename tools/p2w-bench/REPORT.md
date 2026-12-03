# Fixer report - 2026-12-03 06:01

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 06:01 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **4960** of 5259 (94.3%) on 123 documents |
| Check-instances still failing | **299** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| Working on | `-` - taken from the pending list (59 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
| Measured | **2.1 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:01 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 59_shape_anchor, not 18_displacement. 18_displacement is PARKED after 200 attempts (park_reason in ATTEMPTS.json) and the 48.3 leverage figure in classpick --leverage was computed before the park - do not take it on that number alone. 59_shape_anchor is worth 15.0 clean documents, travels with 18_displacement in 13 of them, and has had 3 attempts. CHEAPEST WIN FIRST, 20 min, no corpus pass: close the restamp_txt --apply gate gap. restamp_txt.py --run scores but does NOT publish; --apply writes txt/RANKING-TXT.csv + STATE-TXT.json. The 01:11 recipe omits --apply, and regress.py --stamp --only txt will then stamp the new engine fingerprint onto a stale table. Either make --run refuse to exit without --apply, or make the stamp compare a table digest instead of a commit date. Measured this slot - see FINDINGS/03DEC-T12-PART-A-LANDED-BLAST-RADIUS-2-OF-214-03DEC-fixer.md. DO NOT land t12 part (B): it buys Prakashan_Print_Fidelity_Handbook and costs 323_credit_card_statement 0.09 -> 1.05 share@5. The t12 .txt result is 211 of 214 clean, NOT 214 - the 01:11 finding's '214 of 214' was a misreading of restamp --report, which means 'newly clean of that check'. The engine is e2e92d44fae74de4 and the whole gverify store is on 2d7332b4, so the Google leg needs ~4 gverify runs before 'fixed' means anything again.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
