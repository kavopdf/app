# P2W Fixer - Run Report

**18 Dec 2026 · slot 06:55 → running IST · 37 min**

Stage **A**. Google refused **4**, LibreOffice refused **0** - while either is above zero the only
legal row is `[page-count]`, so that is the only kind of work this run took.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 5 documents |

## Progress

| | |
|---|---:|
| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 45 row(s) that are not this tree's document vs 199 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (58 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (254 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

Both numbers, side by side, Google first. Google is the renderer the user opens; LibreOffice is the
second gate that decides whether a document survives Word.

## The four Google refusals, and what this run did to them

    Google refused: 041122-Account_Opening_Form            renders 12, source 9
    Google refused: Account_Opening_Form_Fillable_filled   renders 12, source 9
    Google refused: Prakashan_Print_Fidelity_Handbook      renders 12, source 10
    Google refused: eq-matrix-05                           renders 2, source 1

Three arms, all built, converted and measured. None landed; all three are recorded in `ATTEMPTS.json`
against `00_page_count` as attempts 144, 145 and 146, with their numbers.

| attempt | change | LibreOffice pages | pixel leg (share@5) | verdict |
|---|---|---|---|---|
| 144 | hairline kept, `lineRule="exact"` -> `"auto"` | 041122 9 -> **14**, Fillable 9 -> **14**, Prakashan 10 -> **12**, eq-matrix-05 1 -> 1 | not reached | refuted |
| 145 | `w:line="240"` `auto`, only where the remainder does not floor | **9 / 9 / 10 / 1, unchanged** | eq-matrix-05 23.67 -> **32.39**, Prakashan 68.53 -> **68.95** | refuted |
| 146 | charge `anchorShape`'s carrier paragraph to `googleExtraTw` at the carried line's size | eq-matrix-05 **1, unchanged** | eq-matrix-05 23.67 -> **30.52**, max_pt 39.84 -> **75.84** | refuted |

A one-paragraph probe through LibreOffice settles why. At 10 pt text, `w:lineRule="auto"` with
`w:line` of 6, 12, 24, 48 and 120 twips **all advance the same 5.70 pt**; only 240 twips advances
the natural 10.60 pt. LibreOffice will not lay a proportional line below half its natural height.
Google's floor is 0.069 em, a hairline. The two floors are incompatible, so no `w:line` value
carries a hairline in both renderers - which is the family 143 recorded attempts have circled.

Attempt 145 held every page count and still failed, and the reason is structural rather than a bad
constant: under `exact` the baseline sits at `before + 0.8 * line`, under `auto` at
`before' + ascent`. Matching the advance with one attribute leaves `ascent - 0.8 * box`, about
0.22 em or 2.3 pt, of vertical shift on every converted paragraph. That is the -2.27 pt the 17 Dec
arm measured, and it does not shrink for any choice of box.

## Patches in hand, and which one landed

One, and it landed: `a4ef219c0` -
`tools/p2w-bench/FINDINGS/18DEC-NO-SPACING-CONSTRUCT-CAN-CARRY-A-HAIRLINE-IN-BOTH-RENDERERS-18DEC-fixer.md`.
It carries the probe, all three arms' measurements and the arithmetic, so the next run does not rebuild
them. The commit gate printed **PASS**, `google-safe : no construct Google ignores has spread`, and
the debt ratchet allowed its one movement.

No engine change landed, deliberately. `OWNERSHIP.md` 4b: a number is only true for the engine it
was measured on, and every engine commit resets that clock. No arm was landable, so committing
one would have cost a full re-measurement of the corpus for nothing.

## Rows closed

**0.** Three attempts made, all three refuted with a number, none closed a row. `pending.py` reads
150 rows and 0 blocked on a Google measurement.

## Where the next run starts

The line-rule family is closed by measurement, so the next arm is not another `w:spacing` construct.
`-Dp2w.debugBudget=1` on `eq-matrix-05` reads:

    written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836

so `written + extra = 13007` clears the 16836 budget and the per-page `autoPage` rewrite never
fires, while the live Google render puts content at 841.58 pt of a 759.45 pt body. The predicted
Google excess is about 190 pt short of the real one on this document. The rewrite machinery is the
right shape; its input is wrong.

## Attempt 146 - the arm the numbers said to build, and what it proved

A read-only sub-agent reproduced the budget ledger and located the term the engine does not charge.
`anchorShape` (`DocxWriter.java:8486`) emits one one-twip carrier paragraph per anchored shape - 35
of them on `eq-matrix-05` page 1 - each holding one drawing and no text, and adds nothing to
`googleExtraTw`, while Google lays a line box for every paragraph it imports. Charged at the carried
line's size (not at the 1 pt paragraph mark, which is the arm the repo already measured as inert),
the ledger moves **exactly** as predicted:

    before   written=8447 flow=8425 extra=4560  pinned=3904 cellGrow=3904 budget=16836
    after    written=8447 flow=8425 extra=12445 pinned=3904 cellGrow=3904 budget=16836

a gain of 7885 tw = 394.25 pt, and `written + extra = 20892 > 16836`, so the per-page `autoPage`
rewrite fires instead of being abandoned. LibreOffice still renders 1 page.

**It is refuted on the pixel leg**: `eq-matrix-05` share@5 23.67 -> 30.52, max_pt 39.84 -> 75.84.
The charge is correct and the construct it unlocks is the defect - the rewrite pays for the page in
ink, which is the same trade the two line-rule arms made. Written up in
`FINDINGS/18DEC-THE-UNCHARGED-ANCHOR-CARRIER-IS-THE-MISSING-190PT-18DEC-fixer.md` with the blast
radius (78 of 244 documents, 1505 carriers) and what would overturn it.

What that leaves: the four refusals need a page representation whose ink does not move when it is
compressed - anchored text, not a flowed paragraph - or they stay refused. That is the next arm, and
it is a bigger one than a `w:spacing` change.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 04:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:55 → 07:33 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 62 |
| Longest silence | **10.5 min** — from 06:56:29, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **28 min of 37 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **3 min** | `##` |
| fix - diagnose and change the engine | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |

The window above is report.py's, and it is short: this run claimed the slot at 06:56 and is writing
this at 08:35 IST. `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` records the
cause - round.py restamps the start when it inherits a dead record - and it is still open.
