# P2W Fixer - Run Report

**01 Dec 2026 · slot 08:56 → running IST · 34 min**

> No change was kept this run. One attempt was measured and is preserved as a patch; the reason it is not
> committed is a measurement cost, and it is written down below.

## Progress

| Check-instances passing | **8334** of 8833 (94.4%) on 202 documents |
| Check-instances still failing | **499** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 08:56 vs TIMELINE.jsonl records the claim at 08:21, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **202** re-measured on this engine - **4** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 4 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (65 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:29 | **lead** | 1/214 | annotationRuns narrowed to FreeText/Stamp allow-list + drawnByAppearance dedupe on FreeText; measured .txt 209->210 clean of 214, 600 t12 83->0, 0 worse, google_safe clean; NOT committed - PdfToWord i |

## Why nothing moved, in this run's own words

> # Why nothing was kept
>
> One attempt, measured, real: the `annotationRuns` narrowing. It moved a document - 600 goes from 7/8 to
> 8/8 applicable txt checks, `t12_word_invention` 83 -> 0, corpus .txt 209 -> 210 clean of 214, nothing
> worse - and it is not committed because of where the fix lives, not because of what it measured.
>
> The change is in `PdfToWord.java`, and `corpus-convert.py:134` excludes only `TxtWriter.java` from the
> docx fingerprint. So the moment the patch lands, every docx score in the table is "on an older engine",
> `measure_gate.py` stops saying READY, and the pre-commit hook refuses. Landing it honestly costs the full
> docx re-score plus a Google pass on 600. The previous run hit exactly this wall at 08:48 and at 08:50
> and lost the patch with its sandbox; this run hit the same wall with about twenty minutes left.
>
> So the wall is the finding. Not "the class is hard" - a 20-line change to one Java method that is
> measured, safe, and cannot be committed without 40 minutes of docx measurement that this slot did not
> have. The patch is now in `FINDINGS/annotation-narrowed-01DEC.patch` with its numbers, so the next run
> that has the slot can apply it, run the docx pass, and record a kept attempt instead of reconstructing
> the work a third time.
>
> What I did NOT do, and why: I did not re-implement the same two rules inside `TxtWriter` to get a
> txt-only commit. It would pass the gate and it would be a lie about the document - the `.docx` would
> still carry the sticky note's 30 characters that no page paints, so the `.txt` and the `.docx` would
> describe different documents, which is the one thing the charter says a document must not do.

## The txt

| | |
|:--|:--|
| Measured | **53 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:56 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Longest silence | **7.3 min** — from 09:22:39, after `lastmessage.py: running a tool for its numbers` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| fix - diagnose and change the engine | **7 min** | `###########` |
| report - the report and the chain | **7 min** | `###########` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What this run did

The class: `t12_word_invention` on the txt side, taken because the previous run had already measured the
fix and lost it with its sandbox. A sub-agent rebuilt the patch from the engine source, narrowed it to
two rules, and measured it corpus-wide.

The change, in `PdfToWord.annotationRuns`: (1) an annotation has words of its own only when a reader
paints them - allow-list `FreeText`/`Stamp`, which is the same allow-list `verify_txt.py`'s
`glyph_truth()` already reads its source truth with, so writer and instrument now agree; (2) do not
hoist what the annotation's own `/AP /N` already drew - `drawnByAppearance`, the test the form-value loop
next door has carried since 21 Nov, applied to `FreeText` only because a `Stamp`'s `/Contents` is a
caption the `.docx` must keep exactly for `50_annotation_text`.

Measured on the `.txt` leg over the whole corpus: 209 clean of 214 before, 210 after, one document
changed in either direction, none worse. The document is 600_reviewed_invoice_with_annotations, where
`t12_word_invention` goes from 83 invented characters to 0 and the document passes all 8 checks it was
actually given. One door at a time on 600: allow-list alone leaves t12 at 30, dedupe alone leaves it at
53, both together reach 0 - they are a conjunction, as the 28 Nov finding said. A census of all 214
corpus PDFs finds exactly one document carrying any annotation `/Contents`, and `google_safe.py
--corpus --check` exits 0.

## Why it is a lead and not a kept attempt

`PdfToWord.java` is inside the docx fingerprint; `corpus-convert.py:134` excludes only `TxtWriter.java`.
Applying it therefore un-stamps all 213 docx rows, `measure_gate.py` stops saying READY, and the commit
hook refuses - correctly. Landing it needs the full docx re-score and a Google pass on 600, which is
about 40 minutes this slot did not have. The previous run lost the same patch to the same wall twice.

The patch and its numbers are committed to `FINDINGS/annotation-narrowed-01DEC.patch` and
`FINDINGS/T12-ANNOTATION-NARROWED-MEASURED-01DEC.md`. The next run that has the slot applies it, runs
the docx pass, and records a kept attempt. The `.docx` half is unmeasured and expected
neutral-to-better - inference, not measurement, and that is why it is a lead.

I did not re-implement the same two rules inside `TxtWriter` to earn a txt-only commit. It would pass the
gate and it would be false: the `.docx` would still carry the 30 characters no page paints, so the two
formats would describe different documents.

## The gates, checked first, as the prompt asks

`regress.py --check` PASS - nothing worse in either format, table matches this engine
(a05b20eb05fe0fc8). `measure_gate.py` READY, docx 213/213 scored, 1 exempt, 0 blocking. Neither gate is
what stopped this run; the cost of a legitimate measurement is.

## Next run

1. Apply `FINDINGS/annotation-narrowed-01DEC.patch`, run the docx pass, record `--moved 1 --outcome kept`.
2. `18_displacement` is still the prize (48.8 clean documents of leverage) and the rotation's choice. The
   01 Dec run refuted the unruled-row `capTw` hypothesis in Google on all 6 solo-18 documents; the
   measured mechanism left standing is the pair in the brief - Google drops `w:before` on the first
   paragraph after a page break, and delivers only 5-10 pt of an exact line height asked of an empty
   spacer. Neither has an engine change measured against it yet.
