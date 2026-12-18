# P2W Fixer — relay, 18 Dec 2026

**18 Dec 2026 · slot 05:19 -> 06:22 IST · 1h 02m**

## Stage and the two numbers that decide it

**STAGE A.** Copied from the tools at the end of the run:

    python3 tools/p2w-bench/gverify.py --report
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      current against the engine in the tree (d68eac4fcd2fedff): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244

| gate | refused | clean, every check offered |
|:--|--:|--:|
| **Google Docs (primary)** | **4 of 244** | **13 of 244** pass every check offered; the 4 refused are not scored, so 240 are compared |
| **LibreOffice (secondary)** | **0 of 244** | **68 of 244** pass every check offered; 240 are compared |

Google is the truth and Google is the whole of the work: LO is zero and stayed zero.

The 4 Google refusals, unchanged at the start and the end of the run: `041122-Account_Opening_Form`
(12 pages, source 9), `Account_Opening_Form_Fillable_filled` (12, source 9),
`Prakashan_Print_Fidelity_Handbook` (12, source 10), `eq-matrix-05` (2, source 1).

## What was done

**The slot.** The `:50` run's heartbeat was 97.8 min old against `CLAIM_STALE_MIN` 45, so the slot
was dead: `--release-fixer --force`, `--claim-fixer` at 05:19. A second claim appeared on origin at
00:26Z with no beat after it (154 min stale), released and reclaimed the same way.

**The measurement.** The 17 Dec finding recorded that the Google leg "needs 244 Drive exports — 244
`upload` tool calls this run cannot make". That is false for `gpage.py`: it measures a published
release asset through `GOOGLEDRIVE_UPLOAD_FROM_URL`, so one `gh release upload` covers the corpus and
the measurement is four calls. Measured **244 of 244 documents through Drive in four `gpage.py` calls
(62/62/62/58) at `--jobs 6`, about 22 minutes**, each call writing the docx sha256 it measured.

**Three attempts, all on `00_page_count`, all measured, all refuted, nothing landed.**

| # | arm | Google refused | measured outcome |
|--:|:--|--:|:--|
| 140 | `lineRule=autoflow` + `autoScope=single` + `autoBox=advance` | **4 → 20** | cleared `eq-matrix-05` 2→1, kept `bank-statement` at 1, but 17 documents newly refused at 2 pages for 1 |
| 141 | the same + `p2w.autoFloorOnly=1` (auto only where the exact construct blows up) | **4 → 5** | cleared `eq-matrix-05` 2→1, newly refused `bank-statement-horizontal-rules-only`, three forms 12 → 17 / 17 / 15 |
| 142 | the bottom paper-edge clamp in `anchorShape` (the arm a sub-agent ranked first) | **4 → 4** | no-op: 0 of 244 `document.xml` change, so no render can move a page count |

Attempts 140 and 141 are the run's finding. The mechanism: the exact construct charges Google
`before + r*size` with `before = pitch − 1.38*size`, so on a **normal** line HEAD under-charges
Google by about `0.23 em` a line and the auto construct charges the true pitch — auto is *looser* on
every normal line and can only win where the quadratic `1.38*size` term dominates, the degenerate
fragment. Both arms that clear `eq-matrix-05` die on the same document,
`bank-statement-horizontal-rules-only`, whose every body paragraph is a floored fragment — the one
page where the auto construct's licence has no solution anywhere. The next arm on this row needs a
**page-level** test (every top-level paragraph floored → keep exact), not a per-paragraph one; the
counter already exists in `loAutoDeficitTw(xml,out)` `out[1]`, the rewrite back to exact does not.

Attempt 142 closes the paper-edge clamp lead with a corpus-wide measurement rather than an opinion:
the only shapes past the bottom edge are 041122's two page-covering rectangles at `h = 842.1 pt` on
an `841.89 pt` sheet, and a box taller than the sheet cannot be fitted onto it.

**Patches in hand: none landed.** Attempt 141's flag was written, built and measured, and the commit
gate refused it as an unmeasured engine — correctly. The source was reverted and the measurement
kept. `regress.py --check` PASS on the full corpus at every point; the engine in the tree is
unchanged (`d68eac4fcd2fedff`) and the corpus was reconverted at HEAD and verified **0 of 244**
`document.xml` differing from the recorded stamp.

**Rows closed: 0. Attempts: 3.** Two read-only sub-agents were deployed and recorded (census of the
12-page forms; proof of the measurement path). Both findings are in
`FINDINGS/18DEC-TWO-ARMS-CLEAR-EQ-MATRIX-AND-BANK-STATEMENT-KILLS-BOTH-relay.md`.

## What remains

Google 4 refused, LO 0. `pending.py` lists 152 rows, a Stage B gate that Stage A holds.
`classpick.py` still says `00_page_count`. The three 12-page forms are untouched by every arm in the
record that keeps LO clean; their ceiling on those arms is 12 → 10, not 9.

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 45 row(s) that are not this tree's document vs 199 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (57 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (253 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:47 | **reverted** | 1/None | REFUTED on the pixel leg, measured on the full corpus. Google leg: eq-matrix-05 2 pages -> 1 (source 1), measured through Drive on the same source PDF (engine 400e9f32acb53a06), 30/42 checks pass. LibreOffice page counts: unchanged on all four refused documents and on the whole corpus (0 of 244 page |
| 06:16 | **reverted** | 1/244 | ATTEMPT 141 (18DEC relay): THE FLOORED FRAGMENT ONLY - the auto construct written only where the exact one blows up. New flag p2w.autoFloorOnly=1 (DocxWriter.spacing(): when before+line < 1.15 em, i.e |
| 06:22 | **reverted** | 0/244 | ATTEMPT 142 (18DEC relay): THE BOTTOM PAPER-EDGE CLAMP, the arm a read-only sub-agent ranked first. CHANGE: in anchorShape (DocxWriter.java, beside the landed x-clamp) clamp offYpt into [0, pageHeight |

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
| Slot window | 05:19 → 06:22 · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **19.6 min** — from 05:50:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **28 min of 32 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
