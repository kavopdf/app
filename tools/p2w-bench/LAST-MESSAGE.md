# P2W Fixer - Run Report

**13 Dec 2026 · slot 12:57 → running IST · 20 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:04 | **reverted** | None/None | tab-at-drawn-x fragment merge: Google 2->1 pages (CLEARED) but LO share5 25.48->42.20, a document made worse - reverted |
| 13:17 | **reverted** | None/None | single-sheet cell box with advance>=box guard: LO 1->2 pages (a new LO refusal), 47 auto cell paragraphs vs 13 - reverted |
| 13:17 | **reverted** | None/None | single-sheet flow-auto (ONE_SHEET_AUTO, cells excluded): Google 2->1 pages CLEARED but LO share5 0.90->87.53 - worse, reverted |

## Why nothing moved, in this run's own words

> Three arms were built and measured on the refusal class and none of them can land, and the reason is
> the same each time: this class cannot be bought without a document getting worse somewhere.
>
> The class is a PITCH overrun, not a line split. Four of the one-page-to-two refusals were rendered
> through Drive and measured line by line: every one draws the same number of lines as the source and
> lays them 2.9 to 6.0 pt further apart. So the fragment merge that this run built first was aimed at
> the wrong mechanism - and the measurement said so plainly, because it reached exactly one of the
> sixteen.
>
> The lever that does address a pitch overrun is the automatic line box, which moves the pitch out of
> `w:before` into `w:line` so Google lays its own box instead of its own box plus the whole pitch. Three
> scopings were measured. The unscoped flag clears 2 of 5 in Google and takes 300_prescription_rx from 1
> page to 2 on the LibreOffice render - a new refusal. Scoped to single-sheet documents and flow lines
> only, it is LibreOffice page-count free on all 19 refused documents and clears 1 of 12 in Google, but
> share@5px rises on 3 of 19 and the document it clears is the document it destroys:
> script-devanagari-heavy-08 goes 0.90 -> 87.53. Adding the cell box back with a guard that only applies
> it where the leading has room for it makes it worse, not better: 47 of 300's 56 paragraphs became auto
> where 13 had, and the page still went to 2.
>
> Google is primary, but primary does not license a document getting worse. Every version of this lever
> trades one renderer for the other, so the engine is back at HEAD and the gate passes on the tree.
>
> What the next run inherits is the number nobody has measured: Google's actual line box for the
> substituted face on one of these documents, taken directly. AUTO_LINE_EM is 1.15 em and
> GOOGLE_LINE_EM is 1.18 em, and the deltas measured here imply Google is laying 1.35 em or more. Both
> constants are corpus-wide, and script-devanagari-heavy-08 says the box is not one number across
> scripts.

### The run before this one said

> The refusal class was treated as one defect and it is not. This run built the arm the 12 Dec finding
> named and did not build - one paragraph per drawn line, a tab stop at the x the page drew each
> fragment - and it worked on the renderer that matters: `eq-matrix-05` went from 2 Google pages to 1,
> the first time this document's refusal has moved in three attempts.
>
> It still cannot land, and the reason is the one the last two runs kept tripping over: the merged line
> is written by `flowRow`, which charges a row an automatic 1.15 em line box, where the fragments were
> four paragraphs each charged a hairline `exact` line of 0.65 pt. In LibreOffice the page grows 153 pt
> over 26 lines and `eq-matrix-05`'s share@5px goes 25.48 -> 42.20. A document got worse, so the engine
> is back at HEAD.
>
> The measurement that matters more is the blast radius. The same arm was converted and rendered on the
> other eleven one-page-to-two refusals and every one of them is byte-identical in score. `touching`
> does not fire on them at all. So the 16 Google refusals are not one class: a fragment merge could
> never have cleared more than one document, and any run that spends a slot on "the refusal class" as a
> single mechanism is buying one page for one document.
>
> What this leaves the next run: the row path and the single-box path disagree about line height
> (auto 1.15 em against hairline exact), and that asymmetry is what makes a merge that should be
> height-neutral grow a page. That is a change with its own corpus-wide blast radius and it is the next
> thing to measure, alone, before any further merge work.
>
>
> The page-count class was blocked by a claim, not by a measurement, and this run killed the claim.
>
> Three attempts on 13 Dec (05:57, 06:26, and the one before them) scored the box-dependent line charge
> on the LibreOffice/ink leg and reported it as nearly good: 85 documents better, LibreOffice refusals
> 7 → 3, 4 documents worse. Each time it was reverted for the 4, and each time the next run was told the
> missing piece was a discriminator for those 4.
>
> It was not a discriminator. Nobody had put the variant through Google. This run did: both builds, 30
> documents, `gpage.py` with a unique name per arm, and Google refuses **28 of 30** where HEAD refuses
> 16. Twelve documents that pass today the variant refuses. The reason is mechanical and now written
> down: the variant charges a hairline `w:line` 3 twips a line where the constant form charges 246, and
> Google lays a hairline line as a real line — so the page test stops firing, the rewrite arm stops
> running, and the pages it was rescuing overflow. LibreOffice honours the hairline, which is why the
> LO leg read the other way and why an arm that looked like 85 wins was 12 losses.
>
> That is the whole reason nothing moved: the class's best-looking arm was measured on the renderer the
> user does not open. Google is primary; the arm is dead.
>
> The same lesson cost the second half of the run. `401_trifold_brochure`'s empty surplus sheet was
> blamed on the pinned table row for a night of attempts. Two byte-level arms say otherwise: unpinning
> the row leaves 2 pages, stripping the 26 anchored drawings gives 1. Then the merge pass (built,
> rendered) left 2, and the bisect left 2 for every subset smaller than seven — so it is the anchor
> cluster's aggregate, which means the defect is in **how many shapes the engine emits**, not where it
> puts them. 26 hairline shapes at the top-left corner of a trifold with fold marks is a fragmentation
> defect, and no page-geometry arm can ever pay it.
>
> What this run leaves: the line charge closed with 30 documents of Google evidence, three store page
> counts corrected from a named render instead of retyped, a bisect that names the right mechanism for
> `401`, and no engine change in the tree that was not measured.
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.0 h ago** |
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
| Slot window | 12:57 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **11.7 min** — from 13:05:39, after `writing the report` |
| Silences over 2 min | 2 |
| Time with no tool call | **18 min of 20 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `###################` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 39 min, found dead, no beat`
- `attempt 3/5 on page-count:eq-matrix-05 recorded, finding written, engine reverted`
- `writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The stage this run worked, and the two numbers that decide it

**STAGE A** - Google refused is above zero, so `[page-count]` was the only kind of row taken and no
new class was opened. Read live at the start of the run, on the engine in the tree `a8562a56bb5e7cb3`:

    python3 tools/p2w-bench/pagecount.py
      Google refused 16, LibreOffice refused 7, refused by both 4, Google-only 12

| | |
|---|---:|
| **Google refused** | **16** of 244 - the primary renderer, and the count that decides the stage |
| **LibreOffice refused** | **7** of 244 - the second gate |
| Documents clean, every check offered - Google | **13** of 244 |
| Documents clean, every check offered - LibreOffice | **66** (of the 228 pairs measured on both renderers) |
| Neither count moved this run | 16 -> 16 and 7 -> 7 |

Google first, LibreOffice second, and they are not the same measurement: 12 of the 16 are refused by
Google alone.

## Patches in hand

**None landed. Three arms were built, compiled, converted and measured, and all three were reverted
because a document got worse - not because they did not work.**

| Arm | Google | LibreOffice | Verdict |
|:--|--:|--:|:--|
| fragment merge, tab at the drawn x (`eq-matrix-05`) | **2 -> 1 page, CLEARED** | share@5px 25.48 -> 42.20 | **worse - reverted** |
| one-sheet flow-auto (`script-devanagari-heavy-08`) | **2 -> 1 page, CLEARED** | share@5px 0.90 -> 87.53 | **worse - reverted** |
| one-sheet cell box, guarded (`300_prescription_rx`) | 2 pages | **1 -> 2 pages - a NEW LO refusal** | **worse - reverted** |
| `-Dp2w.lineRule=auto`, flow + cells, 5 docs | 2 of 5 **CLEARED** (363, bus-timetable) | `300` 1 -> 2 pages | **worse - reverted** |

`git checkout` restored the engine; `regress.py --check` on the full corpus **PASSES** on the
committed tree - "no document got worse, and no new one joined the debt".

## Rows and attempts

| | |
|---|---:|
| Rows closed | **0** - nothing landed, and no row was proven unclosable |
| Attempts recorded | **3** - `eq-matrix-05` (3/5), `script-devanagari-heavy-08` (2/5), `300_prescription_rx` (3/5) |
| Documents rendered through Google | **21** - 5 HEAD controls, 5 unscoped, 12 scoped |
| Documents converted and rendered in LibreOffice | 19 refused documents, HEAD against each arm |

## What the measurement found, which is the run's real product

* **The class is a pitch overrun, not a line split.** Four refusals rendered through Drive draw the
  SAME number of lines as the source and lay them **+2.85 to +6.02 pt** further apart
  (`300_prescription_rx` 14.38 -> 17.23, `363_warranty_card` 14.12 -> 18.56,
  `330_cad_drawing_sheet` 14.24 -> 18.55, `bus-timetable` 16.40 -> 22.42).
* **The auto line box is the lever for that, and every scoping of it costs more than it buys** -
  measured three ways, on 5 documents in Google and 19 in LibreOffice with share@5px computed for all
  19.
* **`AUTO_LINE_EM` 1.15 and `GOOGLE_LINE_EM` 1.18 are both too small for these documents**, and
  `script-devanagari-heavy-08` says the box is not one number across scripts. That is the next
  measurement, and it is a measurement, not an engine change.

## What remains

* **Google 16 and LibreOffice 7 refused.** 12 are one page that Google renders as two, and 3 are
  9- and 10-page forms rendered at 12 and 13.
* Stage B is 238 pending rows away and has not started; it cannot start until both refusal counts
  read 0.
* Two FINDINGS committed this run carry every number above:
  `13DEC-TAB-AT-DRAWN-X-CLEARS-THE-GOOGLE-PAGE-AND-COSTS-THE-LO-PAGE-fixer.md` and
  `13DEC-THE-AUTO-LINE-BOX-CLEARS-GOOGLE-AND-THE-PIXEL-MEASURE-FORBIDS-IT-fixer.md`.

## How long the run took

Claimed 12:57 IST, cloned 12:54, report written at 13:26 - **32 minutes** at the time of writing.
`report.py`'s own "Slot window" row reads 8 min because `round.py` restamps the start when it inherits
a dead record - that is `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still
open, and it understates every run that recovers a dead claim (this one recovered a 39-minute claim
from 12:18).
