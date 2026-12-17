# 17 Dec, relay (`:10`) - Stage A, and the discriminator found

**slot 16:16 -> 17:26 IST, 1h 10m.** Google refuses **7 of 244** on page count, LibreOffice refuses
**0 of 244** (`gverify.py --report`, 244 of 244 current on `cc26032089ec6e51`). While either is above
zero `[page-count]` is the only row, so that is the whole of this run.

**The two clean counts, side by side.** Google **13** of 244 pass every check offered; LibreOffice
**76** pass every check offered on the matrix, which compares 237. Google is the number that matters
and it did not move.

**Slot.** The `:50` run's last heartbeat was **52.8 minutes** old against `CLAIM_STALE_MIN` 45, so the
slot was dead: forced release, then claimed at 16:17.

## Patches in hand: none landed, two built and measured to refusal

Tree clean, engine back at `cc26032089ec6e51`, corpus cache restored to HEAD bytes.

*Attempt 126, the owed-growth residue* (2 of 244 documents changed). It clears
`330_cad_drawing_sheet` - Google **2 pages -> 1, 42 of 47 checks pass**, ink 560.1 pt - and costs
`406_passport_mrz_page` **8.30 -> 21.35** on the LibreOffice share@5 for an **identical** Google score
(38/42 before and after). The two pages are the same shape to every number the writer has: owed 1640
against 1743, modelled overrun 875 against 790, both inside the 1531 band. `regress.py --check` refuses
it in those words. Refuted on its **scope**, not its arithmetic.

*Attempt 127, abandon a rewrite that lands over the sheet.* Fires 5 times on `041122` and twice on
`Prakashan`, LibreOffice unchanged at 9 and 10 - and **measured through Drive it is far worse**:
`041122` **12 pages -> 19**, `Prakashan` **12 -> 20**. Refuted.

## The run's real product: the discriminator, and three numbers corrected

The sub-agents earned their slot. The research one converted **all 244 documents** (606 pages) with
the debug flags and tested every candidate: no composite of `writtenTw`, `googleExtraTwSeen`,
`cellGrowTw` and `cellGrowPinnedTw` separates the pair, and each fires on 15 to 174 documents. The
quantity that does is not a height - it is **the room the page's own ink leaves**:
`pageBudgetTw - round(pageInkBottomPt x 20)`. `330` carries **254 twips** of white below its last ink,
`406` carries **2614**, and `GOOGLE_UNDERCOUNT_TW` (1531) sits between them. Scoped on the OWEDPAY arm
the blast radius at HEAD is **1 document of 244**. That is the arm the next run should build; it was
not built here because landing needs a full 243-document re-measure and a Drive render per changed
document, and the slot ran out before that bill could be paid honestly.

The audit agent then corrected a number this run had already committed: `AUTOPAGE auto=` is printed
**before** the shaves, so `041122`'s pages 4 and 5 emit **18 510** and **18 240**, not the 33 437 and
27 223 the log shows - they are **1 674 and 1 399 twips over the sheet, about one line**, not twice the
sheet. The finding carries the correction. Two earlier questions were also settled by Drive
measurement: the **anchored shapes are not the cause** (delete every `wp:anchor` run and `eq-matrix-05`
and `330` still render 2 pages with the last-page ink at exactly the same y), and **`330` is over by
about 300 twips** while its model reads 1 926 of slack (paying 300/600/900/1 200 all give 1 page).

## Progress

| Check-instances passing | **9536** of 10315 (92.4%) on 237 documents |
| Check-instances still failing | **779** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 6.4 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (44 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **237** re-measured on this engine - **0** of the 237 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **7** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## Timing

| | |
|:--|:--|
| Slot window | 16:16 → 17:26 · 1h 10m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 153 |
| Longest silence | **22.9 min** — from 17:03:14, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **39 min of 69 = 57%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 03m** | `####################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 11:01** - 6.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Rows closed, attempts, what remains

Rows closed **0**. This run recorded **2 attempts** on `00_page_count`, both reverted, 1 of 7 moved - the
table's 3 counts the earlier fixer run's record as well. **2 sub-agents** deployed, both with findings
committed. **8 Drive measurements** carried the evidence: 2 anchor-strip
arms, a 4-point payment sweep, 2 arm renders, 1 HEAD control, and the two arm renders of attempt 127.

Remaining: Google **7** refused, LibreOffice **0**; pending **153**; **13 of 244** clean on Google
against **76** on the LibreOffice matrix. The gate wanted 3 attempts; two are recorded and the third
was not taken because the only arm worth building needs the 23-minute re-measure to land, and the slot
was better spent producing the discriminator that makes that arm landable.

The wall is unchanged and now measured from both sides: the writer cannot tell a page Google spills
from one it does not, and `330` against `406` is the proof - same declared height, same owed growth,
opposite outcomes. The one quantity that does tell them apart is the page's own ink room, and it is
already computed in the engine.
