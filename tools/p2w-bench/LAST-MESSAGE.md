# 18 Dec fixer run — STAGE A, two page-count arms refuted on Google, the wall is now named

**18 Dec 2026 · slot 21:15 → 21:53 IST · 37 min** — that is `report.py`'s window, the slot
*before* this one (its own row is written when a run releases the slot). This run claimed at 21:54
and ran to 22:48, 54 minutes, reported in full below.

**Stage: A.** The two numbers that decide it: **Google refused 3 of 244, LibreOffice refused 0 of 244.**
Google is above zero, so no other row may be taken (OWNERSHIP.md §4). I took `00_page_count` and
nothing else.

## Where the corpus stands

| | measured | of |
|---|--:|--:|
| **Google Docs** — pass every check offered | **13** | 244 |
| **LibreOffice** — pass every check offered | **68** | 241 pairs |
| Google refused (page count) | 3 | 244 |
| LibreOffice refused (page count) | 0 | 244 |

The three Google refusals, unchanged this run:

- `041122-Account_Opening_Form` — renders 12, source 9
- `Account_Opening_Form_Fillable_filled` — renders 12, source 9
- `Prakashan_Print_Fidelity_Handbook` — renders 11, source 10

Google 13 against LibreOffice 68 is the same gap the brief warns about: 55 documents LibreOffice
calls fine and Google does not. Google is the number that matters and it did not move.

## Patches in hand: none landed. Two built, measured, refuted.

Both were attempts on `00_page_count` (attempts 187 and 188 in `ATTEMPTS.json`), both measured on a
real Google render, both reverted because Google got worse. The instrument was validated first —
`gpage.py` on the HEAD `.docx` returned **12 / 12 / 11**, exactly the store's verdicts — so the two
arm numbers below are comparable to that baseline.

**ARM A — make 240 the default `autoBox` (the "advance identity"). Google 12 → 14. Refuted.**
The engine model was *right* by its own arithmetic: the rewrite's page height went from 33 437 tw
(a 2.0x page, the em box) to 16 728 tw, the exact page's own height, and all nine pages landed
under the 16 836-tw sheet. Google returned **14**. The auto construct emits `w:line="240"
lineRule="auto"` and Google lays a 12 pt floor per line; on a document built from 937 sub-point
fragments that is a 12 pt charge each. Release `p2w-arm-box240-18dec-fixer`.

**ARM B — `p2w.pitchinline=1` (whole pitch into `w:line`, `w:before="0"`). Google 12 → 19. Refuted.**
Property only, no source change. With no `w:before` there is nothing to compensate and Google lays
its floor on all 937 fragments. Release `p2w-arm-pitchinline-18dec-fixer`.

**Landed:** one FINDING, committed and pushed (`4da43ad8a`) —
`tools/p2w-bench/FINDINGS/THE-HAIRLINE-CANNOT-BE-RESOLVED-TWO-ARMS-REFUTED-ON-GOOGLE-18DEC-fixer.md`.
It carries both arm numbers, the engine's own debug ledger for the nine pages, and the measurement
that the two Account-form `.docx` are byte-identical to the judged bytes.

## What the run proved, in one line each

1. The hairline construct is already the least-bad option. Moving the box up costs 2 pages, removing
   `w:before` costs 7. No constant in `spacing()` can fix this class.
2. Google's floor is **per paragraph, not per line**. So the quantity to reduce is paragraph count:
   the remaining route is to coalesce the 937 one-point fragments that share a baseline into single
   paragraphs with several runs. That changes no ink, and it has not been attempted.
3. `Prakashan_Print_Fidelity_Handbook` is a different carrier of the same law — 8–9 sub-point
   `exact`-line fragments inside a `w:cantSplit` table cell, where `spacingTw` charges cell
   paragraphs nothing. Its `writtenTw` is 92.75 pt **under** budget while Google needs 71.5 pt more
   than the sheet, so neither Account-form arm can reach it. It needs a per-face line-height table
   (`Noto-Nastaliq-Urdu` measured at 2.26–2.75 em on its own export).

## Rows closed this run

**0.** Two attempts made and recorded, neither landed. Nothing was exempted, no check was loosened,
no detector silenced. `regress.py --check` passed on the full corpus both times (243 of 244 LO-leg
results on the tree engine, docx and txt both "no document worse"), so the tree is clean — it is
simply no further forward on page count.

## What remains

- 3 Google page-count refusals (above). Stage A ends when that reads 0; Stage B (201 pending rows)
  and Stage C (new document fixing to 243 of 244) are both still behind it.
- Pending list: **201**, of which 229 closeable by a patch, 5 blocked on a Google measurement,
  23 with no verdict.

## How long the run took

Claimed the slot at 21:54 IST, report written at 22:48 IST — **54 minutes**, of which about 15 were
Google round trips (one instrument check on three documents, then one per arm).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 7.5 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

These rows are `report.py`'s, copied as it printed them. Note what they are: `report.py` publishes
the **previous** slot (21:15 → 21:53), because this run's own row is written when it releases the
slot. This run claimed at 21:54 and is reported above at 54 minutes.

| | |
|:--|:--|
| Slot window | 21:15 → 21:53 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **13.5 min** — from 21:38:02, after `heartbeat from a run that does not hold fixer: relay: writing the repo` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 37 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **25 min** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: stage A, google refused 3, investigating 00_page_count`
- `00_page_count -> reverted`
- `heartbeat from a run that does not hold fixer: relay: writing the report`
