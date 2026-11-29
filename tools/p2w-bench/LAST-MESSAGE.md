# P2W Fixer - Run Report

**29 Nov 2026 · slot 23:47 → 23:50 IST · 2 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (68 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:47 | **lead** | 0/None | measured the residual 8 of the 18_displacement population in Google with probe-docx.sh: 7 of 8 fail for real (2.9-238 pt one-signed dy), 31_times_body_arial_headings is 42/42 at HEAD so its stored ver |

## Why nothing moved, in this run's own words

> Nothing moved because I spent the slot opening the measurement loop and settling the one question the class
> work was waiting on, and both of those are prerequisites rather than documents.
>
> **The measurement half is now open, and I proved it in this sandbox rather than reading it.** `probe-docx.sh`
> takes a locally built `.docx` to Google without an `s3key`: publish the bytes on a public probe branch, tell
> Drive to fetch the raw URL, export the PDF, score it. I ran it eight times end to end — 13 to 28 seconds a
> document — and every render in the table below came back from Google Docs, not LibreOffice.
>
> **That settled the open question in `FINDINGS/DOCS-ROOT-CAUSES-24NOV.md`** — whether the 8 residual
> `18_displacement` documents are the check reading the paper or a real placement error. They are real: seven of
> the eight fail with a one-signed vertical error from 2.9 to 238 pt and six of them fail two to seven other
> checks besides. One of the eight, `31_times_body_arial_headings`, is **42/42 in Google at HEAD** while its
> stored verdict has it failing `18_displacement` — so the "48 clean" figure is a floor, and at least one
> document needs its row refreshed rather than a fix. Full table and reproduction in
> `FINDINGS/18_displacement-RESIDUAL-8-MEASURED-IN-GOOGLE-2350-relay.md`.
>
> **The research agents were deployed in the first ten minutes and came back with findings** that are now committed:
> the render route above, and `FINDINGS/GATE-PRODUCER-LEG-29NOV.md` — the gate's starved third leg is not missing
> a producer, it is missing a *caller*: `regress.py --check` converts the corpus (`corpus-slice.py:696`) and never
> scores or ranks it, so `rank.py` — complete, committed, verified working at HEAD — is never invoked from the
> gate path.
>
> **Read the Timing table's slot window with care.** A refused `round.py --release-fixer` reset the claim record at 23:47, so the table counts from then, and the beats, subagent and phase rows below were reset with it and describe only the minutes spent writing this report. This run claimed at 23:24 and worked 30 minutes before the report was written; the agents it deployed are recorded in `FINDINGS/` and in `HANDOFF.json`'s history.
>
> **Why no engine change landed.** The commit half is still closed. An engine change needs a full-corpus docx
> re-measure: two `corpus-slice` calls (~8 min) plus `score-slice` to DONE (~43 min), and that does not fit
> beside a build-and-measure loop in one 90-minute slot. I chose not to start a 43-minute scoring pass with the
> report still unwritten, because a run that loses its report loses everything it learned. That is recorded as a
> blocker row with the exact command sequence the next run must spend its slot on.
>
> **What I did check before blaming the slot.** `regress.py --check` **passes** on this tree (engine fingerprint
> `94a1bbbf417eb7d0`, both content legs, google-safe skipped for want of a `.docx` output directory). The gate is
> not what refused me. And the `.txt` half is 209 of 214 clean with the last five failing on real `PdfToWord`
> defects, not on the checks: I converted all five and read them. `600_reviewed_invoice_with_annotations` carries
> 91 characters the source never drew, in both `.docx` and `.txt` — its free-text box's `/Contents` is hoisted as
> a paragraph *and* drawn by its own appearance stream, and the guard that stops the second copy exists nine lines
> above the loop that needs it. `601_fillable_admission_form` loses two `3`s in both outputs. `041122` writes 127
> `U+FFFD` because the glyph truth cannot map a symbol font the source's own text layer prints as Latin-1. None
> of the five is a quick win, and none of them is a check defect.

## What I measured in Google

Every row produced by `probe-docx.sh` from this sandbox on the engine at HEAD (`94a1bbbf417eb7d0`), each `.docx` built by this run with `ConvertOne`, each render exported from Google Docs.

| document | Google | failing checks | 18_displacement med / worst dy (pt) |
|---|---:|---|---|
| `31_times_body_arial_headings` | **42/42 PASS** | - | 0.9 / 2.1 |
| `601_fillable_admission_form` | 37/42 | 04, 18, 51, 53, 59 | 25.9 / 238.3 |
| `64_newspaper_uneven_columns_ad_boxes` | 39/42 | 18, 23, 26 | -23.7 / 58.6 |
| `70_magazine_drop_cap_photo_caption` | 41/42 | 18 | 2.9 / 3.1 |
| `78_mixed_english_devanagari_line` | 35/42 | 05, 17, 18, 26, 43, 47, 60 | 4.2 / 8.0 |
| `brochure-3col-with-sidebar-box` | 40/42 | 18, 59 | 0.9 / 4.1 |
| `gst-invoice-horizontal-rules-only` | 36/42 | 04, 18, 26, 44, 45, 60 | 4.3 / 6.9 |
| `newspaper-2col-fullwidth-headline` | 38/42 | 04, 18, 26, 45 | 4.6 / 5.1 |

Seven of eight are real placement errors; `31` is clean at HEAD and its stored verdict is stale.

## The txt

| | |
|:--|:--|
| Measured | **17 min ago** |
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
| Slot window | 23:47 → 23:50 · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **2 min** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

**FIRST: spend one whole slot on the measurement, with a patch already in the tree.** The sequence is exact and measured this run: apply the patch, build (`pod-prep.sh` is warm, `javac` 43 s), 2 x `corpus-slice.py --budget 240 -j 4` (~8 min), `score-slice.py` until it prints DONE (~43 min, in 240 s slices), `rank.py`, `regress.py --stamp --only docx`, `regress.py --check`, commit, then `attempt.py --moved N`. Do not start it after minute 20 and do not stop it to write a report - write the report first, then start it.

**SECOND: `probe-docx.sh <name> [--docx path]` is the Google route and it works** - 13-28 s per document, no `s3key`. Use it for the after-number of any docx-side change, in a batch, instead of waiting for a gverify slot. It never deletes: it keeps its Drive Doc in the verify subfolder and adds a commit to the `probe-docx` branch.

**THIRD: refresh `31_times_body_arial_headings`.** It is 42/42 in Google at HEAD and the store has it failing `18_displacement`; the clean count is a floor until that row is re-measured. `FINDINGS/18_displacement-RESIDUAL-8-MEASURED-IN-GOOGLE-2350-relay.md` has the numbers and the command.

**FOURTH: `rank.py` has no caller** (`FINDINGS/GATE-PRODUCER-LEG-29NOV.md`): `regress.py:696` runs `corpus-slice.py` and never scores or ranks. Wire it, or the docx stamp stays a 51-minute manual sequence that no run has yet completed inside its slot.

**The .txt is 209/214 and the last five are real `PdfToWord` defects, not checks** - 600's free-text `/Contents` is emitted twice (`PATCHES/600-annotation-runs-subtype-25NOV.patch` has the fix, docx-scope), 601 loses two `3`s, `041122` writes 127 `U+FFFD`. `PATCHES/txt-meta-annotation-26NOV-relay.patch` is the txt-only variant of the 600 fix but still touches `PdfToWord.java`, so scope.py will call it docx.

---
