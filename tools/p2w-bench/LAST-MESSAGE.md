# P2W relay — the shape carrier rides the surplus sheet, and the footer gap is refuted

slot 15:24 -> 15:26 IST. **STAGE A.** Google refused **57**, LibreOffice refused **10** — both above zero, so the only row a run
may take is `[page-count]`, and that is the only kind touched. **Refusals 57 → 57.** No engine change
landed, and this report says so plainly: three probes were built and measured in Google with real Drive
round trips, all three refuted the arm they tested, and one of them closed the arm the previous run was
about to spend a whole slot on.

## The numbers that decide the stage

| | |
|---|---:|
| **Google — refused (page count)** | **57** of 244 |
| **LibreOffice — refused (page count)** | **10** of 244 |
| **Google — pass every check offered** | **10** documents, of the 187 scored (corpus 244) |
| **LibreOffice — pass every check offered** | **50** documents, of the 187 scored (corpus 244) |
| Documents compared on the LibreOffice proxy | 243 of 244 |
| Pending rows | 277 — 177 closeable by a patch, 93 blocked on a Google measurement, 25 with no verdict |

Google is the primary renderer and it is the first number in every pair; the LibreOffice figure is the
second gate and is never quoted alone.

## What this run measured — three probes on `07_stamp_over_table`, HEAD bytes

The previous slot ended on a lead: with its ladder patch the surplus sheet carried 0 words, 1 drawing
and 18 images. This run took the HEAD `.docx`, edited it directly — no engine build between the
question and the answer — and put each probe through a real Drive round trip: upload, convert to a
Google Doc, export to PDF, count.

| # | change to the HEAD `.docx` | Google pages | page 1 images | page 2 |
|:--|:--|--:|--:|:--|
| — | HEAD | **2 of 1** | 0 | 77 chars, 18 images |
| 1 | shape-carrier paragraph moved to the **start** of `w:body` | **2 of 1** | **18** | 77 chars, 0 images |
| 2 | probe 1 + footer-cell `w:before` 6078 → 1000 | **2 of 1** | 18 | 77 chars |
| 3 | probe 1 + footer-cell `w:before` 6078 → **0** | **2 of 1** | 18 | 77 chars |

**Two findings, both new and both measured.**

1. **The anchored-shape carrier is why the stamp rides the surplus sheet.** The 18 pictures are
   `wp:anchor` at an absolute `positionV relativeFrom="page"` — the paragraph never places them, but it
   decides which **page** they are on. On HEAD that paragraph is the last element of the body, so an
   overrunning page carries it, and all 18 drawings with it, to the next sheet. Moved to the top of the
   body all 18 land on page 1. Scoped across the class: **18 of the 57 refused documents end in a
   drawing carrier.**
2. **The 08 Dec footer-gap arm is refuted on this document.** The footer here is not a body paragraph
   with an overflowing `w:before`; it is a table-cell paragraph with `w:before="6078"`, and zeroing
   both cells still leaves the row on page 2 (probe 3). The table above it has already filled the
   sheet, so the row has nowhere to go. The gap is not the cause and removing it is not the fix.

**What is left, from the engine's own numbers** (`-Dp2w.debugFlow=1`, HEAD):

    AUTOPAGE exact=16031 google=19433 extra=3402 budget=16836 auto=16167
    FLOW page=1 flowTw=16176 budgetTw=16836 overTw=-660 writtenTw=16167 f=1.0

The writer's sum is 660 twips **under** the 841.8 pt sheet, so it emits the page and `f=1.0` means the
squeeze ladder never runs; Google lays 19433, **2597 twips (130 pt) over**. `googleExtraTw` is 3402 of
that and `autoPage` takes only 136. The next `[page-count]` run should measure whether
`googleLineExcessTw` is accumulated for lines **inside table cells** at all — every census in this class
so far has summed the flow, and a table is not the flow.

## Attempts, rows and patches

| | |
|---|---:|
| Attempts this run | **3 probes built and measured in Google**; 1 recorded on the ledger (`07_stamp_over_table`, attempt 2, `reverted`) |
| Rows closed | **0** — this run refuted two arms but the row keeps a live lead |
| Patches in hand | **0 engine patches** — nothing was committed that was not measured |
| Committed | 1 commit, `2aec49788` (the finding) plus the blocker note, both pushed to `main` |
| Documents moved clean | **0** in Google and 0 on the LibreOffice proxy |
| Files deleted, documents exempted, checks loosened | **none** |

## The .txt

| | |
|:--|:--|
| Measured | **8 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Remaining

57 Google refusals and 10 LibreOffice refusals; 277 pending rows. Two live leads: the carrier arm (18
documents, a position change and not a construct — `flushShapes` and `pageBody`'s `shapeInsertPt` are
already the place to write the carrier first) and the cell-line `googleExtraTw` question above.

## Timing

| | |
|:--|:--|
| Slot window | 15:24 → 15:26 · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 12 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 2 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `######################` |

The slot window is what `report.py` reads from `ROUND.json`, and it understates this run: the wall
clock from clone to release was about 70 minutes, but the run record was opened by the claim at 15:24
and closed by the release at 15:26, so the tool owns 2 minutes and this report quotes the tool.
