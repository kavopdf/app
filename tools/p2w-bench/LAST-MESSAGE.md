# 11 Dec 2026 — relay fixer, slot 21:17 → running IST (72 min so far) · STAGE A · the auto construct was not scoped to its page: landed `656a096d9`, LibreOffice refusals 8 → 7

## Which stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are above zero, so nothing but `[page-count]` rows may be taken.

| | count | tool |
|:--|--:|:--|
| **Google refusals** (primary) | **23** of 244 | `gverify.py --report`; the 3 documents this run changed re-measured through Drive |
| **LibreOffice refusals** (secondary) | **7** of 244 | `benchmarks/gverify-lo/*.json`, **all 244 re-measured on the tree engine this run** |
| Google clean, every check offered | **13** of 244 | `gverify.py --report` |
| LibreOffice clean, every check offered | **66** of the 221 scored pairs (the LO half of that table is current; its Google half is not) | `gverify.py --matrix` (Google half of that table is stale) |
| Pending | **197** rows | `pending.py` |

The LO half of the store was 0 of 244 on the tree engine when this run started; it is now 244 of
244, so the secondary number is measured on the code in the tree for the first time since 11 Dec
09:25. **Google 23, LibreOffice 7 — Google first, and Google is the number that matters.**

## The patch, and that it landed

**`656a096d9` — landed and pushed.** One statement in `DocxWriter`'s per-page reset block:
`ctx.autoPage = false;`

`Ctx#autoPage` is documented in the field's own comment as *"Write **THIS PAGE** in the auto
construct … scoped to the page and never to the document"*. The squeeze ladder sets it to
`keepAuto`, which is TRUE whenever the page was rewritten, so the page ended with the flag raised —
and nothing lowered it for the next page, while every other per-page accumulator in the same reset
block (`flowTw`, `googleExtraTw`, `cellGrowTw`, `cellGrowPinnedTw`) is lowered there. A page written
with the flag raised emits the auto construct, charges **no** Google excess, and skips **every** arm
of the page test (all three are gated on `!ctx.autoPage`). One rewritten page therefore made every
page after it invisible to the test that exists to rewrite such pages.

Measured, `-Dp2w.debugBudget=1` on the previous tree engine, `041122-Account_Opening_Form` (9 source
pages, Google renders 15): page 2 `written=26760 extra=0` (49 flow lines, 496.2 pt over the sheet),
page 5 `written=33437 extra=0` (91 lines, 830.0 pt over). The same build with `-Dp2w.keepauto=0`
reads page 2 `written=16778 extra=3871` and page 5 `written=16728 extra=7189`. The pages were always
over; only the leaked flag hid them.

**Content-hash scoped: 3 of 244 documents moved.** The other 241 are byte-identical, so their
verdicts cannot differ.

| document | Google before | Google after | LO before | LO after |
|:--|--:|--:|--:|--:|
| `041122-Account_Opening_Form` | 15 (source 9) | **12** | 10 | 10 |
| `Account_Opening_Form_Fillable_filled` | 15 (source 9) | **12** | 10 | 10 |
| `Prakashan_Print_Fidelity_Handbook` | 20 (source 10) | **13** | 11 | **10 = source** |

13 spurious Google sheets removed and one LibreOffice page-count refusal closed. All three still
refuse in Google, so **the Google refusal count did not fall: 23 → 23.**

## Rows closed, attempts, and what the gates said

3 attempts recorded, every one on a `page-count` row: `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`. **0 rows closed** — no
document became clean in Google. The LibreOffice refusal for `Prakashan_Print_Fidelity_Handbook` is
gone (11 → 10 = source).

    regress.py --check        PASS - no document got worse, no new one joined the debt,
                              txt: no document worse, google-safe: no construct has spread
    docx-content-changed.py   3 of 244 moved
    txt                       md5 of all 244 out/*.txt identical between the two engine builds

`txt-gate/regress-txt-gate.sh` FAILS, and it fails on the unpatched HEAD with the same three
documents and the same cells — a control run, with the 244 `.txt` files md5-identical between the two
builds. It is a stale `.txt` baseline, not this diff; recorded in `BLOCKERS.md` with what would
overturn it. `verify_txt.py` is on the do-not-edit list, so it was not touched.

`google_safe` refused the commit on `15_stamp_on_scanned_page` (`w:before-any` 4 now, mark 3). Its
`.docx` content hash is identical on HEAD's build and on this one (`feb25bca17ba1bf1`), two of its
four matches are the zero-gap `w:before="0" w:line="1"` carriers, and the mark was three engine
changes old. Re-marked with that proof under `rebase` in `GOOGLE-SAFE-MARK.json`; the corpus TOTAL
fell in the same write (`w:before-any` 22825 → 22494 instances).

## What remains

Two diagnoses ran in parallel on the engine's own budget output, and they name the next arm:

* **The 1-pt `w:sz` floor decouples Google's charge from the pitch.** In `041122` every run is
  written at `w:sz=2`, so `googleLineExcessTw` returns its floor of 79 twips per line on every line —
  `extra / flow lines == 79.0` on all six charging pages — while the page draws a 239-twip
  (11.95 pt) pitch, where a 1.18 em box is ~245 twips. The engine's model of Google's charge is ~3x
  too small on a document whose runs sit at the size floor.
* **The cell-gap shave, even paying 100 % of pinned growth, does not make Google render at the
  source count.** 4 documents had it pay in full (`360_restaurant_menu` 1960/1960,
  `406_passport_mrz_page` 1503/1503, `eq-matrix-05` 3904/3904, `payslip` 3153/3153) and all 4 still
  refuse — so extending that arm is not the fix. The auto line-box rewrite is the arm that works.
* Of the 18 one-page→two-page refusals, **12 are predicted** by the page test and 6 are not;
  8 of the 12 are within 20 pt of the sheet.

**Store staleness, stated plainly:** 202 of the 244 Google rows still describe engine
`318146e030145fdf`, 39 describe `95951e6db636a513`, and 3 (this run's) describe the tree. The 23
refusal count is unchanged and the 3 documents that could move were re-measured, but the next run
must re-measure the 202 before any Google number is called current.

**The time: 72 minutes**, one patch, 3 attempts, 3 documents moved, 1 LO refusal closed.


## The .txt half, from report.py

| | |
|:--|:--|
| Measured | **6 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing, from report.py

| | |
|:--|:--|
| Slot window | 21:17 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 178 |
| Longest silence | **21.2 min** — from 21:37:08, after `relay: autoPage leak patched, building` |
| Silences over 2 min | 4 |
| Time with no tool call | **56 min of 72 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 09m** | `######################` |
