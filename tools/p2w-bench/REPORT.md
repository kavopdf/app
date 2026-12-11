# Fixer report - 2026-12-12 01:58

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 01:58 → running IST · 15 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 38 documents |
| 3 or more | 138 documents |

## Progress

| Check-instances passing | **8827** of 9618 (91.8%) on 221 documents |
| Check-instances still failing | **791** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **221** re-measured on this engine - **0** of the 221 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **23** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:09 | **reverted** | None/None | 4 Google-render levers measured and refuted: tcPr/noWrap on all 92 cells, tblLayout autofit with no tcW/gridCol, trHeight hRule=exact on all 11 rows - each exported render is byte-identical in layout |

## Why nothing moved, in this run's own words

> # Why nothing moved - slot 01:58 IST, 12 Dec
>
> **Short answer: I refuted four candidate levers on the Google page-count class with five exported
> Google renders, landed the tool that made those refutations cheap, and wrote the diagnosis. No
> document became clean and the refusal counts did not move.**
>
> ## What Stage A needed, and what was left to try
>
> Both refusal counts were above zero at claim - Google 23, LibreOffice 7 - so `[page-count]` was the
> only row I could take. `skip.py --status` shows 17 open `page-count` rows and 3 of the class-level
> ones already skipped at 6-10 attempts, and the 11 Dec findings had already refuted: the raw cell
> charge, the net-of-slack correction, the body-gap payment, the document grid, the pitch-in-line
> scoped arm, the auto-box rewrite as a lever, and `w:trHeight hRule="exact"` on the general path.
>
> So the question was not "which constant" but "is the model even looking at the right thing".
>
> ## What I measured first, before changing anything
>
> `-Dp2w.debugBudget=1` on `eq-matrix-05`:
>
>     BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
>     CELLGAP grow=3904 paid=3904 written=4543 extra=4560 budget=16836
>
> The model says the page fits with 3829 twips of slack **after** the landed CELLGAP arm has already
> paid all 3904 twips of cell growth. And the source's lowest ink is at 496.8 of an 841.9 pt sheet -
> the page is 59 % empty. A page that empty does not spill by a hair. So the model and Google are not
> disagreeing about a constant; they are disagreeing about the document.
>
> ## The measurement that answered it
>
> One exported Google render of the shipped `.docx`, read with the new tool:
>
>     source  page 1  words 149   y  68.8 .. 496.8  (428.0 pt of content)
>     Google  page 1  words 129   y  83.4 .. 815.6  (732.2 pt of content)
>     Google  page 2  words  43   y  84.9 .. 163.7  ( 78.8 pt of content)
>
> **The same 149 words occupy 428 pt in the source and 811 pt in Google.** LibreOffice on the same
> `.docx` lands at 71.8 .. 496.6 - the source's own extent to within 0.2 pt. So the `.docx` describes
> the page faithfully, LibreOffice reproduces it, and Google lays it twice as tall. That is not a
> pitch error and not an overrun, and no constant on the existing sum can pay it.
>
> The line-by-line table says where: the source draws `a11 a12` as one line at y=132.3; Google lays
> `a`, `11`, `a`, `12` as four successive lines at 13.4 pt pitch. They are table cells, and each row
> is declared `<w:trHeight w:val="131" w:hRule="atLeast"/>` - 6.55 pt - for 10.5 pt type. Google
> honours `atLeast` and grows the row to its content; LibreOffice honours the cell's
> `w:line="1" w:lineRule="exact"` and keeps the declared 6.55 pt.
>
> ## Why the four arms I ran are worth more than the page counts
>
> Each variant is the shipped `.docx` with one thing changed, exported through Drive. Three of them
> came back with a layout **identical to the control to 0.1 pt** - same per-page word counts, same ink
> extents. A page count that stays at 2 is ambiguous; a layout that does not move by a point says
> Google is not reading the construct at all:
>
> * `w:tcPr/w:noWrap` on all 92 cells - identical. Google does not implement it for cell content.
> * `tblLayout` autofit with every `tcW` and `gridCol` removed - identical.
> * `trHeight hRule="exact"` on all 11 rows - identical.
> * all 36 `wp:anchor` shapes removed - still 2 pages.
>
> And the fifth, run as this finding's own falsification, killed the fix I had written down: raising
> `trHeight` to 400 tw moves the layout (so `atLeast` **is** honoured) but does not clear the refusal.
> "Declare the row at max(drawn, 1.18 em)" is not a fix and must not be attempted.
>
> ## What I did not do, and why
>
> I did not write a sixth engine arm. The remaining lever is the construction - the writer emits one
> table row per sub-line fragment - and merging same-baseline fragments into one line touches every
> document in the corpus. Landing that on the LO leg without a full 43-minute re-score would be
> claiming an improvement I had not measured, and the last four runs' refutations were all arms landed
> before that measurement existed.
>
> ## What the slot produced instead
>
> `tools/p2w-bench/gmeasure.py` - one `.docx` through Drive, page count, ink extents, and a
> source/Google line diff. Five arms in one slot, each one upload and one export. Every previous
> page-count arm in `FINDINGS/` cost a corpus pass or was refuted on two documents and killed by
> someone else's run; this is the instrument that makes the next arm a two-minute question.
>
> The `.txt` leg is untouched by any of this: 233 clean, 11 failing, and its own gate fails on
> population rows that were already failing at HEAD.

### The run before this one said

> # Why nothing moved — slot 00:00 IST, 11 Dec
>
> **Short answer: I fixed the pipeline instead of a document, and the one engine lever left for
> `[page-count]` was measured to be unavailable. No document became clean.**
>
> ## What STAGE A needed and what I found
>
> Both refusal counts were above zero at claim (Google 23, LibreOffice 7), so STAGE A is the only
> work and `[page-count]` the only row. `pending.py` lists 15 `[page-count]` rows; the previous run
> had already spent four attempts today on `300_prescription_rx` and `320_balance_sheet_statutory`
> and refuted all four. So the question was what is left that nobody has tried.
>
> ## Why no fifth arm was written
>
> I measured the budget arithmetic on six of the refused documents with `-Dp2w.debugBudget=1`. On
> every one, Google's charge (`extra`) is 1271–19944 twips — 63 pt to 997 pt — against a page whose
> whole surplus is 13–41 words and one drawing. The page rewrite pays that by raising `ctx.autoPage`,
> which writes `w:lineRule="auto"`; Google honours `auto` as its own line box, which is **taller**
> than the hairline it replaces. The rewrite is therefore paying a debt in a currency the payer does
> not accept, and no `(before, line)` pair can do better — the 12 Dec finding proved that from the
> LibreOffice side (advance = before + line, baseline = before + 0.8 × line).
>
> The 12 Dec finding's proposed next arm was `w:trHeight hRule="exact"` on the general table path.
> Measured in the bytes this run: `payslip-label-left-amount-right.docx` carries 18 `atLeast`
> declarations, and `atLeast` is deliberate — `DocxWriter.java:1417` says a taller line only advances
> the row, and `:83` says both readers honour the declaration under `atLeast`. Under `exact` a row
> whose declared height is the model's own sum clips what the renderer puts in it. That trades a page
> count for lost text, which is a worse document. I did not write an arm I expected to make documents
> worse, and I did not record an attempt for a change I did not make.
>
> ## What I did instead, and why it was the right use of the slot
>
> Three defects in `round.py`, each measured in this run's own slot before it was touched, all
> committed and pushed (`beb2cb670`):
>
> 1. `_run_record("start")` stamped `started_ts` with `time.time()` — ten seconds after the claim
> here, and **98.15 minutes** on the re-claim the claim's own warning tells a run to make. That is
> the user's "the fixer runs are too short", in the pipeline's own numbers.
> 2. `claim()` wiped `RUN.json` before the push and the archive branch then read the record it had
> just written — so **every** claim archived its own live run as "killed - never released the
> slot" and reset its attempts to 0. This run's own claim appended one at 23:59:46; 37 of the 60
> entries in `RUN-HISTORY.json` are that phantom. That is the 43 % of claims that "die".
> 3. The release gate read `ROUND.json["fixer"]["agents"]`, which `claim()` never cleared and which
> **nothing in `tools/p2w-bench` writes** — measured live, two entries stamped 07:10 and 07:24
> from a run seventeen hours earlier counted as this run's agents. A run that deployed no agent
> would have passed the "two agents" refusal on someone else's work.
>
> No gate threshold was moved. `_agents < 2`, `done < 3` and the frozen-backlog test are what they
> were; what changed is that the stores they read now describe the run they are printed against.
>
> And the instrument STAGE A never had (`e66233a76`): `tools/p2w-bench/pagecount.py` prints the
> page-delta table — source, Google, LibreOffice, signed delta, surplus-page census, which renderer
> refuses — from the two stores, measuring nothing. Before it, every run re-derived that table in a
> throwaway heredoc and no two runs agreed.
>
> ## What the next run should do first
>
> `python3 tools/p2w-bench/pagecount.py` — then take `newsletter-3col-header-footer`, whose
> `written` (16847) exceeds its own `budget` (16836) by 11 twips before any renderer is involved.
> That is a defect no cell construct can reach and it blocks the LibreOffice leg on its own. After
> that, the class needs a construct from outside the paragraph — a real footer part, so the trailing
> 13–41 words stop consuming body height.
>
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).

Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **55 min ago** |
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
| Slot window | 01:58 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 12 |
| Longest silence | **10.4 min** — from 01:59:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 10 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 249 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
