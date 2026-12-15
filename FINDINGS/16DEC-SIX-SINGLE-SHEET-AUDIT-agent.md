# AUDIT — the six SINGLE-SHEET Google page-count refusals (p2w docx engine)

**16 Dec 2026 · read-only audit.** Clone `github.com/kavopdf/app` at **`c11019a`** ("claim: fixer takes
the slot"). The clone's own docx engine fingerprint, computed here from
`app/src/main/java/com/kavopdf/app/engine/*.java` (excluding `TxtWriter.java`, the rule in
`tools/p2w-bench/regress.py:119,163-177`) is **`7cef7b3b4a2da27c`** — the same engine every one of the
244 store rows names, so the store's numbers are current for this tree.
`benchmarks/gverify/*.json`: **244 rows, 244 on `7cef7b3b4a2da27c`, 9 `page_count_refused`** — the six
audited here plus `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`.
Nothing was edited, committed, built, uploaded or claimed. No number below is mine: each carries its
file. Where a number is absent from the repo it says **not recorded**.

---

## 1. Two corrections to the reading list, found while reading it

The brief's named dead arms hold, but three entries of the **16 Dec arms triage** (the file the brief
points at) are stale, and one is refuted the same day. A run that trusts it rebuilds dead work:

1. **U1 (newspaper band double-charge) is already LANDED**, not untried — `PICBAND_MIN_FRAC = 0.75f`
   is in the tree at `DocxWriter.java:4623` (used at `:6659`), and `FIXER-BRIEF.md`'s 15 Dec block
   records it as landed `f09111520` with Google 2→1. It is also not one of the six.
2. **U4 (the `spacerSplitTw` cumulative ledger) is refuted by measurement, not untried** —
   `FINDINGS/16DEC-THE-SPACER-SPLIT-IS-LOAD-BEARING-AND-THE-LEDGER-IS-INERT-relay.md`: built on engine
   `1b3e487536ad2f49`, **19 of 244** bodies changed, **0 of 15 refusals cleared**, share@5 identical on
   all 19. "Do not spend a run on it again."
3. **U8 (`BREAK_WHEN_UNFITTABLE`) is refuted on the byte diff** —
   `FINDINGS/THE-CELL-IS-THE-CHARGE-…-16DEC-relay.md` §4: flipped true, 244 converted, **0 of 244
   `document.xml` changed**, `UNFIT-HIT` printed zero times.

---

## 2. The six — page count, and what the surplus sheet actually carries

Store fields `want` / `pages` / `extra_pages` are `benchmarks/gverify/<name>.json`; the description of
the drawn content is `FINDINGS/THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS-…-16DEC-relay.md`
(§2, §4), which rendered all six through Drive (`gpage.py`, suffix `diag16dec`) — **all six returned
2 pages**.

| document | src → Google (store) | surplus page (store: words / chars / drawings / images) | what is drawn on the surplus sheet |
|:--|:--|:--|:--|
| `300_prescription_rx` | 1 → 2 | p2: 23 / 124 / 1 / 1 | two-line disclaimer (23 words) at 11.48–31.93, a 2.25 pt paragraph mark, then the signature image (page-anchored, `wrapNone`, at its own y 647.89–692.14) |
| `330_cad_drawing_sheet` | 1 → 2 | p2: 14 / 61 / 11 / 1 | five title-block rows (`REVISION C` … `CHECKED BY R. IYER`), a horizontal rule, a page-anchored image at 575.84–582.59 |
| `eq-matrix-05` | 1 → 2 | p2: 49 / 53 / 1 / 17 | matrix content from y 89.41 to 621.27; last flow line is the `∣ 4 ∣ 5 ∣ 0 ∣ 5 ∣ 0 ∣ 4` row at 619.02–621.27 |
| `itr-computation-with-slab-table` | 1 → 2 | p2: 24 / 118 / 7 / 0 | `Less: advance tax paid 10,000.00`, then `Balance tax payable / (refundable) 13,427.20` at 40.07–50.07, then an engine-invented 2.25 pt empty paragraph mark |
| `price-list-right-aligned-amounts` | 1 → 2 | p2: 24 / 127 / 1 / 0 | one block, two lines: `Prices ex-works Pune …` and `For orders: …` (the second written `w:line="10" auto`, so Google overlaps it on the first) |
| `script-devanagari-heavy-08` | 1 → 2 | p2: 13 / 61 / 1 / 0 | exactly one line, `अभ्यास: उपर्युक्त शब्दों को …`, at 66.49–83.61 — the document's last paragraph |

All six are 1 page in LibreOffice (`soffice`, same finding §0): the refusal is Google-only.

---

## 3. Judged height vs the 16836-tw budget, and the under-count

`judged` is the engine's own `FLOW … writtenTw` under `-Dp2w.debugFlow=1`, printed in
`FINDINGS/THE-SIX-SINGLE-SHEET-OVERFLOWS-…-16DEC-relay.md` §1–2 (reproduced to the twip by
`AUTO-SLACK-ARM-CLEARS-TWO-…-16DEC-fixer.md` §1). `slack` = budget − model height
(`FINDINGS/16DEC-PER-PAGE-AUDIT-…-41-PAGES-MEASURED-agent.md`). `Google last-ink y` and the
`under-count` are `tools/p2w-bench/FINDINGS/15DEC-PER-ELEMENT-CHARGE-VS-GOOGLE-LAST-INK-onyx.md` §2
(measured off a fresh Drive export of all 15). `deficit` is what the page must give up for the surplus
block to stay on sheet 1 (six-mechanisms §1). I did **not** re-run any conversion.

| document | w:top (tw) | usable band (tw) | judged (tw) | budget | slack (tw) | Google last-ink y (pt) | under-count (tw) | deficit (tw) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|
| `300_prescription_rx` | 264 | 16574 | **16664** | 16836 | +172 | 684.96 | **+13211** | 1166 |
| `330_cad_drawing_sheet` | 395 | 11511 | **11746** | **11904** | +158 | 582.24 | **+10869** | 1202 |
| `eq-matrix-05` | 1649 | 15189 | **8447** (auto 8324, rewrite ABANDONED) | 16836 | +3829 | 495.84 | **+14972** | 10621 |
| `itr-computation-with-slab-table` | 387 | 16451 | **16436** (auto 17081 → SHAVE) | 16836 | +400 | 107.04 | **+1558** | 551 |
| `price-list-right-aligned-amounts` | 987 | 15851 | **16187** | 16836 | +649 | 198.24 | **+2412** | 1018 |
| `script-devanagari-heavy-08` | 1330 | 15508 | **12791** | 16836 | +1328 | 80.16 | **+2415** | 117 |

`330`'s budget is **11904**, not 16836: it is the landscape sheet (`595.28 pt × 20 − 2`).
Two readings of "under-count" are in the repo and they are not the same quantity: the 15 Dec `gap`
(Google's whole laid height minus the engine's charge — it **includes the surplus sheet's own ink**)
and the 16 Dec `deficit` (the height to be given up to keep the block). Both are shown.

**Where the under-count is, per document, with the emitter.**

| document | deciding construct | twips it is short by | file:line that emits it (read in this clone) |
|:--|:--|--:|:--|
| `300` | `w:spacing w:before="1371"` on the disclaimer (body child 15) | 1166 | value decided in `fitPage`, `DocxWriter.java:1620-1627` (`room = budgetTw − flowTw; gap = min(beforeTw, room − lineTw)`), emitted by `spacing()` `:305-307` |
| `330` | the title-block **row set** not fitting (5 × `w:trHeight 230–290 hRule="atLeast"`) | 1202 | ordinary row emitter `DocxWriter.java:9489` (`w:hRule="atLeast"/><w:cantSplit/>`) |
| `eq-matrix-05` | 35 carrier paragraphs holding only a `wp:anchor` `wrapNone` box, each `w:line="1" exact` | 10621 | `SHAPE_PARA_PPR` `DocxWriter.java:5021-5027`; charged 1 tw each by `flowTwOf` `:4386` |
| `itr` | row set (rows 7–8, `w:trHeight 343` / `233`, `atLeast`) + a trailing empty `w:p` | 551 | row emitter `:9489`; trailing carrier `:1663` |
| `price-list-right` | `w:spacing w:before="1898"` on the footer (body child 6) | 1018 | `fitPage` `:1620-1627` → `spacing()` `:305-307` |
| `script-dev` | `w:spacing w:before="358"` on the last paragraph (body child 12) | 117 (render needs ≥178) | `fitPage` `:1620-1627` → `spacing()` `:305-307` |

Two model-level defects sit under all six, and neither is the deciding construct on any one page:
`ctx.budgetTw = round(ph × 20) − PAGE_ROUNDING_TW` at **`DocxWriter.java:2266`** (with
`PAGE_ROUNDING_TW = 2` at `:564`) budgets the **whole sheet** — `w:top` (264–1649 tw here) is never
deducted, so three of the six (`300` +90, `330` +235, `price-list-right` +336) are judged to fit while
already exceeding their usable band. And `spacingTw()` at **`:715-720`** charges nothing for a cell's
`w:before`/`w:line` (`if (depth == 0) sum += digits(...)`), which is construct **A** in the 15 Dec
audit — the largest single term on `300`, `330`, `eq-matrix`, `itr` and `price-list-right`.

---

## 4. What has already been built and measured, per document

Source: `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` §(b) (52 arms,
each traced to its proving finding), plus the newer 16 Dec measurements named below. **Bold** = the
arm is dead repo-wide and must not be rebuilt.

| document | arms already built + measured on it | result |
|:--|:--|:--|
| `300` | one-sheet auto box + v3–v6 tight-pitch-guard variants; even shave (all forms); **floored-exact**; **autoSlack 1531**; autoSlack gate fix; autoSlack 4000; **pinned growth**; **row-height levers** (`trHeight`, cell `w:line`); `w:noWrap`; UHID column widen | only `autoSlackTw=4000` cleared (2→1, probe, 50 of 244 bodies). 16 Dec: `autoSlack` guard `>0` **CLEARED** it (2→1) but cost 8 documents; `w:before` clamp 1371→205 **CLEARED** (2→1); three construct fixes together **CLEARED** (signature −5.5 pt vs HEAD's +79.1) |
| `330` | **`lineRule` family** incl. `autoEm=1.28`; **`trHeight` exact**; `footPart`; **autoSlack 1531/4000**; **pinned growth**; one-sheet auto; **AUTO-CELL-ON-REWRITE**; per-face em; `w:cantSplit` stripping | nothing closes it. `footPart` declines (`bottomTw 5238 < 10715`); 16 Dec `autoSlack >0` left it at 2 and made its LO share@5 **7.08 → 10.83** |
| `eq-matrix-05` | table rows as the shortfall; `cellGrow` vs shortfall; **body-gap / `judgedSlackTw`+`cellUnpaidTw`** (largest `w:before` 1469 < 1606 needed, `document.xml` byte-identical); flow `lineRule`; **autoSlack**; fold-the-carrier-into-the-paragraph-above | rewrite **ABANDONED** (`auto 8324 ≤ written 8447`); carrier fold measured **worse** (share@5 25.08 → 46.31). Shortfall location **not located by any run** |
| `itr` | **pinned growth** (returns 5 of 8 spilled lines); **autoflow**; **AUTO-CELL** 40/47; **autoSlack**; `clipToPaper`; **row-height unit** (`autoLineUnitTw`) | nothing clears it. `clipToPaper` refuted — `onPage` (`PdfToWord.java:3495`) already drops the glyphs; `autoSlack >0` unchanged at 2 |
| `price-list-right` | **autoSlack 1531**; even shave; **`trHeight` / cell `w:line`**; flow `lineRule`; **`atLeast`→`exact`**; **pinned growth**; **AUTO-CELL** | pinned growth **clears 2→1** (17 rose, 12 of them not refused); AUTO-CELL 39/42 but LO 2.08 → 15.46; 16 Dec `autoSlack >0` **CLEARED**; `w:before` clamp 1898→879 **CLEARED** |
| `script-dev` | one-sheet auto; cell-grow gate widening; **per-family `atLeast` lead**; **`cellWrapLines`**; **`lineRule=auto`/`autoflow`** (no rewrite emitted); **per-face em** | every arm clears nothing or destroys it: share@5 1.69 → 93.21 (one-sheet), 0.90 → 87.53 (flow-only). 16 Dec: `w:before` clamp 358→241 **did not** clear, **358→180 CLEARED** |

The repo-wide dead families the brief names, confirmed in the tree and the measurements:
`w:lineRule` variants (closed on the Google leg — `FIXER-BRIEF.md` 15 Dec block, "do not build any
`w:lineRule` variant of this class again"); autoslack/shave family (closed 15 Dec, re-refused 16 Dec);
body-gap / `judgedSlackTw` (inert, twice); `trHeight` exact (LibreOffice hard-clips — ink 18→6);
floored-line unit (Google 15 → 21); band-gap shave (4 cleared, 2 worse, branch only);
cells-follow-page-rewrite / AUTO-CELL (5 of 15 cleared, 7 LO documents worse, "do not re-measure").

---

## 5. RECOMMENDATION

**Build the `w:before` room clamp with a measured per-page reserve — the arm named in
`FINDINGS/THE-BEFORE-CLAMP-IS-PROVEN-ON-GOOGLE-FOR-THREE-OF-SIX-16DEC-relay.md` — at
`DocxWriter.java:1620-1627` (fitPage's gap clamp), with the companion budget fix at `:2266`.**

* **Evidence it closes the most of the six — measured on Google, not arithmetic.** One `w:before`
  integer per document, published as release assets with a unique name per arm, control rendered
  first: `300` 1371→205 **2 → 1**, `price-list-right` 1898→879 **2 → 1**, `script-dev` a dose sweep
  358 / 241 / 180 / 120 / 0 → 2 / 2 / **1** / **1** / **1**. **Three of six, the only arm in the repo
  with a Google-render clearance on more than two of these six.** The closest rivals clear two:
  `autoSlack` guard `>0` (300, price-list-right — and it costs 8 documents).
* **Why it is not the refuted shave family.** Google breaks the page for a `w:before` that crosses the
  bottom and then **discards that gap at the top of the new sheet** — measured on all six: every
  surplus page's first mark sits at the declared `w:top` (script 66.49 vs 1330 tw = 66.5; 300 11.48 vs
  264 tw = 13.2; price-list 47.67 vs 987 tw = 49.35). So an unclamped gap buys a whole sheet and draws
  nothing, and clamping it moves only the block below the gap: **nothing above it moves.** Measured
  cost on the pipeline's own metric: share@5 **4.94 / 4.28 / 2.08 — unchanged** on the three. The
  autoslack shave took the page's *largest* gap instead and paid 8 documents; the clamp's scope is
  "the gap that would cross the bottom", which is a different set.
* **The exact change.** `fitPage`'s clamp is already `gap = min(beforeTw, room − lineTw)` at `:1627`
  with `room = budgetTw − flowTw` at `:1620`. Two edits: (i) `:2266` — budget the **band**, not the
  sheet (`ph − w:top − w:bottom`, `PAGE_ROUNDING_TW` retained); (ii) `:1627` — subtract the reserve:
  `gap = min(beforeTw, room − lineTw − reserve)`, reserve taken from the measured table (≥178 tw on
  `script`, and the cleared doses on the other two), **not** a global constant.
* **Its falsification, and the honest risk.** The full-corpus blast radius of this construct has
  **never been measured** — only the three targets were scored. Its nearest measured relative
  (`autoSlack` guard `>0`, single-page scope) changed 20 of 244 and made **8 worse** (302_radiology
  0.00→6.08, 330 7.08→10.83, 374_org_chart 5.47→15.16, …), and `regress.py` refused it. So this arm
  must be accepted only on: (a) the three Google clears reproducing at the engine's own dose, and
  (b) `regress.py --check` PASS on all 244. If the corpus leg refuses it the way autoslack's did, the
  construct is wrong for this corpus and the fallback is below.
* **Ceiling, stated plainly.** It cannot touch the other three — `330` and `itr` overflow through a row
  set (no gap to clamp) and `eq-matrix-05` through 35 carrier line boxes worth 531 pt. So the best
  case is **Google refusals 9 → 6**, not 3.
* **Fallback if the clamp fails its corpus leg:** the three construct fixes on `300`
  (`AUTO-SLACK-ARM-CLEARS-TWO-…-16DEC-fixer.md` §4b–§4c) — the table-to-table gap 37 pt too large in
  **both** renderers, two space-only paragraphs that emit a line in Google and none in LibreOffice
  (22 pt), the UHID cell wrap (10.4 pt). Measured together on the byte: `300` **2 → 1**, signature
  −5.5 pt. It clears **one** of the six, but it moves no page, so it is the only shape measured to
  clear a refusal with no pixel cost.

---

## 6. Not verified here (and why)

* The engine's judged heights above are the findings' printed `FLOW`/`AUTOPAGE` lines, not a
  conversion I ran — the constraint was read-only, and a build is a write to the tree.
* Full-corpus cost of the recommended clamp: **not recorded** anywhere. Only the three targets were
  scored on share@5.
* LibreOffice leg of the three-construct `300` arm: **not recorded** (§4c measures Google only).
* Where `eq-matrix-05`'s ~650 pt sits: **not located** by any finding; its rewrite is abandoned.
* The 12/12/13 vs 14/14/19 Google page count for the three multi-sheet forms — **UNVERIFIED** in the
  repo, and not in this audit's scope.
* Whether the store's `extra_pages` counts (words/chars/drawings/images) are computed on the same
  export the findings measured: the store records the counts, the findings describe the drawn content,
  and both agree on all six — but no file states they are the same export.
