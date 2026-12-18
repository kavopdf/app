# 18 Dec 2026 — fixer run, slot 10:01 -> running IST

## Stage

**STAGE A** — the two numbers that decide it:

| gate | refused (page count) |
|---|---:|
| **Google (primary)** | **4 of 244** |
| **LibreOffice (secondary)** | **0 of 244** |

Google > 0, so `[page-count]` was the only legal row (`classpick.py`: `suggest : 00_page_count`). No
pending row and no new class was touched.

## Clean count, both renderers, side by side

| | Google Docs | LibreOffice |
|---|---:|---:|
| pass every check offered | **13** clean (240 scored) | **68** clean (240 scored) |
| refused (page count) | **4** of 244 | **0** of 244 |

Google first, as it is the renderer that decides. The four: `041122-Account_Opening_Form` 12 vs 9,
`Account_Opening_Form_Fillable_filled` 12 vs 9, `Prakashan_Print_Fidelity_Handbook` 12 vs 10,
`eq-matrix-05` 2 vs 1.

## Patches in hand

**None. Nothing landed, and I am saying so plainly rather than dressing it up.** I built nine arms;
all seven were refuted by measurement before they could become a patch, and a refuted arm is not a
patch.

## Attempts — nine, all on `00_page_count`, every one measured through Drive

| # | arm | document | before → after | verdict |
|---|---|---|---:|---|
| 1 | `behindDoc=1` → `0` on 36 anchors | eq-matrix-05 | 2 → 2 | refuted |
| 2 | drop `wrap="none"` from `wps:bodyPr` | eq-matrix-05 | 2 → 2 | refuted |
| 3 | 1 and 2 together | eq-matrix-05 | 2 → 2 | refuted |
| 4 | widen text-box extent to 1800000 EMU | eq-matrix-05 | 2 → 2 | refuted |
| 5 | widen text-box extent to 3600000 EMU | eq-matrix-05 | 2 → 2 | refuted |
| 6 | fold `before` into `line` only where `line < 1.2 × sz` (404 paragraphs) | 041122 | 12 → 12 | refuted |
| 7 | `-Dp2w.autoreserve=1200` (the arm the 00:56 run handed forward) | all four | 12/12/12/2 → **14/14/19/2** | **worse — dead** |
| 8 | drop all 88 `w:cantSplit` from the identity table | 041122 | 12 → 12 | refuted |
| 9 | delete the trailing carrier paragraph (15 shapes) outright | 041122 | 12 → 12 | refuted |

Attempt 7 is the run's one hard result. The previous run cleared `itr` with a reserve raise and left
"measure the 47 changed documents" as the next task. Measured on the four remaining refusals, the same
raise takes three of them **further** from the source (12→14, 12→14, 12→19). That task is now closed:
do not land `autoreserve=1200`, and do not spend a run on its 47-document set.

Attempts were recorded with `skip.py --attempt 00_page_count` (9 calls; the row now reads 162
attempts).

## Four numbers in the record were wrong, and are corrected in place

1. **`14/14/19` is not a bad instrument.** The 00:56 run withdrew `GOOGLEDRIVE_UPLOAD_FROM_URL` on the
   strength of those numbers. They are the `autoreserve=1200` build's own render, measured this run
   through the *documented* route. `probe-docx.sh` is built on that route, so the withdrawal would
   have retired a working tool. Corrected in `FINDINGS/PAGE-COUNT-THE-RESERVE-CLEARS-ITR-…-18DEC-fixer.md`.
2. **The third surplus page of `041122` is not the trailing carrier.** The 17 Dec finding says it is; deleting that paragraph outright leaves the render at 12 pages, with page 12's 15 images gone, so the page survived without them. All 88 `cantSplit` flags can also be removed with no change at all. The reflow starts on page 1 — Google's page 3 carries 99 words against a full source page — so the growth is distributed over the dense form, not localised.
3. **`041122` holds 189 text boxes, not 2653.** 2653 is its anchor count; 2402 of those are plain
   `custGeom` rule rectangles that carry no text and so cannot be reflowed.
4. **`eq-matrix-05` has four carrier paragraphs, not 35.** The 35 came from `body.iter(w:p)`, which
   walks into `wps:txbx/w:txbxContent` and counts paragraphs inside the text boxes as flow.

## What remains

Still STAGE A: the same four Google refusals, LO still 0. The next arm is named in the finding with its numbers — `Prakashan`'s two stacked 2-column tables merged into the one 4-column row the source has (+122 pt), which is a writer defect that pays in both renderers rather than a Google-charge tuning. `041122` is NOT a single-construct fix: its growth is distributed across pages 1-8.


## Timing

| | |
|:--|:--|
| Slot window | 10:01 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Longest silence | **15.4 min** — from 10:01:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **21 min of 22 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `##################` |

## TXT

| | |
|:--|:--|
| Measured | **2026-12-18 04:30** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Duration

Slot claimed **10:01 IST**; this report written at **11:35 IST** — **94 minutes**. `report.py` prints
"18 min" because `round.py` restamped the run start when the merge brought origin's `ROUND.json` in;
that is the open run-window finding from 11 Dec, not this run's real length.
