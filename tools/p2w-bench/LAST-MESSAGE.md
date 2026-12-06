# P2W Fixer - Run Report

**06 Dec 2026 · slot 11:33 → running IST · 33 min**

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
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (87 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:04 | **reverted** | 0/None | page-baseline arm for one-paragraph cells: price-list 27.89->2.69 (-25.20) but marksheet 10.71->18.42 (+7.71) - the same trade as the 05 Dec tail patch, so placement is not a third lever; engine rever |

## Why nothing moved, in this run's own words

> **The arm was a real third idea and the measurement killed it, which is the point of the slot.**
>
> The previous two runs found that paying the row's shortfall *below* the baseline (a trailing paragraph)
> fixes 8 documents and breaks 6, and that no row fact separates the two groups. This run tested the one
> remaining structural idea: the writer already knows where the page drew each cell (`cellBaseY = yOf(...)`)
> and already uses it - but only for cells with two or more paragraphs. The one-paragraph path, which is
> exactly where that patch fires, ignores it and puts the text at the foot of the row. So the arm was to
> give the one-paragraph path the sibling branch's own expression, unchanged, and hope it kept the 8 and
> dropped the 6.
>
> It does not. On `price-list-2col-dense-right-aligned` the arm gives 27.89 -> 2.69, identical to the tail
> patch to the decimal. On `marksheet-subject-left-marks-right`, the document the tail patch broke, it gives
> 10.71 -> 18.42 - the same damage, marginally worse than 17.93. Two arms, two mechanisms, one trade: the
> variable that decides it is not where the baseline is.
>
> The reason is measurable and it is an instrument defect. `yOf` returns exactly 0.800 of the row's edge span
> on 930 of the 1,214 cells that carry the field - 76.6 % - and 0.8 is `LINE_BASE`. The guard
> `wantPt >= LINE_BASE * cellSz` therefore cannot tell the page's measurement from the writer's own default,
> and on the two documents that decide the trade both cells sit at 0.800 and move in opposite directions.
>
> Nothing was landed because rule 3 forbids it: a document got worse. The engine is back on
> `ebbffd9f8191d9ca` and `regress.py --check` passes. The finding is committed with both measurements and the
> blast radius (48 of 105 scanned documents fire the branch, 19 in every cell), so the next run does not have
> to re-derive the trade or the population.

### The run before this one said

> **The 15 Nov regression has a cause, and it is one constant - but the fix it wants is a trade, not a win, so it was not landed.**
>
> The baseline was reproduced before anything was blamed on it. The engine at `b9919e00` (16 Nov, the
> last commit before the reference) was compiled in a worktree and converted `table-with-no-header-row`.
> Scored with p2w.py's own `render()` and `position()` on this pod, today's LibreOffice: share1 18.47,
> share5 **0.61**, median **0.96**, max **11.52** - the baseline CSV to the digit. The 84-document rise is
> a real engine regression, not a pod or renderer difference; that hypothesis is refuted, not argued.
>
> The two .docx files then name the mechanism. 26 rows of that one table differ and nothing else that
> carries height: baseline `w:trHeight w:val="360" hRule="atLeast"`, HEAD `350` - exactly 10 twips,
> 0.5 pt, per row, and 26 rows of it is the measured median 4.80 pt at mid-table and 16.80 pt at the foot.
> The line is `DocxWriter.java:6750`, `rowHeightTw -= ROW_RUNG_UNDER_TW` with `ROW_RUNG_UNDER_TW = 10`,
> added 27 Nov to land a row on GOOGLE's pixel staircase. LibreOffice does not lay that staircase: under
> `hRule="atLeast"` it lays the declaration, so the rung is a straight loss per pitch-bound row.
>
> The corpus measurement: `ROW_RUNG_UNDER_TW 10 -> 0`, 244 converted, 239 scored on engine
> `9e0ba1d810b72de6`, every document scored on both engines with the same instrument. **51 better, 166
> same, 20 worse, mean share5 6.55 -> 4.28.** The eight worst regressions come back to or below their
> 15 Nov value - table-with-no-header-row 46.58 -> **0.61**, boq 41.48 -> 0.63, very-long-single-column
> 38.84 -> 2.36, balance-sheet 36.69 -> 0.21, electricity-bill 36.78 -> 1.33, salary-slip 35.15 -> 0.73,
> table-across-page-break 33.52 -> 0.53, mutual-fund 27.80 -> 0.21.
>
> It was not landed because 20 documents got worse and three badly: `71_invoice_space_aligned_no_rules`
> 14.32 -> 26.99, `03_stamp_vertical_90deg` 23.28 -> 34.38, `table-inside-two-column-page` 30.72 -> 35.87.
> The rung is a Google-side correction and share5 is a LibreOffice number, so this trades a large
> LibreOffice gain against an unmeasured Google effect on those 20 - the mistake the brief records by name.
> The next attempt is written down: take the rung only where the declaration is one pixel over the page's
> own pitch (the condition it was built for), then measure those three in Google.
> `FINDINGS/ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` and
> `FINDINGS/ROW-RUNG-ZERO-CORPUS-DIFF-06DEC-fixer.csv` (239 rows).
>
> Two more things were measured rather than assumed. The prompt's queue is stale: the column fix
> (`627669db`) and the drawn marks (`8c2eef47`) are already in HEAD, verified live at
> `TxtWriter.java:769-910` - journal-2col 6.31, 66_two_col 2.92, 361_catalogue 0.00. And 4 documents
> cannot be scored at all (`041122-Account_Opening_Form`, its fillable twin, `Prakashan_Print_Fidelity_Handbook`,
> `324_loan_amortisation_schedule`) with **identical rendered page counts on HEAD and on the patched
> engine** - a pre-existing page-count mismatch that makes `rank.py` refuse at 239/243, which is why the
> gate's third leg cannot be earned on HEAD either. That is the first thing the next run should take.
>
>
> > One attempt, measured, reverted - and the measurement is the run's product.
>
> **The class was chosen on worth, and worth is why it was taken.** `classpick.py --leverage` puts
> `18_displacement` at 52.9 clean documents and `t07_symbol_counts` nowhere near the top, but the
> displacement lever was priced by the last two runs and refused twice: the whole-row rung restores
> 35 documents and costs 5 Google-clean ones, and this run's own sub-agent re-derived that trade from
> the 28 Nov rung0 table (46.58 -> 0.61 on the head document, `-5` clean). A change that makes a
> document worse is not available, so the docx side had nothing to buy in 90 minutes. The .txt side
> did: 13 documents fail, 9 of them on one check, and `.txt` scoring is seconds a document rather
> than a 43-minute corpus pass.
>
> **What the census found is that the .txt is right and the instrument is wrong.** On `eq-inline-01`
> the single "invented" symbol is U+221A. The page draws a square root - rendered at 300 dpi the line
> reads `T = 2π√(m/k)` - the embedded CMEX10 program says `dup 112 /radicalbig put` in cleartext, and
> the writer emits U+221A. `get_text()` reads that same code as the letter "p" and `get_texttrace()`
> returns U+FFFD, so the SOURCE side asserts a character the page never drew and charges the writer
> for one invented symbol plus the word boundaries it broke: `t01` 91.9, `t12` 1 invented word on the
> same document. One defect counted as three checks on five documents.
>
> **The repair was built, measured, and did not fire.** A static `TEX_ENCODING` table read out of the
> six corpus documents' own font programs (90 entries, no new dependency), a `_tex_table()` keyed like
> `_annex_d`, and a wildcard alignment for the glyphs the trace cannot name. Measured after: every
> one of the five documents unchanged, `eq-inline-01` still `source=7 txt=8`. Instrumentation showed
> `tex_by` populated and the face resolving, but the radical's span dropped between the
> `len(stext) != len(chars)` guard and the alignment block - 51 of 946 glyphs reach the mapped branch
> and none carries U+FFFD. The repair is one branch away; it was reverted rather than left in the tree
> as dead code, and the next run has the location.
>
> **What would have made this a landed attempt, said plainly:** the naming had to go BEFORE the length
> guard. That is a 20-minute edit and a 5-minute measurement. It was not reached because the first
> half of the slot went to the two refusals above and to reading the gate, and the second half to
> proving the patch wrong rather than shipping it.
>
> **The gate was not what refused this run.** `regress.py --check` and `measure_gate.py` were read
> first; nothing was committed that needed them to say no. The `.txt` store was re-scored for 20
> documents by `txt_rank.py`'s rotation during the slot and reads 244 scored, 231 clean, 13 failing
> before and after - no verdict moved.
>
>
> Two attempts, both measured, both refused - and each refusal is a fact the next run can use.
>
> **The whole-row charge was the run's real shot, and it was paid for.** The relay had proved it on 12
> documents and could not afford the corpus pass. This run converted all 244 and scored all 243 on the
> patched engine. The patch does what it promised: price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27,
> 74_balance_sheet 4.80 -> 0.03, eight documents better. But it regresses six, and the two large ones are
> not drift: the HEAD engine, rebuilt and re-scored on this pod, gives marksheet 10.71 and 68_journal 5.29
> exactly - so 10.71 -> 17.93 and 5.29 -> 9.60 belong to the diff. `regress.py --check` refused, and the
> patch has no sub-part to drop, so it was reverted rather than half-landed. The discriminator is already
> in the numbers: both broken documents are cells where the trailing paragraph pushes content past the row
> height, and both fixed ones are not.
>
> **Word placement was closed on both named blockers and still cannot pay.** TXT_CHARW now measures 3.60
> (the glyph-count prescan gave 4.8), the space-glyph trigger fires, and 406's own header lands OF at 27
> and INDIA at 32 where the page drew 27 and 33. displaced_gt3 falls on four of six documents and no
> document's words change. It closes no document because no check charges word position - the same
> finding the relay wrote on 05 Dec - and the change sits in `PdfToWord.textOf`, which `scope.py` maps to
> "both", so it would demand a docx corpus pass for a .txt-only gain.
>
> The pattern is the one the handoff names: the number that decided each attempt was the one printed
> before the change was trusted - TXT_CHARW=3.6000001, OF@27, marksheet HEAD=10.71.
>
>
> The repair this run reached is in the shared glyph -> character path, so `scope.py` puts it in
> **docx** scope, and a docx commit needs a full-corpus re-measure. The census that bounded the
> class finished at 08:20; the 06 Dec finding measured that pass at ~43 minutes and the slot had
> 28. An unmeasured engine change is not landable, so none was made.
>
> `regress.py --check` and `measure_gate.py` were both run first, at 07:52, and both pass - the
> gate is not what refused this run. `regress.py --check` prints PASS (nothing worse in the .txt,
> the table matches engine `ebbffd9f8191d9ca`); `measure_gate.py` prints READY, 243 of 244 scored.
>
> **The U+FFFD class is worth exactly 2 documents, and its premise was wrong.** Every one of the
> 244 converted `.txt` and `.docx` was read and counted: 2 documents carry U+FFFD, 254 characters
> in the `.txt` and 282 in the `.docx`, 127 and 141 each, both the account-opening form pair, both
> already at 8/10 in the `.txt` store. The 03 Dec finding says the writer fails to turn an `fi`
> ligature back into two letters; the source PDF does not declare an `fi` ligature at all. PyMuPDF
> reads that glyph as **U+0124** and the engine writes **U+FFFD** - three answers for one glyph,
> and neither reader is authoritative. Expanding on one side only moves the defect into
> `t01`/`t03`/`t07`, which is what the 03 Dec run measured when it stripped the character. The
> independent evidence is the glyph name in `Effra-Regular`'s embedded font, and this run did not
> extract it. Write-up: `FINDINGS/FFFD-CENSUS-IS-TWO-DOCUMENTS-AND-BOTH-READERS-DISAGREE-06DEC-relay.md`.
>
> **The whole-row-charge patch was re-tested at HEAD and its blast radius refuted.** It still
> applies cleanly and compiles, but it changes `word/document.xml` on **58 of 244** documents, not
> the 12 the 06 Dec finding sampled, and no AFTER score was produced, so "nothing got worse" is
> unmeasured across 58 documents while `benchmarks/RANKING.csv` still holds the pre-patch number.
>
> **The class ledger has no txt in it.** `attempt.py` refused `FFFD_LIGATURE`: the ledger is keyed
> by `benchmarks/DEFECT-CLASSES.md`, built from `RANKING.csv` (docx, 243 of 244). No `.txt` check is
> a class there, so the 13 failing `.txt` documents can never be recorded as an attempt on their own
> class and never reach `classpick.py`'s rotation. This attempt was filed under `04_chars_missing`,
> the Google check the same U+FFFD damages - a misfiling the ledger forced.
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | does the page-baseline arm separate the 8 fixed from | 12:05 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:33 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **25.6 min** — from 11:33:26, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `relay: reducing agent's corpus scan dumps`
- `relay: writing the write-time-predicate finding`
- `relay: measuring HEAD docx for the two probes`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 87 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
## The arm this run measured, in numbers

The one structural idea neither of the previous two runs had tried: `DocxWriter` already knows the page's
own baseline (`cellBaseY = yOf(t,r,c)`) and already uses it - **but only for cells with two or more
paragraphs**. The one-paragraph path, which is exactly where the tail patch fires, ignores it and pays the
whole shortfall as `w:before`, putting the text at the foot of the row. The arm gave the one-paragraph path
the sibling branch's own expression, unchanged. It compiled (`engine built - ConvertAll ready (39s)`).

HEAD was measured in this run from the corpus `pod-prep` had just converted on the same engine, so before
and after share one instrument.

| document | HEAD share5 / median / max | this arm | 05 Dec tail patch |
|:--|--:|--:|--:|
| `price-list-2col-dense-right-aligned` | 27.89 / 2.40 / 8.64 | **2.69 / 0.96 / 7.20** (-25.20) | 2.69 / 0.96 / 7.20 |
| `marksheet-subject-left-marks-right` | 10.71 / 1.92 / 7.68 | **18.42 / 2.40 / 8.16** (+7.71) | 17.93 |

HEAD reproduces the stored table to the decimal on both, so the deltas belong to the diff.

**The arm is the same lever, not a third one.** It buys exactly what the tail patch buys on the same
document by the same amount, and pays the same price where the tail patch broke one. Two mechanisms, one
trade.

Why: `yOf` returns **exactly 0.800 of the row's edge span** on **930 of 1,214** cells that carry the field -
**76.6 %** - and 0.8 is `LINE_BASE`. The guard `wantPt >= LINE_BASE * cellSz` cannot tell the page's
measurement from the writer's own default. Both documents that decide the trade sit at 0.800 and move in
opposite directions. The 24 other ratios in the store (0.3125, 0.7, 0.5641, ...) are the cells where the
page was actually measured.

Blast radius, from the engine's own `-Dp2w.rowChgDbg=1` dump (10,069 cells, 105 documents): the branch
fires on **every** cell of **19** documents, on **some** cells of **29**, and never on **57**. 48 of the
105 scanned are touched by any change here - a two-document probe refutes an arm, it can never land one.

Not done, plainly: no Google render (both measurements are the LibreOffice pixel proxy, which is enough to
refuse the change and cannot show a win); no corpus pass, so nothing landed - rule 3 refuses `marksheet` at
+7.71 and the engine is back on `ebbffd9f8191d9ca` with `regress.py --check` passing. One agent was deployed (recorded in `HANDOFF.json`) and returned `partial`: the 14-row structural table and
the negative result, no corpus count. Its raw dumps were reduced here into the blast-radius numbers above.
A second was not started - an unattended run has no one to answer a later result, and the first had already
used the window.
