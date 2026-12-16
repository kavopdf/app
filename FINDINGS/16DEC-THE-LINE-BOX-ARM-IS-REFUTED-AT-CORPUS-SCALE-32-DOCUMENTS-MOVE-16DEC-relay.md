# THE LINE-BOX ARM IS REFUTED AT CORPUS SCALE — 2 GOOGLE REFUSALS FOR 32 DOCUMENTS' PIXEL DEBT

**16 Dec 2026, relay slot (`:10`), claimed 19:11 IST. Stage A. Tree engine at the start and at the
end: `19282927258e6ed6`.** Corrected after an adversarial audit by a sub-agent in the same run
(`16DEC-THREE-FINDINGS-ADVERSARIAL-REVIEW.md`); every correction is marked CORRECTED with what it
replaced.

## 0. Read this first: this class was closed before, and this run closed it a second time

`09DEC-LINE-BOX-AT-GOOGLE-LAYS-IT-FIXES-23-IN-GOOGLE-REFUTED-ON-LO-fixer.md` measured this construct
at corpus scale twelve days earlier: Arm A **107 documents worse, net share5 +983.1**, Arm B **100
worse, +749.4**. The 16 Dec morning run's arm was a re-parameterisation of the same idea, and its
open question - the corpus pass - had an answer already written down. This run should have read that
file before spending 40 minutes re-deriving it. The numbers below are still worth having, because
they are the first ones taken with a Google HEAD control in the same Drive session, but the finding
is not new.

## 1. What was built

`DocxWriter.spacing()`, the `!auto` branch, default on, switchable with `-Dp2w.lineBox=0`:

    natural = round(1.18 * size * 20)            twips - GOOGLE_LINE_EM
    delta   = natural - line
    if delta > 0 and before >= delta:  before' = before - delta,  line' = natural

CORRECTED: `GOOGLE_LINE_EM` (1.18) is documented in this file as a PREDICTION constant that "is never
written into the XML" (`DocxWriter.java:186-192`); the writer's own natural box is `LINE_FACTOR` =
1.15 em. This arm writes the prediction constant into `w:line`, which is what makes it a change.

## 2. Google, measured, HEAD control in the same Drive session

| document | source | HEAD | arm | verdict |
|---|---:|---:|---:|---|
| `script-devanagari-heavy-08` | 1 | 2 (last-page ink bottom 83.6 pt) | **1** (715.9 pt) | CLEARED |
| `price-list-right-aligned-amounts` | 1 | 2 (60.5 pt) | **1** (818.8 pt) | CLEARED |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **11** | improved, still refused |
| `eq-matrix-05` | 1 | 2 | 2 (138.7 pt) | not cleared |
| `itr-computation-with-slab-table` | 1 | 2 | 2 (53.6 pt) | not cleared |
| `300_prescription_rx` | 1 | 2 | 2 (41.8 pt) | not cleared |
| `330_cad_drawing_sheet` | 1 | 2 | 2 (106.7 pt) | not cleared |
| `041122-Account_Opening_Form` | 9 | 12 | 12 | not cleared |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | 12 | not cleared |

Google refused **9 -> 7**. LibreOffice, all nine, measured with `soffice`: page counts identical to
the source (9, 1, 1, 9, 10, 1, 1, 1, 1) — **0 LO refusals**, unchanged.

CORRECTED: the nine refusals in `benchmarks/gverify/` are stamped `7cef7b3b4a2da27c` (15 Dec
16:01–16:22), not on the tree engine, and only 8 of 244 records are on `19282927258e6ed6`. So "9 -> 7"
is a claim about a set measured on the previous engine; the two clears were re-measured by this run
against a HEAD control, the other seven were not re-measured and carry their 15 Dec verdict.

## 3. What it costs, on the whole corpus

    244 converted (1.5 min, 3 workers), engine c2ba8e6e24dad005
    word/document.xml changed on 120 of 244, byte-identical on 124
    score-slice.py 243/243 scored, rank.py: "REGRESSION: 7 document(s) worse than baseline"
    regress.py --check: REFUSED - "32 document(s) move the debt and are NOT justified"

Seven `share@5px` rises: `mutual-fund-statement` 19.50 -> 34.80, `411_nested_xobject_transforms`
0.00 -> 12.20, `purchase-order` 18.44 -> 29.94, `76_devanagari_table` 12.25 -> 21.68,
`417_rotate180_and_mirrored` 5.50 -> 13.06, `electricity-bill` 28.83 -> 36.30, `form16-part-b`
3.74 -> 10.75. Twenty-five more deepened or joined by smaller amounts.

**Attributed to the flag, with a caveat.** `measure1.py` on the same engine with `-Dp2w.lineBox=0`
reproduces the committed table exactly on five documents — `mutual-fund-statement` 19.50,
`411_nested_xobject_transforms` 0.00, `purchase-order` 18.44, `410_form_xobject_reused` 0.00,
`412_page_labels_roman` 0.00. CORRECTED: that control differs from the arm build in TWO ways (the
flag, and `measure1.py` does not run the carrier merge), so it shows the merge is inert on those five,
not that the control isolates the flag. The attribution is strong, not exclusive.

## 4. Why the ink moves — and why the obvious explanation is wrong

CORRECTED, and this is the substantive correction. This file first said the ink moves because a
reader places the baseline at `LINE_BASE` (0.8) of the declared box, so growing the box by `delta`
lifts ink by `0.2 * delta` — 2.35 pt at 10.5 pt type, "4.9 px at 150 dpi, exactly on the `share@5px`
bar". The arithmetic is right (`LINE_BASE = 0.8f`, `DocxWriter.java:401`, measured over seven box
heights × four faces) but **the conclusion drawn from it is wrong three times**:

* 4.9 px is **below** the 5 px bar, not on it — a term that never crosses the bar cannot explain
  rises of 19.50 -> 34.80.
* the term **does not accumulate**: `delta` cancels between neighbours when both are
  re-parameterised, which is exactly why LibreOffice reads a 0.000 pt median shift and why the
  previous run's 6-document screen said "same".
* the numbers were wrong: at 8.5 pt the writer's delta is 189 twips = 1.89 pt (3.9 px), not 0.45 pt.
  Both figures are already in `AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md` §3.

**The real mechanism is the `w:before` pool.** Five post-emission rewriters take their twips out of
`w:before` alone — `shaveToFit` (`:982`), `shaveEvenly` (`:1045`), `shaveLastGap` (`:1323`),
`shaveLastBodyGap` (`:1359`), `shaveGapThatCanPay` (`:1480`) — and `foldTopGapIntoMargin` (`:3320`)
converts `w:before` into a margin. The arm spends `Σdelta` of the pool they draw on, so a page HEAD
had brought onto the paper by shaving `S` twips is left `S − pool` twips over, and its content
reflows. That is a mechanism big enough to move a 15-point share, and it is why the fix is not "make
the box smaller".

## 5. What this closes, and what it does not

The term cannot be given back for free: `DocxWriter.java:335-338` already implements exactly that
give-back (`b += (1f - LINE_BASE) * (boxTw - lineTw)`) and measures its price — "Prakashan goes
10 -> 11 sheets in LibreOffice". CORRECTED: that closes **this arm**, not the class. The class has
three avoidable `w:before`-only mechanisms named in §4 and an audit that says so.

## 6. State left behind

Engine reverted, rebuilt, corpus reconverted on `19282927258e6ed6`, `regress.py --check` **PASS**.
Attempt 84 recorded against `00_page_count`, `reverted`, 0 of 244 moved. Do not re-open this arm.
