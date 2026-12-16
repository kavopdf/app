# DocxWriter.java — which shave arm should fire on each of the 7 Google page-count refusals, what stops it, and the one change to try first

**Audit only. No engine file touched, nothing built, nothing committed. The only write is this report.**
Engine read: `/scratch/input/DocxWriter.java` (11 009 lines, all line numbers below are from that file).
Documents read: the 7 `.docx` in `/scratch/input/`.

---

## 0. Verdict, evidence base, and the one number that decides everything

**Verdict.** Four of the seven (`script-devanagari-heavy-08`, `330_cad_drawing_sheet`, `eq-matrix-05`,
`itr-computation-with-slab-table`) are pages on which **the engine's own height model says there is room** —
268.8 pt, 342.9 pt, 503.5 pt and 39.4 pt respectively (measured, §0.2) — and Google still answers with a
second sheet. For the first three of those, **no arm in the family can honestly name a dose**, because every
dose in the family is either `GOOGLE_UNDERCOUNT_TW − slack` (line 2786 / 2742), which is ≤ 0 when the page
has more than 76.55 pt of modelled slack, or the writer's own overrun (line 2986 / 2476), which is ≤ 96 tw
by construction. The remaining three (`041122`, `Fillable`, `Prakashan`) are multi-segment documents whose
surplus is one sheet per segment and whose 240 pt / 480 pt plateau is explained by arithmetic: the dose
ladder is **document-proportional**, so it gave the spilling segment 52.9 pt of a 76.55 pt cap (§1.5).
`Prakashan` is the single document in the set where the binding line is provably the `autoSlack` **scope**
(line 2739): its last segment sits **1 584 tw from the budget against a 1 531-tw boundary — 53 tw**, and its
pin is a 2 015-tw gap that clears the 1 500-tw floor.

**One number decides every row below and it is not in any file I was given:** `googleExtraTwSeen`, the
engine's own model of how much taller Google lays the page than the writer charges (accumulated at 5961 and
6925, read into a local at 2397). Every arm in the family is scoped on it, and it is not recoverable from the
emitted XML. Where a row depends on it I say so and give the threshold it must cross; the engine prints it
under `-Dp2w.debugBudget=1` (`AUTOPAGE exact=… google=… extra=… budget=…`, line 2654–2656) and under
`-Dp2w.debugFlow=1`. **Reading those three numbers off these seven documents is step 0 of any implementation.**

**Tags used throughout.**
**[M]** measured by me this run from `/scratch/input/*.docx` (zipfile + lxml; scripts in `/scratch/work/an/`).
**[F]** read out of `SPILL-DOSE.json` or `THE-ABSOLUTE-GAP-PLACES-THE-SPILL-16DEC-relay.md`.
**[D]** deduced from the Java control flow, lines quoted — not a measurement.
**[NS]** not stated in any file I was given.

### 0.1 Two limits on the inputs

**The `.docx` here are not the build the relay read.** The relay read `benchmarks/gv-auto/` on engine
`7cef7b3b4a2da27c`; on `script-devanagari-heavy-08` it records body child 12 as `w:before="119"
w:line="240" auto`, while this file has child 12 at `w:before="358" w:line="13" lineRule="exact"`. On
`330_cad_drawing_sheet` it puts 2 015 at child 6; here child 6 is 642 and 2 015 sits at child 418 of
`041122`. Element indices for `041122`/`Fillable` are one higher there (427/421) than here (426/422).
The **dose ladder in `SPILL-DOSE.json` was measured on that other build** **[F]**, so a rung is a bound on
this build, not a measurement of it. **[M] vs [F]**

**No Google render exists here.** Every dose is the ladder in `SPILL-DOSE.json` **[F]**; the exact minimum is
`not stated` for all seven.

### 0.2 What I measured instead, and why it is decisive

Two measurements replace the missing per-page numbers.

**(a) The model's declared height of every page** = Σ`w:trHeight` + Σ top-level `w:before` + Σ`w:line`, per
body segment (segments are split at the engine's own `w:br w:type="page"`). This is a **floor** on the
engine's `writtenTw`: it omits in-cell line boxes and cell growth, so the true `writtenTw` is ≥ it, and the
true slack is **≤ 16 836 − declared**. **[M]**

**(b) Whether the page was rewritten at all**, from the construct the engine emitted: the auto construct
writes `w:line="240" w:lineRule="auto"` (spacing(), 328–358) and the exact construct writes
`w:line="<page line>" w:lineRule="exact"` (298–307). A page carrying any `line="240" auto` paragraph was
rewritten by the `autoRewrote` block at 2476 and has `ctx.autoPage = true`; a page carrying only `exact`
paragraphs never entered it. (`line="1" exact` is a hardcoded spacer — 1703, 2227, 2247, 4369, 4780, 5101,
8271 — and says nothing either way.) **[M]**

| document | page / segment | declared height (tw / pt) | room left of 16 836 tw | rewritten? (`line="240" auto` present) |
|:--|:--:|--:|--:|:--:|
| script-devanagari-heavy-08 | 1 page | 11 461 / 573.0 | **+5 375 tw / +268.8 pt** | **no** (0 auto, 12 exact) |
| 330_cad_drawing_sheet | 1 page | 9 978 / 498.9 | **+6 858 tw / +342.9 pt** | **yes** (5 auto, 1 exact, 3 spacers) |
| eq-matrix-05 | 1 page | 6 766 / 338.3 | **+10 070 tw / +503.5 pt** | **no** (0 auto, 22 exact) |
| itr-computation-with-slab-table | 1 page | 16 049 / 802.5 | **+787 tw / +39.4 pt** | **yes** (5 auto, 5 exact) |
| 041122-Account_Opening_Form | s0 / s1 / s2 / s3 | 16 436 / 16 437 / 6 242 / 16 436 | +400 / +399 / +10 594 / +400 | yes / yes / **no** / yes |
| | s4 / s5 / s6 / s7 / s8 | 18 511 / 18 241 / 16 731 / 16 645 / 12 337 | −1 675 / −1 405 / +105 / +191 / **+4 499** | yes / yes / **no** / yes / **no** |
| Account_Opening_Form_Fillable_filled | s0…s8 | 16 434 / 16 437 / 6 242 / 16 436 / 18 511 / 18 241 / 16 731 / 16 645 / 12 337 | same as 041122 | same |
| Prakashan_Print_Fidelity_Handbook | s0 / s1 / s2 / s3 / s4 | 8 468 / 4 283 / 3 991 / 7 602 / 14 987 | +8 368 / +12 553 / +12 845 / +9 234 / +1 849 | **no** / **no** / **no** / **no** / yes |
| | s5 / s6 / s7 / s8 / s9 | 2 611 / 16 427 / 14 982 / 16 433 / 15 252 | +14 225 / +409 / +1 854 / +403 / **+1 584** | **no** / yes / yes / yes / yes |

Two readings of this table matter:

* **`041122` s0/s1/s3 land on 16 436 = 16 836 − 400, exactly.** 400 is `p2w.autoreserve`'s default (2952),
  applied only when `autoRewrote && autoRewriteTw > pageBudgetTw` (2941–2942). That is the fingerprint of the
  rewrite + autoreserve path having run on those pages — a measurement, not an inference.
* **The page that spills on `041122`/`Fillable` is s8, and s8 was never rewritten** (0 auto paragraphs) and
  has **4 499 tw / 225.0 pt** of room in the model. That is why a shave of 480 pt bought nothing there: the
  model does not think s8 is anywhere near the paper, so no arm scoped on "this page is at the paper" fires,
  and the surplus is not in `w:before` at all — every one of `041122`'s 2 653 shapes is
  `wp:anchor` with `relativeFrom="page"` (0 inline), so they cost the flow model nothing **[M]**.

---

## 1. The per-document diagnosis

Column meanings. *Element* = body-child index (0-based, `w:p`/`w:tbl` only). *w:before* = that element's
`w:spacing/@w:before`. *Arm* = the method whose allocation could actually deliver the measured dose from
**this page's own top-level gaps**. *Guard* = the predicate that stops it, quoted, with its line. *Dose* =
the rung in `SPILL-DOSE.json` **[F]** in twips, with the fraction of the document's total `w:before` it is
**[M]**. *Achieves?* = whether that arm, as written, can name that dose on this page.

| document | element that spills | w:before on it | arm that should fire | guard that blocks it (Java, line) | measured dose | current arm achieves dose? |
|:--|:--|--:|:--|:--|--:|:--|
| **script-devanagari-heavy-08** | child 12, trailing sentence after the 7-row tbl 11 | **358 tw / 17.90 pt** | `shaveToFit` (982, called 2993) | 2986 `if (writtenTw > pageBudgetTw - fitReserveTw` … (writer's sum is 268.8 pt *under* the paper); then 2787 `if (judgedSlackTw >= 0 && wantTw > 0)` with `wantTw = GOOGLE_UNDERCOUNT_TW - judgedSlackTw` = 1 531 − 5 375 < 0 | **20 pt** = 400 tw = **3.15 %** of 12 686 tw | **No.** `shaveToFit` would pay 400 from one gap (1 015 available) and never runs. The only reachable arm, `shaveLastGap` (1323), caps at **358 tw = 17.90 pt** — 42 tw short of the smallest rung tried |
| **330_cad_drawing_sheet** | child 10, trailing note, before 0; last row of tbl 9 | **0 tw** | `shaveToFit` (982/2993) | 2743 `if (autoSlackTw >= 0 && wantTw > 0)` with `autoSlackTw = pageBudgetTw - writtenTw` ≈ 6 858 tw → `wantTw` < 0; and 2986 (the page was rewritten *and fitted*, so its sum is not over the paper) | **120 pt** = 2 400 tw = **34.84 %** of 6 888 tw | **No.** `shaveToFit` would pay 2 400 from 1 981 + 419 of 1 020 and never runs. `shaveGapThatCanPay` max gap 1 981 < 2 400 (1489); `shaveEvenly` cap 602 < 2 400 (1086); `shaveTableGaps` payable **0 tw** (1426) |
| **eq-matrix-05** | child 26, 17 anchored drawings, before 0; tbl 25 above it | **0 tw** | `shaveToFit` (982/2993) | 2986 (writer's sum 503.5 pt under the paper); 2787 (`wantTw` = 1 531 − 10 070 < 0); and 2827 `if (googleOverTw > 0 && googleOverTw <= EVEN_SHAVE_MAX_TW)` — the arm that *would* name this debt caps it at 1 200 tw | **240 pt** = 4 800 tw = **51.13 %** of 9 388 tw; top-level component 4 325 × 0.5113 = **2 212 tw / 110.6 pt** | **Partly, and not by any arm.** `shaveToFit` can pay 2 212 (top-level stock 4 325) but not 4 800 (475 short) and never runs. `shaveLastBodyGap`'s subject is child 24's 590 (1370 refuses); `shaveGapThatCanPay` max 1 469 < 4 800 (1489) and < 1 500 (1497) |
| **itr-computation-with-slab-table** | rows 7–9 of the 9-row tbl 12; empty child 13, before 0 | **0 tw** | `shaveEvenly` (1045) — cap 799 tw ≥ the 744 tw the page needs | 2825 `if (!autoFlowLines() && googleExtraTwSeen > 0 && carriesRtlText(pg))` — the page is Latin/Devanagari, not RTL. Behind it: 2739 (scope), 1497 (`val < FOOTER_SHAVE_MIN_TW`, max gap 292), 1489 (single gap cannot hold 744) | **240 pt** = 4 800 tw = **52.98 %** of 9 060 tw; top-level component 1 115 × 0.5298 = **591 tw / 29.5 pt** | **Yes, if it were reached.** The page is 39.4 pt from the paper, so `autoSlack` names `wantTw` ≈ **744 tw / 37.2 pt** ≥ the 591 tw / 29.5 pt needed, and `shaveEvenly`'s cap (Σ min(gap,128) = 799 tw) covers 744 by 55 tw. No arm that is allowed to run can pay it |
| **041122-Account_Opening_Form** | child 428, footnote, 15 anchored drawings, **before 0**; the pin above it is child 426 | **0 tw** (pin 426 = **1 819 tw / 90.95 pt**) | `shaveLastBodyGap` (1359, called 2788) — the page s8 is **not** rewritten, so BODYGAP is the arm in scope, and its subject *is* the pin: gaps on s8 in order are `…979 (423), 1819 (426), 0 (428)` | 2787 `if (judgedSlackTw >= 0 && wantTw > 0)` with `judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen)` — s8 must be within 1 531 tw of the paper, i.e. `googleExtraTwSeen ≥ 2 968 tw (148.4 pt)` over its 12 337 tw declared height | **not stated.** 240 pt = 4 800 tw = **4.40 %** of 109 187 tw → **52.9 pt** in s8; 480 pt → 105.8 pt; one sheet paid at both, plateau at 11 sheets | **Would pay if named.** `shaveLastBodyGap` takes the whole `wantTw` (≤ 1 531 tw = 76.55 pt) out of the 1 819-tw pin and refuses nothing (`if (val < wantTw) return 0;` passes). The dose is 1.4× what the 240-pt rung gave this page |
| **Account_Opening_Form_Fillable_filled** | child 424, same footnote, 15 drawings, **before 0**; pin child 422 | **0 tw** (pin 422 = **1 819 tw / 90.95 pt**) | same (`shaveLastBodyGap`, 2788) | same (2787) — s8 declared 12 337 tw, so `googleExtraTwSeen ≥ 2 968 tw` is the threshold | **not stated**; 240 pt = 4.40 % of 109 103 tw → 52.9 pt in s8; plateau at 11 | same as 041122 |
| **Prakashan_Print_Fidelity_Handbook** | child 151, the COLOPHON, 22 anchored drawings, **before 0**; pin child 149 | **0 tw** (pin 149 = **2 015 tw / 100.75 pt**) | `autoSlack` → `shaveGapThatCanPay` (2744 → 1480) — s9 **is** rewritten (6 auto paragraphs) | 2739 `if (autoRewrote && (autoSlackAll() \|\| googleExtraTwSeen > pageBudgetTw \|\| unpaidCellGrowth)` — needs Google's excess to exceed a whole sheet (16 836 tw). Everything behind it passes: 2743 (`autoSlackTw` ≤ 1 584 tw → `wantTw` ≥ −53, i.e. within 53 tw of naming a dose), 1497 (2 015 ≥ 1 500), 1489 (2 015 ≥ `wantTw`) | **not stated.** 240 pt = 4 800 tw = **5.24 %** of 91 670 tw → **23.1 pt** to s9, 60.4 pt to its largest segment (s4); plateau at 11 | **Yes, if the scope allowed.** `shaveGapThatCanPay` walks back from the end of s9, finds child 149's 2 015 tw, and pays up to 1 531 tw = **76.55 pt** — 3.3× the dose the rung gave this page |

### 1.1 script-devanagari-heavy-08 — 1 → 2 **[F]**

14 body children (12 `w:p`, 1 `w:tbl`), 0 hard page breaks, 8 `wp:anchor` all `relativeFrom="page"`, 0
inline **[M]**. Total `w:before` **12 686 tw / 634.30 pt** over 33 attributes; top-level **7 100 tw /
355.00 pt** over 12 **[M]**. Top-level inventory: `0, 705, 1015, 623, 609, 771, 631, 823, 597, 601, 367
(child 10, empty spacer, line 158 exact), 358 (child 12)` **[M]**. In-table: 21 gaps / 5 586 tw, **all 21
first-in-cell** → `shaveTableGaps` payable **0 tw** **[M]**. Declared height 11 461 tw / 573.0 pt → **268.8 pt
of room in the model** **[M]**.
All 12 paragraphs are `line="13" lineRule="exact"` → **the page was never rewritten** **[M]**, so
`shaveLastGap`/`shaveBandGap`/`shaveFootRow`/`shaveGapThatCanPay` (all inside 2476 or 2541) are out, and the
only arm whose scope admits this page is BODYGAP (2784), which names nothing (want < 0).
`shaveLastGap` (1323) is reachable only through the rewrite, and caps at `Math.min(val, wantTw)` = 358 tw =
17.90 pt. **17.90 pt vs a smallest-clearing rung of 20 pt: not demonstrably enough.**

### 1.2 330_cad_drawing_sheet — 1 → 2 **[F]**

12 body children, 2 tables, 0 page breaks, 115 `wp:anchor` all page-relative **[M]**. Total **6 888 tw /
344.40 pt**; top-level **4 680 / 234.00** over 9; largest **1 981** (child 4), then 1 020, 947, 642 **[M]**.
In-table 40 gaps / 2 208 tw, **all first-in-cell** → payable **0 tw** **[M]**. Declared 9 978 tw / 498.9 pt →
**342.9 pt of room** **[M]**. Five `line="240" auto` paragraphs → **the page was rewritten and fitted**
**[M]**, so `autoRewrote` is true, the rewrite gate (2476) passed, and the arm that should pay is `autoSlack`
(2744) — but `autoSlackTw ≈ 6 858 tw` and `wantTw` is negative. The 120 pt dose is **34.84 %** of the
document's entire `w:before`: this is the largest relative dose of the seven and the model does not see the
page as near the paper at all.

### 1.3 eq-matrix-05 — 1 → 2; 150 pt did not clear, 240 pt did **[F]**

28 body children, 2 tables, 36 anchors page-relative, 35 `w:txbxContent` **[M]**. Total **9 388 tw /
469.40 pt**; top-level **4 325 / 216.25** over 25; largest **1 469** (child 21, an empty `line="631" exact`
spacer), then 673 (child 1), 590 (child 24) **[M]**. In-table 5 063 tw over 112 gaps, 92 first-in-cell,
payable **0 tw** **[M]**. Declared 6 766 tw / 338.3 pt → **503.5 pt of room** **[M]**. All paragraphs exact →
**never rewritten** **[M]**.
Because 4 800 tw > the page's entire 4 325 tw top-level stock, the clearing rung can only be read as "the
top-level component, 2 212 tw / 110.6 pt, plus whatever the in-cell gaps give" — and every in-cell gap is
refused at 1426. **This is the one document of the seven for which no allocation the engine owns can deliver
the nominal dose**; `shaveToFit` comes closest (4 325 of 4 800).

### 1.4 itr-computation-with-slab-table — 1 → 2; 60 and 120 did not clear, 240 did **[F]**; 380 tw does not clear **[F]**

15 body children, 4 tables, 2 anchors **[M]**. Total **9 060 tw / 453.00 pt**; top-level only **1 115 tw /
55.75 pt** over 10 gaps, largest **292** (child 4) **[M]**. In-table **7 945 tw / 397.25 pt** over 132 gaps,
130 first-in-cell, payable **0 tw** **[M]**. Declared 16 049 tw / 802.5 pt → **39.4 pt of room** — the
closest of the four one-page documents to the paper **[M]**. Five auto paragraphs → **rewritten** **[M]**.
This is the sharpest near-miss in the corpus: `autoSlack` names `wantTw` = 1 531 − 787 ≈ **744 tw / 37.2 pt**,
which exceeds the 591 tw / 29.5 pt the clearing rung's top-level component needs, and `shaveEvenly`'s cap on
this page (Σ min(gap,128) = **799 tw**) covers 744 by 55 tw. Two guards stop it: 2739 (scope) and then
`carriesRtlText(pg)` at 2825. `shaveGapThatCanPay` cannot help (no gap ≥ 1 500, 1497).

### 1.5 041122 / Fillable — 9 → 12, 8 hard page breaks, 9 segments **[M]**

The spilling sheet carries 0 words and 15 images, matched by the relay to the 15 `<w:drawing>` of the last
paragraph **[F]**. Last segment (children 410–428): `1100 (410, the 618-drawing block) → 684 (412) → tbl 413
→ 797 (415) → tbl 416 → 2015 (418) → tbl 419 → 0 (420) → tbl 421 → 979 (423) → tbl 424 → 1819 (426) → tbl
427 (4 rows) → footnote 428, before 0, 15 drawings` **[M]**. So the pin that places the spill is child 426's
**1 819 tw / 90.95 pt**, and it is the **second-to-last** `w:before` on the page — exactly the address
`shaveLastBodyGap` reads (`starts.get(starts.size() - 2)`, 1367). **[M]**

Segment `w:before` sums **[M]**: `17 612, 7 198, 6 789, 8 580, 0, 0, 8 358, 36 582, 24 068` tw. The 240 pt
rung is 4.40 % of the document, so per segment it delivers `38.7, 15.8, 14.9, 18.9, 0, 0, 18.4, 80.5, 52.9`
pt. **The global ladder gave the spilling segment 52.9 pt; a per-page arm can name 76.55 pt on it.** 480 pt
doubles all of those and buys no page **[F]** — the plateau is not a dose shortage on s8, it is that s8 has
225 pt of room in the model and the residue is in the anchored shapes.

### 1.6 Prakashan — 10 → 12, 9 breaks, 10 segments **[M]**

Last segment (135–151): `… 402 (138), 71 (139), 260 (140), 97 (141), tbl 142, 0 (143), 62 (144), tbl 145,
0 (146), tbl 147 (6 rows, one 2 470 atLeast), 12-drawing AUTHORISATION (148), **2015 (149)**, tbl 150 (4
rows), COLOPHON 151 (22 drawings, before 0)` **[M]**. Segment sums **[M]**: `8 378, 3 412, 3 883, 11 171,
23 063, 2 550, 9 123, 10 408, 10 864, 8 818` tw; the 240 pt rung (5.24 %) delivers `22.0, 8.9, 10.2, 29.3,
60.4, 6.7, 23.9, 27.3, 28.5, 23.1` pt. s9 is rewritten (6 auto paragraphs) and sits **1 584 tw** from the
budget, i.e. **53 tw** on the wrong side of `GOOGLE_UNDERCOUNT_TW`. Its pin (2 015 tw) clears the 1 500-tw
floor at 1497. **This is the one document where the only thing between the arm and a payment is the
`googleExtraTwSeen > pageBudgetTw` conjunct at 2739.**

### 1.7 Arms that cannot reach any of the seven, and why

| arm | why it is out of reach |
|:--|:--|
| `shaveBandGap` (1292) | called only at 2563, inside `cellGrowTw >= FOOTER_SHAVE_MIN_TW && autoTw + cellGrowTw > pageBudgetTw` (2541) **and** `ctx.cellGrowPinnedTw * 4 >= cellGrowTw` (2562); it then takes the first top-level gap after the last `</w:tbl>`, which is the footnote/COLOPHON paragraph's `w:before="0"` on 041122, Fillable and Prakashan → `if (at < 0 \|\| val < wantTw) return 0;` |
| `shaveFootRow` (1223) | needs `w:trHeight w:val=… w:hRule="exact"` as the page's last row (1226); every last table on the seven is `hRule="atLeast"` (`330_cad` 230/260/220/230; `itr` 233; `041122` 230; `Prakashan` 410) → `if (hAt < 0 \|\| hVal < wantTw) return 0;` |
| `shaveEvenly` (1045) | scope `carriesRtlText(pg)` (2825) — 0 of the 7 carry RTL. Its 128-tw-per-gap cap (1580) and `EVEN_SHAVE_MAX_TW = 1200` (1570) are the only things that would exclude any of the seven after the scope: caps are 1 408 / 602 / 1 472 / 799 tw against debts of 400 / 2 400 / 4 800 / 4 800, so it could pay **only** `itr` (and only if `googleOverTw ≤ 1 200`) |
| `shaveTableGaps` (1398) | payable stock is **0 tw** on `script-devanagari`, `330_cad`, `eq-matrix`, `itr` — every in-cell gap is the first paragraph of its cell (1426). On `041122`/`Fillable` 9 920 tw and `Prakashan` 4 525 tw are payable, but the arm is only called from inside the rewrite (2433) and wants `cellPinnedTw` |

---

## 2. The distinct guard predicates doing the blocking, ranked

Ranked by how many of the 7 each one blocks — i.e. how many of the 7 it prevents from receiving the measured
dose from the arm that could otherwise deliver it.

| # | predicate (verbatim) | line(s) | blocks | which |
|--:|:--|:--:|:--:|:--|
| 1 | `if (firstParagraphInCell(pg, at)) continue;` | **1426** | **4** | script-devanagari, 330_cad, eq-matrix, itr — makes `shaveTableGaps` payable stock 0 tw, i.e. the 5 063–7 945 tw of in-cell `w:before` on those four is unreachable |
| 2 | `if (starts.size() < 2) return 0;` … `int at = starts.get(starts.size() - 2);` … `if (val < wantTw) return 0;` | **1366–1370** | **4** | `shaveLastBodyGap`'s subject is the **second-to-last** `w:before` on the page: 367 (< 400 needed, script-devanagari), 0 (330_cad), 590 (eq-matrix), 83 (itr). On 041122/Fillable the same address happens to be the correct 1 819-tw pin — the rule is right on two documents and wrong on four |
| 3 | `if (writtenTw > pageBudgetTw - fitReserveTw` … `&& !"1".equals(System.getProperty("p2w.noshave")))` | **2986–2987** | **3** | script-devanagari, 330_cad, eq-matrix — `shaveToFit` is the only allocation with the capacity (7 100 / 4 680 / 4 325 tw of top-level stock) and it is scoped on a sum that is 268.8 / 342.9 / 503.5 pt **under** the paper |
| 4 | `if (judgedSlackTw >= 0 && wantTw > 0)` with `int wantTw = GOOGLE_UNDERCOUNT_TW - judgedSlackTw;` / `if (autoSlackTw >= 0 && wantTw > 0)` with `int wantTw = autoSlackBoundaryTw() - autoSlackTw;` | **2786–2787**, **2742–2743** | **3**, +2 conditional | script-devanagari, 330_cad, eq-matrix — no dose is named at all, because the model gives those pages 268.8 / 342.9 / 503.5 pt of room and the formula names a dose only inside 76.55 pt of the paper. Conditionally also `041122`/`Fillable` s8, which names a dose only if `googleExtraTwSeen > 2 968 tw` (148.4 pt) |
| 5 | `if (!autoFlowLines() && googleExtraTwSeen > 0 && carriesRtlText(pg)) {` | **2825** | **7** nominal, **1** binding | `shaveEvenly` is RTL-only. Nominal on all 7; binding on **itr**, where its cap (799 tw) covers the 744 tw the page needs and no other arm can pay |
| 6 | `if (val < FOOTER_SHAVE_MIN_TW) continue;` (`= 1500`, 1593) | **1497** | **3** | `shaveGapThatCanPay` cannot use the gaps that would pay on script-devanagari (max 1 015), eq-matrix (1 469), itr (292). It also silently excludes 041122/Fillable s0/s1/s3 (max 124 / 229 / 202) — pages that are 400 tw from the paper and have no pin big enough |
| 7 | `if (val < wantTw) continue;` | **1489** | **3** | refuse-a-partial-payment: 330_cad needs 2 400 from a 1 981 gap, eq-matrix 4 800 from 1 469, itr 4 800 from 292 |
| 8 | `if (total <= 0 \|\| excessTw <= 0 \|\| cap < excessTw) return 0;` | **1086** | **3** | `shaveEvenly`'s 128-tw-per-gap cap: 602 (330_cad), 1 472 (eq-matrix), 799 vs 4 800 (itr) — only itr is inside its cap |
| 9 | `if (at < 0 \|\| val <= 0) return 0;` + `if (tableDepthAt(pg, at) > 0) return 0;` | **1337–1338** | **3** | `shaveLastGap` has no subject on 330_cad (child 10 = 0), eq-matrix (child 26 = 0), itr (child 13 = 0) |
| 10 | `if (autoRewrote && (autoSlackAll() \|\| googleExtraTwSeen > pageBudgetTw \|\| unpaidCellGrowth)` …) {` | **2739–2740** | **1** | **Prakashan** — the only document of the seven where every other guard in the chain passes (s9 slack ≤ 1 584 tw, pin 2 015 ≥ 1 500). `unpaidCellGrowth` needs `cellGrowTw >= 1500 && gaveTw == 0` (2639) |
| 11 | `if (googleOverTw > 0 && googleOverTw <= EVEN_SHAVE_MAX_TW) {` (`= 1200`) | **2827** | **1** | eq-matrix: the debt the arm would name is ~240 pt (4 800 tw), four times the 1 200-tw ceiling |
| 12 | `if (hits.isEmpty() \|\| total < wantTw) return 0;` | **1430** | **1** | 330_cad: in-cell stock 2 208 tw against 2 400 wanted — 192 tw short, before #1 is even applied |

Rows 3 and 4 are one idea wearing two hats: **the engine names a dose only for an overrun it believes in, and
on 4 of the 7 it does not believe in one.**

---

## 3. The one general engine change to try first

**Replace the RTL belt at line 2825 with the double-count guard its sibling at 2784 already carries.** One
conjunct, swapped:

```java
// 2825, today
if (!autoFlowLines() && googleExtraTwSeen > 0 && carriesRtlText(pg)) {
// proposed
if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0) {
```

Nothing else changes: `EVEN_SHAVE_MAX_TW = 1200`, `EVEN_SHAVE_STEP_TW = 128`, the
`if (total <= 0 || excessTw <= 0 || cap < excessTw) return 0;` refusal (1086) and the dose
`googleOverTw = (writtenTw + googleExtraTwSeen) - pageBudgetTw` (2826) all stay exactly as they are.

**Why this one, on the evidence.**

1. **It is the only arm in the file whose scope is already the right predicate and whose dose is already the
   right quantity.** Every other arm needs either a new scope (2986, 2476, 2739) or a new dose
   (`GOOGLE_UNDERCOUNT_TW − slack`, 2786). This one asks the question the class is about — *does Google's
   modelled height cross the paper?* — and pays exactly that crossing (2826). §0.2(a) shows the crossings on
   these documents are 0–60 pt, which is precisely the band `EVEN_SHAVE_MAX_TW = 1200` admits.
2. **Its allocation is the safest in the family, and it is the one the engine's own measurements endorse.**
   It moves every top-level gap by the same fraction, and no gap by more than 128 tw (6.4 pt). On
   `041122` s0 that is 1 131 tw spread over 246 gaps = **4.6 tw (0.23 pt) per gap** — an order of magnitude
   below the 5 px the displacement check resolves (the same argument the arm's own comment makes at
   1045–1060 for `77_arabic_rtl_document`). `shaveToFit`, the alternative, would empty the largest gaps
   first and move whole paragraphs by 6 pt each.
3. **It already refuses a partial payment** (1086): it either covers the modelled crossing in full or writes
   nothing, so it cannot repeat the "bytes moved, page count unchanged" trade the family was refused for.
4. **It reaches the one document where every other guard is already passed** — `itr` (cap 799 tw vs a
   744-tw want) — and it is the only arm with a plausible route into `script-devanagari` (needs
   `googleExtraTwSeen > 3 844 tw / 192.2 pt`, since 16 836 − 1 531 − 11 461 = 3 844),
   `041122`/`Fillable` s8 (needs `> 2 968 tw / 148.4 pt`) and `Prakashan` s9.
5. **The `!ctx.autoPage` swap is not cosmetic, it is required.** `writtenTw` is reassigned to the rewritten
   page's own height at 2685 (`writtenTw = autoTw;`) while `googleExtraTwSeen` still holds the **pre-rewrite**
   excess, so on a rewritten page `writtenTw + googleExtraTwSeen` at 2826 double-counts the excess. Line 2784
   carries `!ctx.autoPage` for exactly that reason; 2825 does not. Removing the RTL belt without adding it
   would let a double-counted debt fire on every rewritten page. **[D]**

**Risk to the other 237 documents, measured where measurement exists.**

* The change widens the arm from "RTL pages only" to "every page whose modelled Google crossing is in
  (0, 1 200] tw". That is close to the whole page-count-refusal population: the engine's own comment at 2387
  puts the Google line-box excess at "170 of the 191 page-count refusals". Expect a large moved set.
* The measured cost of an *earlier, uncapped* version of this arm is on record: scoped on the excess alone,
  it fired on `310_court_judgment` (a Latin page Google renders correctly) and took its share@5 from **1.01
  to 58.69** (comment at 1050–1060). That measurement is what bought `carriesRtlText`. **But it was taken
  before the 128-tw-per-gap cap existed** (the cap at 1580 carries its own 12 Dec measurement); the failure mode was one gap losing 747 of
  its 11 119 twips, which the cap now forbids. So the risk is bounded by a guard that did not exist when the
  risk was measured — which is exactly why this is the change to *try*, and why it must be measured, not
  assumed.
* Cost per document if it over-fires: at most 60 pt of total shave, at most 6.4 pt per gap, spread over every
  top-level gap on the page; the page can only get shorter, so it cannot add a page in either reader.
* **Accept criterion before landing.** With `-Dp2w.debugFlow=1` the arm prints `EVENSHAVE over= paid=
  written=` (2833). Require: (a) `itr` moves to 1 page; (b) on the 244-document corpus, every document that
  Google renders at its source count today either does not move or moves by ≤ 5 px share@5, and none gains a
  LibreOffice page break (`regress.py --check`); (c) `Prakashan`, `041122` and `Fillable` lose at least one
  sheet each, or the arm is shown not to fire on them (then the finding is that their residue is not in
  `w:before` — see §0.2(b) for `041122` s8).
* **If (b) fails**, the fallback that keeps the arm's dose and allocation and narrows only its reach is to
  add `&& googleOverTw <= 600` (30 pt) — the crossings on `script-devanagari` (20 pt rung) and `itr` (37.2 pt
  want) both sit inside 30 pt, while the pages the model over-predicts on are, by the 51-document measurement
  at 2721–2737, further out.

**What this does not fix, and what the second change would be.** `330_cad` (342.9 pt of modelled room) and
`eq-matrix` (503.5 pt, and a debt four times the 1 200-tw ceiling) are out of reach of any shave whose dose is
a crossing of the paper: the engine does not believe those pages are near it. For them the honest next step is
not a shave rule but the height model — the drawings are all `wp:anchor relativeFrom="page"` and cost the flow
model nothing (`spacingTw` skips `w:txbxContent`, comment at 2748–2752), which is where 343–504 pt of
uncharged ink plausibly lives; **that is a hypothesis from the XML, not a measurement.** Second-ranked shave
change, if a shave is what is wanted: retarget line 2986 onto the judged Google height
(`writtenTw + googleExtraTwSeen > pageBudgetTw - fitReserveTw`, dose = that sum minus the threshold), which
would reach all four one-page documents by capacity (400 / 2 400 / 2 212 / 591 tw needed against 7 100 / 4 680
/ 4 325 / 1 115 tw of top-level stock) — but it uses `shaveToFit`'s largest-first allocation, whose top-margin
hazard is already measured (comment at 2956–2961: `very-long-single-column-table` share@5 2.36 → 70.09), so
it is the more expensive bet.

---

## Appendix A — measured `w:before` inventory (all seven, from `/scratch/input/*.docx`) **[M]**

| document | body children | hard `w:br page` | total w:before (tw / pt) | top-level (tw / pt) | largest top-level | in-table (tw / pt) | first-in-cell | `shaveTableGaps` payable | anchors (all `relativeFrom="page"`) |
|:--|:--:|:--:|--:|--:|--:|--:|--:|--:|:--:|
| script-devanagari-heavy-08 | 14 (12 p / 1 tbl) | 0 | 12 686 / 634.30 | 7 100 / 355.00 | 1 015 (c2) | 5 586 / 279.30 | 21 of 21 | **0 tw** | 8 |
| 330_cad_drawing_sheet | 12 (9 p / 2 tbl) | 0 | 6 888 / 344.40 | 4 680 / 234.00 | 1 981 (c4) | 2 208 / 110.40 | 40 of 40 | **0 tw** | 115 |
| eq-matrix-05 | 28 (25 p / 2 tbl) | 0 | 9 388 / 469.40 | 4 325 / 216.25 | 1 469 (c21) | 5 063 / 253.15 | 92 of 112 | **0 tw** | 36 |
| itr-computation-with-slab-table | 15 (10 p / 4 tbl) | 0 | 9 060 / 453.00 | 1 115 / 55.75 | 292 (c4) | 7 945 / 397.25 | 130 of 132 | **0 tw** | 2 |
| 041122-Account_Opening_Form | 430 (403 p / 26 tbl) | 8 | 109 187 / 5 459.35 | 19 965 / 998.25 | 2 015 (c418) | 89 222 / 4 461.10 | 632 of 681 | 9 920 tw | 2 653 |
| Account_Opening_Form_Fillable_filled | 426 (397 p / 28 tbl) | 8 | 109 103 / 5 455.15 | 20 596 / 1 029.80 | 2 015 (c414) | 88 507 / 4 425.35 | 669 of 718 | 9 920 tw | 2 656 |
| Prakashan_Print_Fidelity_Handbook | 153 (139 p / 13 tbl) | 9 | 91 670 / 4 583.50 | 37 561 / 1 878.05 | 2 015 (c149) | 54 109 / 2 705.45 | 316 of 417 | 4 525 tw | 502 |

## Appendix B — per-segment top-level gaps and pins (multi-sheet documents) **[M]**

| document | segment | top-level `w:before` sum (tw) | largest top-level gap | gaps ≥ 1 500 tw | rewritten? |
|:--|:--:|--:|--:|:--|:--:|
| 041122 / Fillable | s0 | 1 134 | 124 | none | yes |
| | s1 | 3 372 | 229 | none | yes |
| | s2 | 3 883 | 1 477 | none | **no** |
| | s3 | 3 109 | 202 | none | yes |
| | s4 / s5 | 0 / 0 | 0 | none | yes |
| | s6 | 0 | 0 | none | **no** |
| | s7 | 1 073 | 674 | none | yes |
| | s8 (the spilling segment) | 7 394 | **2 015 (c418), 1 819 (c426)** | 2 015, 1 819 | **no** |
| Prakashan | s0 | 6 683 | 2 015 | 2 015 | **no** |
| | s1 / s2 / s5 | 2 506 / 3 883 / 2 550 | 814 / 814 / 814 | none | **no** |
| | s3 | 4 565 | 2 015 | 2 015 | **no** |
| | s4 | 2 415 | 663 | none | yes |
| | s6 | 8 539 | 1 348 | none | yes |
| | s7 | 1 094 | 544 | none | yes |
| | s8 | 1 517 | 451 | none | yes |
| | s9 (the spilling segment) | 3 809 | **2 015 (c149)** | 2 015 | yes |

Read this with §2 #6: `shaveGapThatCanPay`'s 1 500-tw floor means only `041122` s8 and `Prakashan` s0/s3/s9
have a gap it can use at all — and of those, s8 and s0/s3 are the pages that were **not** rewritten, so
`autoSlack` (which requires `autoRewrote`) cannot touch them. `Prakashan` s9 is the single page in the whole
set where the arm, its dose and its gap all line up and only the scope conjunct stands in the way.

Constants quoted, from `DocxWriter.java`: `GOOGLE_LINE_EM = 1.18` (192), `AUTO_LINE_EM` (260),
`GOOGLE_UNDERCOUNT_TW = 1531` (1514), `EVEN_SHAVE_MAX_TW = 1200` (1570), `EVEN_SHAVE_STEP_TW = 128` (1580),
`FOOTER_SHAVE_MIN_TW = 1500` (1593), `FOOT_NUDGE_MAX_TW = 400` (1609), `fitReserveTw` default 96 (2940),
`p2w.autoreserve` default 400 (2952). Page budget 16 836 tw (841.8 pt) is quoted from the engine's own
comments (2694–2725), not measured here.
