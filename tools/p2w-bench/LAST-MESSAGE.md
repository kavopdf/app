# Fixer report - 2026-12-14 21:51

```
# P2W Fixer - Run Report

**14 Dec 2026 · slot 21:51 → running IST · 47 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 12.1 h ago vs nothing re-measures it on a schedule; restamped rows: 240 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (59 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:30 | **reverted** | None/None | arm 1 - cellWrapLines wired into the row model (both branches): 0 of 244 bytes changed at the HEAD gate; open, 33 of 244 change and this document's page count is still wrong (render 12 for want 9 / 13 |
| 22:30 | **reverted** | None/None | arm 1 - cellWrapLines wired into the row model (both branches): 0 of 244 bytes changed at the HEAD gate; open, 33 of 244 change and this document's page count is still wrong (render 12 for want 9 / 13 |
| 22:30 | **reverted** | None/None | arm 1 - cellWrapLines wired into the row model (both branches): 0 of 244 bytes changed at the HEAD gate; open, 33 of 244 change and this document's page count is still wrong (render 12 for want 9 / 13 |
| 22:30 | **reverted** | None/None | arm 2 - -Dp2w.lineRule=auto at corpus scale: this document's bytes DID change (14 of 15 refusals reached) but LibreOffice share5 rose on 4 of 6 probes and a clean document went 0.72 -> 1.13, so the ar |
| 22:39 | **reverted** | None/None | the auto path's constant is the charge: at HEAD (-Dp2w.autoEm=1.15) LibreOffice renders 2 pages for this 1-page source; swept on the same docx with soffice, 1.20 / 1.25 / 1.30 / 1.35 all render 1 page |

## Why nothing moved, in this run's own words

> Two arms were built and measured on both legs, and both were refuted by numbers rather than by
> argument. Neither refusal count moved (15 Google, 6 LibreOffice) because neither arm could close a
> refusal without paying for it somewhere the gate forbids.
>
> **Arm 1 - `cellWrapLines` wired into the row model.** This was the arm the previous slot named: a
> wrap estimator that no code calls, while the row model charges a cell one line per explicit break.
> It compiles and it changes bytes, but at HEAD's own gate it changes **0 of 244** documents, and the
> reason is arithmetic rather than tuning: the row loop passes the cell's own measured text extent as
> the width the page drew, and that extent can never exceed the cell it was drawn in, so the gate
> `textW > avail * 3.0` can never open. Opened by hand (gate 0.5, then 0.001) it changes 33 of 244 and
> reaches exactly **1 of the 15 refusals**. Fourteen are unreachable at any gate value. One refusal for
> a 33-document Google re-measure is not a trade anyone can take, so it was saved as two patches with
> its numbers instead of landed. It did leave something behind worth keeping: LibreOffice renders it
> **identically** - 0.17, 0.03, 5.04, 28.83 to the digit on four changed documents - which is the
> signature a Google-only fix needs.
>
> **Arm 2 - `-Dp2w.lineRule=auto`, the engine's own pitch arm.** This one reached **14 of the 15
> refusals** and changed 181 of 244 documents, the best reach of anything measured since 10 Dec. It is
> unlandable on the proxy leg: measured with `benchmarks/p2w.py`'s own `measure_doc()`, LibreOffice
> share@5 rose on 4 of 6 probes - 300_prescription_rx 4.76 -> 6.54, eq-matrix-05 23.87 -> 32.62,
> mobile-bill 29.56 -> 44.44 - and `table-with-no-header-row`, a **clean** document at 0.72, went to
> 1.13. `regress.py --check` would refuse it and would be right to.
>
> **Why arm 2 fails, which is the useful part.** `AUTO_LINE_EM` is one constant, 1.15, for every face,
> and the whole placement hangs on it being the reader's own single line height. Swept, the layout is
> chaotic in it, and two documents want two different values: mobile-bill goes 29.56 -> **1.40** at
> 1.00, while table-with-no-header-row goes 0.72 -> **19.13** at that same 1.00 and 0.72 -> **0.60** at
> 1.10. The line height is a property of the face, and the engine already loads AFM metrics for every
> face. The next arm is `(ascent + descent + lineGap) / upem` per face, not another constant - which is
> also why 08 Dec's "8 of 10 refusals" and today's "4 worse" can both be true.
>
> The only thing that landed was a tool: the warm-cache test counted a **0-byte `.docx`** as a
> converted document (`--status` printed WARM over `341_shipping_manifest.docx`, which no zip reader
> will open), so `have_valid_docx()` now opens each file and `ensure()`/`status()` use it.
>
> **The third thing measured, on the second renderer, where the numbers are free.** LibreOffice
> refusals are measurable locally with `soffice` in a minute, so all three Google-clean LO refusals
> were re-measured on the corpus this run built: `78_mixed_english_devanagari_line` 2 pages for 1,
> `legal-indian-court-03` 3 for 2, `script-tamil-01` 2 for 1 - one page over, all three Indic-script.
> On the first of them the charge is named and swept: its 31 paragraphs are written
> `w:line="240" w:lineRule="auto"`, so LibreOffice lays its own face line height while the writer
> charged `AUTO_LINE_EM = 1.15`, and the same docx renders **1 page at 1.20, 1.25, 1.30 and 1.35** and
> 2 pages at 1.15. That is a closed diagnosis of one document and still not a landable patch: 185 of
> 244 documents already carry auto paragraphs, LibreOffice's own laid ratio runs 1.13 (Liberation Mono)
> to 1.56 (Noto Serif Devanagari) by face, and moving one constant to 1.20 would fit this corpus
> instead of proving a rule - which the ownership rules forbid, and which the earlier 4-of-6
> regressions already priced.

## The txt

| | |
|:--|:--|
| Measured | **12.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-03` | spec the cellWrapLines row-height patch, with risks  | 22:33 | - | - |
| `pageA-04` | per-face line height: LO lays 1.15-1.56 em by face,  | 22:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:51 → running · 47 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 83 |
| Longest silence | **20.3 min** — from 22:09:53, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 5 |
| Time with no tool call | **37 min of 47 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `########` |
| build - compiling the engine | **10 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `#########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 230 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## Patches in hand, and what landed

| patch | in hand | landed |
|---|---|---|
| `PATCHES/CELLWRAP-ROW-LINES-14DEC.patch` + `PATCHES/CELLWRAP-CP-STACK-14DEC.patch` | yes - built, 244 converted, measured on both legs | **no** - refuted, saved with its numbers |
| `-Dp2w.lineRule=auto` (an engine flag, no patch) | measured at corpus scale | **no** - 4 of 6 probes worse on the LO leg, a clean document made dirty |
| `corpus-convert.py` warm-cache validation | yes | **yes** - `dfeec748b` |
| `pending.py` + `skip.py` LibreOffice page-count rows | yes | **yes** - `b80003e0c` |

**Arm 1, the arm the last slot named** - `cellWrapLines` wired into the row model (string-cell and
cp-stack branches). Documents whose `word/document.xml` changed, against a HEAD build from the same
driver in the same session:

| gate (`-Dp2w.wrapgate`) | changed | refusals touched |
|---|---:|---:|
| 3.0 (HEAD default) | **0 of 244** | 0 of 15 |
| 1.0 | 12 of 244 | 0 of 15 |
| 0.5 | 33 of 244 | 1 of 15 |
| 0.001 | 33 of 244 | 1 of 15 |

Inert at HEAD's gate because the cell's own measured extent can never exceed the cell's width, so
`textW > avail * 3.0` cannot open. Invisible to LibreOffice - 0.17, 0.03, 5.04, 28.83 unchanged to
the digit on four changed documents.

**Arm 2** - `-Dp2w.lineRule=auto`: 181 of 244 changed, 14 of 15 refusals touched, and LibreOffice
share@5 rose on 4 of 6 probes (300_prescription_rx 4.76 -> 6.54, eq-matrix-05 23.87 -> 32.62,
mobile-bill 29.56 -> 44.44, table-with-no-header-row 0.72 -> 1.13 - a clean document made dirty).

**Arm 3, on the second renderer** - the three Google-clean LibreOffice refusals had no row in
`pending.py` at all, because every row is built from the Google store. Re-measured locally with
`soffice`: `78_mixed_english_devanagari_line` 2 pages for 1, `legal-indian-court-03` 3 for 2,
`script-tamil-01` 2 for 1. On the first, the charge is swept and named: its 31 paragraphs are
`w:line="240" w:lineRule="auto"`, so LO lays its own face line height while the writer charged
`AUTO_LINE_EM = 1.15` - the same docx renders **1 page at 1.20 / 1.25 / 1.30 / 1.35** and 2 at 1.15.
Not landed: 185 of 244 documents already carry auto paragraphs and LO's own ratio runs 1.13 to 1.56
by face, so one constant is a corpus fit, not a rule.

**The next arm this run names** - the line height is a property of the face, and both renderers
disagree about the same name (LO lays Arial at 1.1499, Google at 0.9583, 1.9 pt per line apart), so
the table must be scored Google-first. Full write-ups:
`FINDINGS/CELLWRAP-INERT-AND-THE-LINE-HEIGHT-IS-PER-FACE-14DEC-agent.md` and
`FINDINGS/LINE-HEIGHT-IS-PER-FACE-AND-NEITHER-RENDERER-AGREES-14DEC-agent.md`.
