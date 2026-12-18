# P2W Fixer - Run Report

**18 Dec 2026 · slot 11:14 → running IST · 44 min**


## Which stage, and the two numbers that decide it

**STAGE A**, still the only work: `gverify.py --report` at the end of this run reads

    244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
    refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

so **Google refused 4, LibreOffice refused 0**. All of this run's measurements were taken on
`d68eac4fcd2fedff`, when both legs were current on it (244 of 244 rows each). **The engine then moved
under this run:** the :50 sandbox was alive and pushed `25fe506b0` at 06:23:49 UTC ("a key/value block
is one table, not two - Prakashan 12 -> 11 pages in Google"), so the tree now hashes
`4c4ab5349244b4f2` and `gverify --report` says google 244 of 244 current but **libreoffice 198 of
244** - the two halves are no longer on one engine, and a LibreOffice pass rate across them is a
comparison across engines. Google's count is unchanged by that patch: still **4 refused, 13 clean**.
The four are
`041122-Account_Opening_Form` (12 for 9), `Account_Opening_Form_Fillable_filled` (12 for 9),
`Prakashan_Print_Fidelity_Handbook` (12 for 10) and `eq-matrix-05` (2 for 1).

**Clean counts, both renderers, side by side: Google 13 pass every check, LibreOffice 68** of the
240 documents the matrix pairs. Google is the number that matters and it did not move.

**The slot, and a correction I owe.** The :50 run claimed at 05:21:31 UTC and beat for the last time
at 05:28:04, then went silent - no beat, no commit, for 46 minutes. I polled its beacon seven times
between 05:45 and 06:14 UTC, the beat never moved, so at 06:14 I released it with
`--release-dead-fixer` and claimed at 11:44 IST. **That call was wrong in outcome:** the same sandbox
pushed `25fe506b0` at 06:23:49, so it was working through a 55-minute stretch with no beacon beat, and
from 06:14:46 to 06:28 two runs worked the same tree. Nothing of mine touched the engine, so nothing
of theirs was overwritten. The rule was followed correctly and the *heartbeat* is the defect: a run
that works for 55 minutes without beating is indistinguishable from a dead one. That is written into
`BLOCKERS.md` with the timestamps, and the next run should make every long measurement beat.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 5 documents |

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 45 row(s) that are not this tree's document vs 199 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (62 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Patches in hand, and which landed

**None of mine, and nothing of mine landed.** The one patch that landed today is the :50 sandbox's
`25fe506b0` (Prakashan 12 -> 11 pages in Google, still refused at 11 for a 10-page source). No engine change, no build, no commit that moves a document, and
**0 attempts** in `ATTEMPTS.json`. I did not land an unmeasured engine change in the last half hour
of a slot: the register in `DO-NOT-REBUILD-REGISTER-16DEC-agent.md` is explicit that "a page count
that did not move is not evidence the pixel leg is safe", and a full-corpus pixel leg does not fit in
what was left. **Rows closed: 0.**

## What this run measured instead - three questions, two of them answered "do not build"

Every number below came from a command run in this slot.

1. **The carrier route for ruled-table cells - the 18 Dec finding's own item 1 - has ZERO
   instances.** `anchorShape` routes a box into `ctx.shapeCarrier` only when `ctx.inColumn` is true,
   a columnPage cell, and not for a ruled table's cell. I walked the four refused `.docx` the tree's
   engine emitted and counted `<w:drawing>` inside `<w:tc>`: **0 of 2653** (`041122`), **0 of 2656**
   (the filled twin), **0 of 502** (`Prakashan`), **0 of 36** (`eq-matrix-05`). `table()` writes its
   cells from `Table.CellPara` text only, so a ruled table never carries a box at all - the arm
   would change not one byte of any of the four documents.
2. **`eq-matrix-05`'s 36 boxes are not off the sheet and not inline, so its second page is flow.**
   All 36 are `wp:anchor`, `relativeFrom="page"`, 0.4-12.5 pt tall, at y 191.9-483.7 pt on an 842 pt
   sheet. That matches the recorded ledger (75 twips over the 16836 budget), and it means the 1200 tw
   (60 pt) shave already measured cannot reach a 75 pt deficit - a dose cannot pay a deficit the
   model does not contain.
3. **The "duplicate cell" is one column, and a naive duplicate rule would delete 58 date fields.**
   On `041122`, 65 adjacent cells repeat their left neighbour: **58 are single characters** (`D`,
   `M`, `Y` in the form's date boxes) and 7 are long (73-1329 characters) - all seven in the same
   **456 tw (22.8 pt)** column, each duplicating a **10636 tw** neighbour. The source PDF's page 7
   has no text column at that x (540 words; the rightmost is the page number at x 584.1). The engine
   already documents that exact cell (`DocxWriter.java` ~10290) and pays it by compressing its
   paragraph gaps. Its whole value was measured at **84 pt on a page that is 209 pt over**, so it
   clears no page count: it is a fidelity fix, not a Stage A fix.

Written up in
`FINDINGS/18DEC-THE-CARRIER-ROUTE-HAS-NO-INSTANCE-AND-THE-DUPLICATE-RULE-WOULD-EAT-DATE-FIELDS-18DEC-relay.md`.

## What the two agents measured (both finished inside this slot)

**1. The `pgcensus` instruction is withdrawn - the census double counts.** `probe-docx/041122-HEAD-268e6cef.docx`
reproduces the brief's page-8 figure exactly (103099 tw from one 33-row, 33-`cantSplit` table), and
decomposes as 14810 (`Σ w:trHeight`) + 35509 (`Σ w:before` over 203 in-cell paragraphs) + 52780
(203 x 260, the mark box it substitutes for `lineRule="exact"`). Against the source PDF's own drawn
rules on page 8 - 34 long horizontals, 33 bands, table height **742.05 pt** - the docx's `Σ trHeight`
is **740.50 pt, 0.2 % below the page**. The writer's row geometry is faithful; the census's per-page
figure is 6.96x the table's own height, and the 20418 pt document total is 2.70x the 7577 pt
LibreOffice lays and 2.02x Google's 10104 pt.

**2. The in-cell gap is corpus-wide, and 041122 is only 30th.** Ratio = `Σ w:before` inside cells /
`Σ w:trHeight`, over every top-level table of all 244 converted documents (152 carry one): median
**1.489**, p90 3.062, max 9.953; **99 of the 152 exceed 1.0 and 44 exceed 2.0**. Worst is
`375_attendance_register` at 9.95 (13 rows, 208 pt of rows, 2070 pt of in-cell gaps). Of the four
refused: `eq-matrix-05` **3.88 (8th)**, `041122` **2.27 (30th)**, its twin 2.20, `Prakashan` 1.27.
And the zero-height carrier paragraphs (`w:line="1" lineRule="exact"` in a cell) are a *different*
population: corpus-wide 60 documents, 1845 paragraphs, of which **`041122` (568) and its twin (560)
hold 61 %** - the construct that a renderer ignoring `exact` bills a full line box each.

## What remains

* **Stage A: 4 Google refusals, 0 LibreOffice.** The cheapest clear on record is `eq-matrix-05` by
  `-Dp2w.lineRule=auto` (Google 1 page, LibreOffice 1, measured twice on 17 Dec); landing it costs one
  full-corpus Google measurement, hours of Drive calls, plus the pixel leg.
* The two 12-page forms are one defect, and the instruction the last run left for them does not
  survive its own tool - see the census correction above. `pgcensus.py` reads 3778 / 1365 / 877 / 2645 / 5248 / 3150 pt on pages 1-3 and
  7-9 of an 842 pt sheet, and the last run read that as "the writer never charged those blocks against
  a sheet". The per-block listing says otherwise: page 8's 5248 pt is **one `w:tbl` of 33 rows whose
  `w:trHeight` values sum to 103099 tw**, charged whole to the page its page-break carrier sits above.
  The nine pages sum to **20418 pt** while LibreOffice lays the document in 9 sheets (7578 pt of
  paper) and Google in 12 (10104 pt), so a per-page total 2.0-2.7x the paper both renderers use
  cannot be read as "this page declares more than one sheet". Reconcile one page against a renderer's
  laid height before building on the census. Stripping all 2653 anchors is already measured to be
  worth exactly one of the three surplus sheets, and that measurement stands.
* 151 pending rows wait behind Stage A and are not touched while either refusal count is above zero.

## How long this run took

Sandbox started 11:14 IST, slot claimed 11:44 IST, work finished 12:10 IST: **56 minutes**, of
which the first 30 went to proving the :50 run dead rather than taking a slot that was still
beating. The header above carries `report.py`'s own live count at the moment it was generated, which
is the only clock this report quotes. That is short and it is the true number - `report.py`'s header above computes it from
`RUN.json`'s own timestamps, and I first wrote 1 h 39 m into this section by reading a clock instead
of the file; the validator's duration check is what caught it. `round.py` had restamped
`started_ts` to the claim, so this run set it back to its own start (11:14) and left the reason in
`RUN.json.window_note`.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 11:52** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-03` | does pgcensus per-page height correspond to laid geo | 11:56 | - | - |
| `00_pB-04` | how big is the in-cell w:before gap corpus-wide | 11:56 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:14 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 196 |
| Longest silence | **4.6 min** — from 11:18:13, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 2 |
| Time with no tool call | **7 min of 42 = 16%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `######` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `measuring the corpus on the patched engine 4c4ab534 (78/243); patch in hand: Prakashan 12->11 pages in Google,`
- `fixer released (dead claim, not this run's)`
- `relay: slot taken from dead :50 claim; Stage A on the 4 Google page-count refusals`

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

