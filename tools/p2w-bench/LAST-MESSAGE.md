# P2W Fixer - Run Report

**06 Dec 2026 · slot 23:01 → running IST · 23 min**

> **Two patches landed.** The drawn-marks `.docx` leg (`53cf3289`, 391 0->8 ticks, 0 regressions) and the source side's glyph-name rule (`7654d017`, 5 better / 0 worse of 244, `.txt` clean 229 -> 233).

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **3** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 2 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (00af61aaa2cdc786) - every row was measured on `ebbffd9f8191d9ca` (236 of 236), newest 2026-12-05T07:41:45. **71** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `TXT_DRAWN_MARKS / TXT_EQ_SYMBOLS` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `TXT_DRAWN_MARKS / TXT_EQ_SYMBOLS` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:00 | **kept** | 2/None | DOCX LEG LANDED. TxtWriter's own numbers, reused on the shapes PdfToWord.RuleCollector already put on page.blocks: tickMarks finds a stroked 6..12 pt near-square standing alone with 1-4 stroked marks inside (each <=6x6, stroke-like), tickRuns writes one X at the box column on its row, unticked boxes |
| 23:01 | **error** | 0/None | Indic cluster join: corpus re-measured on patched engine f6f6002b (243/243 scored), regress --check REFUSED - docx share5 up on script-tamil-01 4.04->5.24 and script-telugu-03 3.67->3.74. Cause isolat |
| 23:24 | **kept** | 5/None | source side read a CMap-omitted code through the font /Encoding name and the published PDFBox glyph list. Full-corpus restamp 244/244: better 5, worse 0, same 239. eq-integral-04 and eq-mixed-06 CLEAN, eq-inline-01 down to t01, two scan rows stale-corrected. .txt clean 229->233. Traps: the trace ans |

## Why nothing moved, in this run's own words

> Nothing moved on `share5` because the defect this run fixed is not made of pixels. The eight ticked
> survey answers on `391_survey_questionnaire_grid` are eight characters about 5 px across, on a page
> already scoring 0.11 - the pixel metric cannot see them, and `318_court_summons_form` was already at
> 0.00. The change is still right: the document lost content the user reads, and a Google check that
> counts words (`45_char_accuracy`) is the one that will see it, on the next `:20 gverify` pass.
>
> The one thing that DID move is the gate: a `.docx` engine change landed for the first time in two
> days, because this run established that `share5` is computed locally (`soffice` + PyMuPDF) and that
> the 06 Dec 04:24 belief - "the docx truth is a 43-minute Google render" - was wrong. Eight score
> slices, 243 of 243 scored, then `regress.py --check` PASS.

### The run before this one said

> The queue's top item was a `.docx` patch that had already passed the `.txt` gate on 06 Dec and never got its
> docx rescore: `TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch`. It got one this run —
> applied, compiled, whole corpus re-converted (244) and scored 243/243 on engine `f6f6002b87422bb1`, `rank.py`
> publishing with `verdict 'OK: no regressions against baseline'` — and `regress.py --check` refused it on two
> documents: `script-tamil-01` share@5 4.04 → 5.24 and `script-telugu-03` 3.67 → 3.74.
>
> The cause was isolated instead of assumed. The patch has two parts and the 06 Dec finding suspected the wrong
> one: measured on `script-tamil-01` with `probe.score_share5`, the patch reads 5.24 WITH the `glyphText` space
> guard and 5.28 without it. The guard helps; the join is the whole damage — welding the two Paras into one moves
> the second fragment's glyphs from their own `left` to the first's, and share5 counts exactly that displacement.
>
> So the join was rewritten where it is right and cannot touch a docx byte: `TxtWriter.weldContinuation()`. It was
> measured twice against the `.txt` gate and refused both times — 181 regressions with a ruler guard, 179 with the
> Para's drawn box as the guard (`|p.left - held.right| <= 1.0`). It improves one document (`eq-inline-01` rows
> 9 -> 10) and breaks row integrity on four (`01_stamp_rotated_15deg_upright` 37/38 -> 36/38,
> `041122-Account_Opening_Form` 433/589 -> 431/589, `04_stamp_180deg_upside_down` 23/24 -> 22/24). The premise is
> what fails, not the guard: two Paras on one baseline are overwhelmingly the CELLS of a table row, not two halves
> of one word, and a row's cells are drawn edge to edge so box adjacency cannot separate them.
>
> Nothing was committed to the engine, and the measurement artifacts were put back: the `RANKING.csv` published
> this run describes an engine that is not the tree.
>
>
>
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The two patches that landed

**1. The drawn-marks `.docx` leg - `53cf3289`.** `391_survey_questionnaire_grid` lost all eight ticked
survey answers: a tick is a stroked small path inside a stroked 6-12 pt near-square, so neither the text
layer nor a filled-rect detector could see it. `DocxWriter.java` only, reusing the shapes
`PdfToWord.RuleCollector` already puts on `page.blocks`.

| document | X runs | text runs |
|:--|--:|--:|
| 391_survey_questionnaire_grid | 0 -> **8** | 19 -> 27 |
| 318_court_summons_form | 0 -> **1** | 57 -> 58 |
| 361_product_catalogue_grid | 0 -> 0 | identical (grid protected) |

The 06 Dec 04:24 run stopped because it believed the `.docx` truth was a 43-minute Google render. It is
not: `share5` is headless `soffice` + PyMuPDF, computed on this pod. This run built the engine, converted
244 documents, scored 243 of 243 in eight slices, and passed the gate. The gate first refused on six
`w:before-any` rises; I rebuilt HEAD's DocxWriter - the mark's own engine - re-converted those six and
got byte-identical counts (84 / 1460 / 85 / 50 / 204 / 63). The mark, not the diff, was stale.

**2. The source side's glyph-name rule - `7654d017`.** `eq-integral-04` draws integral, summation and
radical. The `.txt` held them; the source side said `Z`, `X`, `p` and charged the writer for four
invented symbols. CMEX10's `/ToUnicode` is partial, but the font's own `/Encoding` names the codes
(`dup 90 /integraldisplay put`) and the published PDFBox glyph list resolves the names - the same list
the writer uses. Full-corpus restamp, 244 of 244 in 70 s: **better 5, worse 0, same 239.**

## Per-document share5 against RANKING-BASELINE.csv (243 compared)

    worse 84   better 56   same 103
    mean  7.6515 now  vs  6.7140 on 15 Nov   (+0.9375, +13.96% relative)

Against HEAD's own table, the docx patch's own diff: **worse 0, better 1, same 242.**
Honest caveat: 391 sat at share5 0.11 before the patch - the pixel metric cannot see eight 5-px
characters. Content was recovered that the score does not measure.

## What did not land, and what it proved

`ROW_RUNG_UNDER_TW = 10 -> 0` is the largest single prize on the board (8 table documents return to
their 15 Nov values, mean share5 6.55 -> 4.28) and it is **still refused**: 22 documents rise, and the
one-bucket predicate that was meant to release them fires on no row at all (365 instrumented rows, none one bucket over) - it is identical to
setting the rung to zero. The question is Google's, not LibreOffice's. Same for the whole-row-charge
patch: 42 improve, 6 worse, measured on all 243 and reverted.

## Two instruments are stale, both measured

* `regress-txt-gate.sh` reports **179 regressed of 244** with this run's checker **and with HEAD's own**,
  the identical document set. Its `baseline.json` predates the recent `TxtWriter` landings and no longer
  describes the engine. The next run should re-record it.
* The carrier mark's six `w:before-any` rises were the mark's, not the tree's - proved by rebuilding the
  mark's own engine.

## The slot

This run claimed the fixer slot at 21:59 and held it. By 23:47 the slot had moved to a later run
(`fixer_started` 24 min old, beating), so this run does **not** release it: releasing would clear
another run's claim. The handover already happened.

## What the next run must do first

1. **The `:20 gverify` cron owes 236 documents a re-score on this engine.** Until then "clean in Google"
   is a verdict from an engine that is not this one.
2. **Stage 0: the 84 regressions against 15 Nov.** `table-with-no-header-row` (+45.97) is the largest
   single restoration and needs Google on the 22 documents the rung would move.
3. Re-record `txt-gate/baseline.json`; until then that gate cannot pass for anybody.

## The txt

| | |
|:--|:--|
| Measured | **5.9 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 23:01 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 12 |
| Longest silence | **21.2 min** — from 23:03:25, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `#####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 51 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

