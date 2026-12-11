# P2W Fixer - Run Report

**11 Dec 2026 · slot 22:55 -> running IST**

**STAGE A.** Both refusal counts are above zero, so the only row worked was `[page-count]` and
nothing else was touched.

| | |
|:--|--:|
| **Google refused** (engine in the tree, `fd52b32025558764`) | **16** |
| **LibreOffice refused** | **7** |
| Google clean - pass every check offered | 13 documents |
| LibreOffice clean - pass every check offered | 66 pairs (221 paired) |
| Pending rows | 243 |
| Rows closed this run | 0 |
| Attempts recorded | 4 - `page-count:320_balance_sheet_statutory` (x2), `page-count:300_prescription_rx` (x2) |
| Patches landed | 0 |
| Patches preserved with their numbers | 1 |

The run opened on **7** Google refusals and 124 documents verified. The `gverify` cron measured 60
more documents through Google while this run was working, so the same store now reads **16 refused
and 13 clean over 184 documents verified on this engine** - the 9 extra refusals are documents that were never measured on
this engine before, not damage from this run. Both counts are printed here because a number that
moved for a reason outside the run still has to be reported as it now stands.

## What I did with the slot

`-Dp2w.debugBudget=1` on `300_prescription_rx` gave the arithmetic that names the defect:

```
BUDGET written=16002 flow=16071 extra=2751 pinned=927 cellGrow=1535 budget=16836
```

16002 + 2751 + 927 = 19680 against a 16836 budget, so the page rewrite fires - and in the bytes the
FLOW paragraphs on that page are `w:line="240" w:lineRule="auto"` (the construct that landed at
16:56 as `656a096d9`) while **every CELL paragraph is still the hairline `w:line="10"
w:lineRule="exact"`**. The cell is the unpaid term, because the two cell call sites read
`autoCellBoxes()` (a document-wide switch) and not `ctx.autoPage` (this page overruns).

**Arm A - the auto box, scoped to the rewritten page.** Refuted on the LibreOffice page count:
`300_prescription_rx` 1 -> 2 pages, `Prakashan_Print_Fidelity_Handbook` 10 -> 11, and the two
9-page `Account_Opening_Form` documents stay at 10. The cell's box is also its fill against its row,
so a natural box eats the row's spare height. A guard for the one-twip spacer cells (`300` has four)
changed those back to exact and the page was still 2.

**Arm B - the pitch in `w:line`, `w:before` at zero, scoped to the page.** LibreOffice page count
**identical on all 7** refused documents measured (source vs HEAD vs arm), and it **clears a Google
refusal live**: `320_balance_sheet_statutory` rendered 1 page through Drive against a 1-page source,
where HEAD renders 2. `300_prescription_rx` and `330_cad_drawing_sheet` stayed at 2 - their surplus
is the two-line disclaimer footer, not the cell pitch.

Then the gate refused it, correctly. Full corpus, 244 converted, 243 scored:

```
rank.py            : REGRESSION: 19 document(s) worse than baseline
regress.py --check : 53 document(s) move the debt and are NOT justified in this commit
                     03_stamp_vertical_90deg   22.80 -> 27.50
                     23_timetable_grid_txtpos  10.51 -> 23.16
                     29_dot_leaders_txtpos      0.00 ->  4.76  JOINED
```

LibreOffice places the baseline at `before + 0.8 * line`, so zeroing `before` keeps the advance and
moves every baseline by `0.8 * before`. Clearing one Google refusal is not worth 53 documents.

**Arm B narrowed by the shift** (inline only where `0.8 * before` is at most 20 twips, so no
baseline moves more than 1 pt) is refuted as a narrowing: `320` then gets **0** inline cells, so the
construct that cleared its refusal no longer fires. Narrowing by document is forbidden and narrowing
by shift kills the fix - both directions are now measured.

**All four arms are reverted. Nothing was landed.** The patch is kept, with its numbers, as
`tools/p2w-bench/PATCHES/12DEC-CELL-INLINE-ARM-REFUTED-ON-THE-LO-LEG.patch`, and the whole
measurement is written up in
`FINDINGS/12DEC-THE-CELL-LINE-BOX-CLEARS-320-IN-GOOGLE-AND-COSTS-53-LO-DOCUMENTS-fixer.md`.

## What that rules out, and what is left

Under LibreOffice's exact model a paragraph has two numbers and no more: advance = `before + line`,
baseline = `before + 0.8 * line`. Keeping the advance and moving the baseline is a pixel cost on
every document the arm touches; keeping the baseline is the identity. **There is no third option
inside the paragraph**, which is why the whole family of "rewrite the cell's spacing" arms is now
closed by measurement rather than by opinion.

The one lever left that the two readers treat differently without moving a baseline is the **row**:
`w:trHeight hRule="exact"` clips what a row cannot hold, while the engine writes `hRule="atLeast"`,
which lets Google's taller line box push the row and then the page. That is the next arm, measured
against these documents and this same debt list.

## One tool fixed, because it blocked the ledger

`pending.py` prints, on every row, `id: page-count:<document> <- pass this to skip.py --attempt and
attempt.py --class` - and `attempt.py` refused that exact string with "not a class in
benchmarks/DEFECT-CLASSES.md", `--force` included. A page-count row has no class, so the id the tool
hands out could never be written down and the ledger stayed empty for exactly the rows HARD RULE 0
orders a run to work. `attempt.py` now accepts a pending row id; the four attempts above are the
first recorded through it.

## Where the work stands

Google refused 16, LibreOffice refused 7, pending 243. The refusal count did not move this run: four
attempts are on the record with their numbers, one arm is proved to clear a Google refusal and
proved too expensive to land, and the next arm is named. That is a run that produced a closed
question and no clean document, and it says so.

---

## The tables report.py writes, verbatim

# P2W Fixer - Run Report

**11 Dec 2026 · slot 22:55 → running IST · 49 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **23** documents - one class fix finishes each outright |
| 2 checks from clean | 29 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **6661** of 7255 (91.8%) on 168 documents |
| Check-instances still failing | **594** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **168** re-measured on this engine - **53** of the 221 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 53 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **23** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:320_balance_sheet_statutory` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:36 | **reverted** | None/None | cell AUTO box scoped to ctx.autoPage (autoCellBoxes()//ctx.autoPage, with a spacer guard where auto's floor would fire): REFUTED on the LibreOffice page count - 300_prescription_rx 1 -> 2 pages (one f |
| 23:36 | **reverted** | None/None | cell pitch-in-line arm (w:before=0, w:line=before+line, exact) scoped to ctx.autoPage at DocxWriter 9121/9426: CLEARS the Google refusal live (2 pages -> 1, source 1) and leaves the LibreOffice page c |
| 23:39 | **reverted** | None/None | auto box with the FLOOR GUARD (spacingCell: if before+line-box < 0 keep exact), so a one-twip spacer cell is not turned into a 1.15 em line): the guard changed 4 spacer paragraphs back to exact (47 au |
| 23:42 | **reverted** | None/None | the inline construct narrowed by BASELINE_SHIFT_MAX_TW=20 twips (0.8*before <= 20, i.e. never move a LibreOffice baseline by more than 1 pt): REFUTED as a narrowing - 320_balance_sheet_statutory gets |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **25 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 22:55 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 235 |
| Longest silence | **21.1 min** — from 22:59:46, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **25 min of 48 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **3 min** | `##` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 243 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
