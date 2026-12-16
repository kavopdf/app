# 16 Dec relay, slot 20:57 -> 21:32 IST - STAGE A, page-count row: the runless-w:line law is proved at corpus scale and priced at five documents

**Stage A.** Google refused **9 of 244**, LibreOffice refused **0 of 244** at the start and at the
end. While either is above zero the only legal row is `[page-count]`, and it is the only row taken.

| **Documents clean in Google** | **13** |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |

LibreOffice, side by side and secondary: **68** clean of the 244 corpus (235 scored), **0** refused on
page count. Google is primary and it did not move: 13 clean, 9 refused, before and after. Nothing landed,
so nothing should have moved. The .txt half is untouched:

| Measured | **7.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Patches in hand, and which landed

Two arms, both measured on the engine in the tree, both **reverted**. Zero landed.

**A - the landed cell-box construct unscoped from `ctx.autoPage`** (`DocxWriter.java:9983`, one
conjunct deleted). Refuted **at the site, no upload**: byte-identical `word/document.xml` on sixteen
table-heavy documents including all six single-sheet refusals. Measured with a temporary
`-Dp2w.debugCell=1`: the gate fires 176 times on `price-list-right-aligned-amounts`, and every one of
those cells is then re-laid by the multi-paragraph branch at `:10017`, which recomputes `before0`
from the cell's absolute baseline and `box0` from `paraBoxTw` and discards the gate's writes.

**B - no runless paragraph may declare its height in `w:line`** (`spendTw = wantTw` at `:8737`, the
hairline left in `w:line`, `before + line` invariant). **133 of 244** documents changed. Measured:

* Google, **all 133 changed documents**, one Drive render each with docx sha256 provenance:
  **0 new refusals**; `script-devanagari-heavy-08` **2 -> 1 page, CLEARED**; both Account Opening
  Forms **12 -> 11**; `Prakashan` **12 -> 11**. Google refusals **9 -> 8**.
* LibreOffice page-count refusals **0 of 244** on the full corpus (batch soffice, page count against
  source).
* But **five documents each fail one more of Google's 42 checks**: `373_leave_application_form`
  2 -> 3 and `390_wide_data_appendix` 3 -> 4 (`59_shape_anchor`); `eway-bill` 1 -> 2,
  `script-gujarati-04` 9 -> 10 and `script-tamil-01` 7 -> 8 (`25_invisible_text`). Reproduced on two
  independent Drive renders of the same bytes. `regress.py --check` refuses it and there is no
  override, so it was reverted.

Three narrowings refuted first: the post-table carrier left at HEAD keeps the same five losses; a
`roomTw == 0` gate loses the cleared refusal (bytes return to HEAD on four documents); no gap
threshold separates the losers (120-557 tw) from the winner (525 tw).

## Rows closed, attempts, what remains

* Rows closed: **0**. `[page-count]` now holds 87 recorded attempts and stays open.
* Attempts this run: **2**, both on `[page-count]` - A (site-refuted, no upload) and B (corpus-scale,
  Google + LibreOffice, refused by the gate on five check regressions). Both recorded in
  `ATTEMPTS.json` at 22:30.
* One sub-agent, in-turn: it produced the ranked hypothesis set and the per-document deficit
  arithmetic both arms were built from.
* Remains: Google 9 refused, LibreOffice 0 refused; **159** pending rows (Stage B, unreachable until
  both refusal counts are zero); 13 clean in Google of the 243 compared.
* Next run: the law is proved and priced - 1 refusal + 3 documents one page shorter against 5
  documents losing one check. The way in is to pair the gap correction with the construct that owns
  `59_shape_anchor` and `25_invisible_text`, not to dose the gap.

## Timing, from `report.py` (the tool that owns it)

| Slot window | 20:57 → 21:32 · 34 min |
| Tool beats | 48 |
| Longest silence | **17.2 min** — from 20:58:21, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **27 min of 34 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **4 min** | `###` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `############` |
| record - attempt, handoff, class rows | **4 min** | `###` |

That window is the trace's, not this relay's: this run claimed 21:17 IST and released 22:54 IST
(97 minutes) with `--force`, because the release gate windowed its attempts on a `RUN.json` that a
concurrent claim (`0db43446b`, 16:25 UTC) had rewritten. The reason is in `BLOCKERS.md`. The tree is
at HEAD and `regress.py --check` reads PASS.
