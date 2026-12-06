# P2W Fixer - Run Report

**06 Dec 2026 · slot 14:00 → running IST · 25 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  231 clean of 244 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  228 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| Row | Attempt | Outcome | Documents measured | What it measured |
|:--|--:|:--|--:|:--|
| `TXT_WORD_PLACEMENT` | 3/3 | **refuted, then SKIPPED** | 244 before + 244 after | 218 regressed, 0 improved - the columns become right and the rows break |

Queue items **#1 (column fix)** and **#3 (drawn marks)** were verified already in HEAD before anything
was attempted - `pageOrderByColumn` carries the 10% line-count gutter rule, the 10%-of-range gap
threshold, the `rightLines < 10` floor and the `rightIsProse` test, and `TxtWriter` carries
`Marks`/`Ticks` over `smallPaths(sourcePdf)`. Neither was redone. `TXT_WORD_PLACEMENT` was at 2 of 3
attempts and was the one row with an attempt left that could be closed on evidence.

### The attempt

Attempts 1 and 2 patched `PdfToWord.textOf` and died on two named blockers: the document's `charW` is
unknowable while the model is built (it took the first line's 10 pt and got 6.0 instead of 3.60), and
the page separates words with a real SPACE GLYPH, so a gap test never fires. Attempt 3 moved the work
to the writer that already owns the ruler:

    PdfToWord.Para.lineWords   the x of each WORD START and its index in the line's text - geometry only
    PdfToWord.wordStarts()     textOf's own boundary rule PLUS the space glyph; refuses on a mirrored
                               line, a turned frame, or a line whose rebuilt text is not the emitted text
    TxtWriter.placeWords()     pads each word to round((x - lineX) / charW), charW = documentCharWidth()

Both blockers cleared, measured: `cw=3.6000001`, word starts on every line that carries a space. It
reproduced the arithmetic the finding predicted, on the document the finding used:

    before:  "           REPUBLIC OF INDIA"           OF at column 20, INDIA at 23
    after:   "           REPUBLIC        OF   INDIA"  OF at column 27, INDIA at 32   (predicted 27, 33)

And it is still the wrong change, measured on the whole corpus:

    gate FAIL · regressed 218 of 244 · improved 0 · t02 population 218 · t08 population 190 · rows 4

The populations do not fall because words were lost. `appendPara` decides whether the next cell on a
baseline joins the row with `rowEnd = pad + trimmed.length()`; a padded line is longer, so cells that
used to join a row start a new one. `041122-Account_Opening_Form` went 523 -> 170 pairs.

**What the three attempts proved, together:** the position defect is uncharged - no check compares a
word's column, so a correct column cannot move a document - AND correcting it is not free: it costs
row integrity on 4 documents and pair population on 218. Reopening needs a check that charges word
columns AND a row model that stops reading `trimmed.length()`. Both are written down in
`FINDINGS/TXT-WORD-PLACEMENT-ATTEMPT3-MEASURED-AND-CLOSED-06DEC-agent.md`.

## The four structure checks, measured today on this engine

| | |
|---|---:|
| **documents failing at least one of the four** | **33 of 244** |
| t15_page_width | 22 |
| t16_columns | 7 |
| t17_token_split | 5 |
| t18_structure | 2 |

## The t16 census - the lead this run leaves behind

`pageOrderByColumn` was instrumented (`-Dp2w.gdbg=1`) on all seven t16 documents. Which guard refuses
each one, from the print:

| document | guard | print |
|:--|:--|:--|
| report-2col-table-spanning-both-columns | the table guard | `[TBL]` |
| 68_journal_wide_table_spanning | the table guard | `[TBL]` |
| Prakashan_Print_Fidelity_Handbook | the table guard, on 9 pages | `[TBL]` x9 |
| 65_two_col_full_width_figure_caption | the absolute floor | `[NUM] right=4 left=43` |
| magazine-2col-pullquote-spanning | after the gutter, before `[RL]` | `[GUT] gutter=104.1 gap=117.5` |
| 315_gazette_notification | after the gutter, before `[RL]` | `[GUT] gutter=119.5 gap=183.1` |
| eq-mixed-06 | after the gutter, before `[RL]` | `[GUT] gutter=338.2 gap=12.3` |

Three of the seven are one line - `if (b instanceof PdfToWord.Table) return natural;` refuses to
column-order any page carrying a table, so the prose in the two columns around it is written
interleaved - and the table's cells do carry `CellPara.baseY`, so its top is recoverable. The other
four each FIND a gutter and are refused afterwards; `65_two_col` is the `rightLines < 10` floor
protecting a signature block, applied to a page whose right column is four lines of real prose.
`FINDINGS/TXT-T16-SEVEN-COLUMN-DOCUMENTS-CENSUS-06DEC-agent.md`. No change was made against it: the
census finished with 20 minutes left, and a column change must be measured on 244 documents before it
can be committed - the rule that closed word placement this run.

## Per-document share5 against RANKING-BASELINE.csv (the 15 Nov reference)

| | |
|---|---:|
| documents compared | 243 |
| **worse than the baseline** | **84** |
| better than the baseline | 56 |
| unchanged | 103 |
| mean share5, now vs baseline | **7.65 vs 6.71** (-14.0% relative) |

    worse    table-with-no-header-row +45.97 · boq-tender-bill-of-quantities +34.38
             very-long-single-column-table +31.97 · balance-sheet-and-profit-loss +30.49
             price-list-2col-dense-right-aligned +25.20
    better   415_inline_images -89.04 · 411_nested_xobject_transforms -31.05
             itr-computation-with-slab-table -30.34

## Rows closed, skipped, remaining

| | count |
|---|---:|
| Attempts made this run | **1**, on one row, over all 244 documents before and after |
| Rows closed by a kept change | **0** |
| Rows SKIPPED with the proof written | **1** - `TXT_WORD_PLACEMENT` |
| Tracked rows still OPEN | **7** - `04_chars_missing`, `D2`, `TXT_DRAWN_MARKS`, `TXT_INDIC_CLUSTER_SPLIT`, `regression:table-with-no-header-row`, `t01_word_accuracy`, `t07_symbol_counts` |
| PENDING items a fixer can close | **51** |
| Documents moved | **0** |

## Gate state

No engine change was committed, so `regress.py --check` has nothing new to refute: the tree is at
HEAD with `git status` clean under `app/`. The `txt-gate` was run twice on this engine - once as the
before set, once as the after set - and the difference between them is the table above. The shipped
`txt-gate/baseline.json` is stamped to an older engine and fails on HEAD for that reason alone (176
of 244, every one of them t02/t08 population), which is a stale baseline, not a regression, and is
recorded here rather than "fixed" by re-recording it.

## The txt

| | |
|:--|:--|
| Measured | **3.9 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **228** (93.4%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 14:00 → running · 25 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **13.6 min** — from 14:11:20, after `corpus-slice: 17 of 17 converted` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `####` |
| build - compiling the engine | **7 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `############` |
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
