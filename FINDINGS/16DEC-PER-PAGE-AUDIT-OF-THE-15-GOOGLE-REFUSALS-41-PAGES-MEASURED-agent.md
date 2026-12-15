# CORRECTION, 16 DEC, same run

**The closing ranking in this file is wrong and the rest of it stands.** Its headline - that
`401_trifold_brochure` p1 is over the paper by 1 twip, the only page of the 41 that is over -
is a LibreOffice rendering artefact, not a document overhang. Measured with
`-Dp2w.debugAnchorBottom=1`: the lowest anchored box bottom on that page is **545.40 pt** on a
595.28 pt sheet. Nothing overhangs. The 595.35 pt ink is LO's stroke on a band drawn to the
page edge. The page table and the six named mechanisms below reproduce and should be used; the
`401`-is-cheapest conclusion should not. See
`FINDINGS/16DEC-THE-SPACER-SPLIT-IS-LOAD-BEARING-AND-THE-LEDGER-IS-INERT-relay.md`, ARM 3.

# CORRECTION, 15 DEC — GOOGLE'S INK IS MEASURABLE FROM THIS POD, AND THIS FILE'S CENTRAL CAVEAT IS WRONG

This file's "UNVERIFIED, and it matters" section says "**Google's own ink is not measurable from
this pod**", and every page-count arm since 10 Dec has been chosen from a model compared against
LibreOffice because of it. `gpage.py` exports the Google-rendered PDF and leaves it on disk at
`/scratch/work/gpage-<suffix>-<stem>.pdf`; that file is Google's layout - page count, per-page ink,
line positions. Measured for all 13 refusals on engine `877bcc93804498a0`:
`FINDINGS/15DEC-GOOGLES-OWN-INK-MEASURED-ALL-13-REFUSALS-15DEC-relay.md`, and the instrument is
`tools/p2w-bench/gink.py`. The page table and the six mechanisms below stand as arithmetic off the
model and the LibreOffice ink; the caveat that made them unverifiable does not.

---

# PER-PAGE AUDIT OF THE 15 GOOGLE PAGE-COUNT REFUSALS — height model vs renderer, in twips

Read-only audit. Nothing outside `FINDINGS/` was touched; nothing committed or pushed. **Engine** `81739de0e0a6b27d4833d6a71e67c9bc969b6806` (14 Dec 23:18), built with
`tools/p2w-bench/pod-prep.sh`. **Corpus** via `tools/p2w-bench/corpus-fetch.sh` — `corpus: 244 PDFs, 244
scored in RANKING.csv, 0 missing`. **Renderer** LibreOffice 7.4.7.2. **Measurement** PyMuPDF 2.2 (MuPDF 1.28.6).

## What was actually run, and what each column means

1. All 15 refused documents converted with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` via `ConvertOne`; every
   `BUDGET`/`AUTOSCOPE`/`FOOTERGAP`/`CELLGAP`/`AUTOPAGE`/`SHAVE`/`EVENSHAVE`/`FLOW` line captured (15 logs,
   41 model pages).
2. Every `.docx` rendered by LibreOffice; for **every page** PyMuPDF measured (a) the lowest ink `y` over
   text blocks, drawings **and** images, (b) the page height. Drawings covering > 90 % of the page are
   excluded (the engine paints a full-page background rect at `0,0,595.3,842.0` on the 041122 form, which
   would otherwise pin "ink" to the paper edge on all 10 sheets), as are near-white fills with no stroke.
3. The same measurement on the **source** PDF of each document, page for page.

Columns, in order:

- **written+extra** — the `BUDGET` line's `written` + `extra`: Σ of the `w:before`+`w:line` written for that
  page, plus `googleExtraTw`, the height the engine predicts Google adds because it has no `w:lineRule="exact"`.
- **rewrite landed at** — the `writtenTw` printed on the page's `FLOW` line, i.e. where the per-page auto
  rewrite (and the shave that follows it) left the page. `-` = no rewrite fired.
- **model slack** — `budget − model height`, where **model height** = the rewrite-landed figure when the page
  was rewritten (the rewrite zeroes `googleExtraTw` at :2391: the auto construct is laid at its declared
  height by Google too), else `written + extra`. Negative = the model's own claim is already past the paper.
- **LO ink bottom / LO page height / LO slack** — measured on the LibreOffice render; slack = height − ink.
- **source ink bottom** — the same measurement on the source PDF's own page.
- **disagreement** — `LO ink bottom − model height / 20`. **Positive = the renderer draws ink below where
  the model says the page ends (the model under-charges). Negative = the model claims height the renderer
  never uses (over-charge).** `FLAG` marks |disagreement| > 14 pt (one line box).

**UNVERIFIED, and it matters.** Google's own ink is not measurable from this pod. Every Δ that comes from
the `extra` term or from a table-growth charge is a claim about Google that LibreOffice cannot corroborate
— LO honours `w:lineRule="exact"` and lays rows at their declared height, which is why those terms exist.
Such rows read "the model claims N pt that the only renderer here does not spend", not "the model is wrong
by N pt". Δ is a defect only where the page is in the `exact` construct and its ink is flow ink.

## Page counts: source, model, and the renderer that is available

| document | source pages | model pages (`FLOW` lines) | LO pages | LO reproduces the refusal? |
|---|---|---|---|---|
| 041122-Account_Opening_Form | 9 | 9 | **10** | yes (+1) |
| 300_prescription_rx | 1 | 1 | 1 | no |
| 330_cad_drawing_sheet | 1 | 1 | 1 | no |
| 363_warranty_card | 1 | 1 | 1 | no |
| 401_trifold_brochure | 1 | 1 | 1 | no |
| 59_landscape_mixed_portrait | 2 | 2 | 2 | no |
| Account_Opening_Form_Fillable_filled | 9 | 9 | **10** | yes (+1) |
| Prakashan_Print_Fidelity_Handbook | 10 | 10 | 10 | no |
| bus-timetable-station-left-times-right | 1 | 1 | 1 | no |
| eq-matrix-05 | 1 | 1 | 1 | no |
| itr-computation-with-slab-table | 1 | 1 | 1 | no |
| newspaper-2col-fullwidth-headline | 1 | 1 | **2** | yes (+1) |
| price-list-2col-dense-right-aligned | 1 | 1 | 1 | no |
| price-list-right-aligned-amounts | 1 | 1 | 1 | no |
| script-devanagari-heavy-08 | 1 | 1 | 1 | no |

The 41 model pages are aligned to LO sheets by content: on 041122 and Fillable model page 7 splits (its
second half carries `Verification I, …` and the tail `column 21 is duly filled. 7`, which closes source
page 7), so LO sheets 7+8 = model page 7, sheet 9 = model 8, sheet 10 = model 9. On newspaper both LO
sheets = the single model page.

## THE TABLE — every page of every refused document

| page | written+extra (tw) | rewrite landed at (tw) | model slack (tw) | LO ink bottom (pt) | LO page height (pt) | LO slack (pt) | source ink bottom (pt) | disagreement (pt) | flag |
|---|---|---|---|---|---|---|---|---|---|
| 041122-Account_Opening_Form p1 | 22667 | 16436 | +400 | 816.30 | 841.89 | 25.59 | 843.44 | **-5.50** |  |
| 041122-Account_Opening_Form p2 | 20649 | 16436 | +400 | 817.55 | 841.89 | 24.34 | 843.44 | **-4.25** |  |
| 041122-Account_Opening_Form p3 | 6995 | - | +9841 | 839.10 | 841.89 | 2.79 | 843.44 | **+489.35** | FLAG |
| 041122-Account_Opening_Form p4 | 21152 | 16436 | +400 | 818.50 | 841.89 | 23.39 | 843.44 | **-3.30** |  |
| 041122-Account_Opening_Form p5 | 23917 | 18510 | -1674 | 825.30 | 841.89 | 16.59 | 843.44 | **-100.20** | FLAG |
| 041122-Account_Opening_Form p6 | 22720 | 18240 | -1399 | 744.80 | 841.89 | 97.09 | 843.44 | **-167.20** | FLAG |
| 041122-Account_Opening_Form p7 | 16922 | 16730 | -81 | 800.35 | 841.89 | 41.54 | 843.44 | **-45.75** | FLAG |
| 041122-Account_Opening_Form p8 | 16883 | 16644 | +197 | 800.40 | 841.89 | 41.49 | 843.44 | **-31.80** | FLAG |
| 041122-Account_Opening_Form p9 | 12471 | - | +4370 | 839.10 | 841.89 | 2.79 | 843.44 | **+215.55** | FLAG |
| 300_prescription_rx p1 | 18753 | 16664 | +172 | 838.20 | 841.89 | 3.69 | 802.45 | **+5.00** |  |
| 330_cad_drawing_sheet p1 | 12105 | 11746 | +158 | 582.40 | 595.30 | 12.90 | 582.60 | **-4.90** |  |
| 363_warranty_card p1 | 18666 | 16465 | +371 | 785.30 | 841.89 | 56.59 | 785.45 | **-37.95** | FLAG |
| 401_trifold_brochure p1 | 8307 | - | +3597 | 595.35 | 595.30 | -0.05 | 595.28 | **+180.00** | FLAG |
| 59_landscape_mixed_portrait p1 | 19419 | 16313 | +523 | 806.90 | 841.89 | 34.99 | 807.62 | **-8.75** |  |
| 59_landscape_mixed_portrait p2 | 12596 | 11310 | +594 | 557.40 | 595.30 | 37.90 | 561.00 | **-8.10** |  |
| Account_Opening_Form_Fillable_filled p1 | 22696 | 16436 | +400 | 816.30 | 841.89 | 25.59 | 843.44 | **-5.50** |  |
| Account_Opening_Form_Fillable_filled p2 | 20649 | 16436 | +400 | 817.55 | 841.89 | 24.34 | 843.44 | **-4.25** |  |
| Account_Opening_Form_Fillable_filled p3 | 6995 | - | +9841 | 839.10 | 841.89 | 2.79 | 843.44 | **+489.35** | FLAG |
| Account_Opening_Form_Fillable_filled p4 | 21152 | 16436 | +400 | 818.50 | 841.89 | 23.39 | 843.44 | **-3.30** |  |
| Account_Opening_Form_Fillable_filled p5 | 23917 | 18510 | -1674 | 825.30 | 841.89 | 16.59 | 843.44 | **-100.20** | FLAG |
| Account_Opening_Form_Fillable_filled p6 | 22720 | 18240 | -1399 | 744.80 | 841.89 | 97.09 | 843.44 | **-167.20** | FLAG |
| Account_Opening_Form_Fillable_filled p7 | 16922 | 16730 | -81 | 800.35 | 841.89 | 41.54 | 843.44 | **-45.75** | FLAG |
| Account_Opening_Form_Fillable_filled p8 | 16883 | 16644 | +197 | 800.40 | 841.89 | 41.49 | 843.44 | **-31.80** | FLAG |
| Account_Opening_Form_Fillable_filled p9 | 12471 | - | +4370 | 839.10 | 841.89 | 2.79 | 843.44 | **+215.55** | FLAG |
| Prakashan_Print_Fidelity_Handbook p1 | 11279 | - | +5557 | 759.00 | 841.89 | 82.89 | 760.18 | **+195.05** | FLAG |
| Prakashan_Print_Fidelity_Handbook p2 | 5315 | - | +11521 | 827.40 | 841.89 | 14.49 | 841.89 | **+561.65** | FLAG |
| Prakashan_Print_Fidelity_Handbook p3 | 6516 | - | +10320 | 827.40 | 841.89 | 14.49 | 841.89 | **+501.60** | FLAG |
| Prakashan_Print_Fidelity_Handbook p4 | 8829 | - | +8007 | 827.40 | 841.89 | 14.49 | 841.89 | **+385.95** | FLAG |
| Prakashan_Print_Fidelity_Handbook p5 | 16738 | 14998 | +1838 | 827.40 | 841.89 | 14.49 | 841.89 | **+77.50** | FLAG |
| Prakashan_Print_Fidelity_Handbook p6 | 3883 | - | +12953 | 827.40 | 841.89 | 14.49 | 841.89 | **+633.25** | FLAG |
| Prakashan_Print_Fidelity_Handbook p7 | 22488 | 16436 | +400 | 811.60 | 841.89 | 30.29 | 841.89 | **-10.20** |  |
| Prakashan_Print_Fidelity_Handbook p8 | 18246 | 14981 | +1855 | 790.30 | 841.89 | 51.59 | 841.89 | **+41.25** | FLAG |
| Prakashan_Print_Fidelity_Handbook p9 | 26829 | 16436 | +400 | 655.90 | 841.89 | 185.99 | 841.89 | **-165.90** | FLAG |
| Prakashan_Print_Fidelity_Handbook p10 | 16628 | 15283 | +1553 | 827.40 | 841.89 | 14.49 | 841.89 | **+63.25** | FLAG |
| bus-timetable-station-left-times-right p1 | 17458 | 13935 | +2901 | 686.80 | 841.89 | 155.09 | 809.44 | **-9.95** |  |
| eq-matrix-05 p1 | 13007 | - | +3829 | 496.60 | 841.89 | 345.29 | 496.81 | **-153.75** | FLAG |
| itr-computation-with-slab-table p1 | 17639 | 16436 | +400 | 806.10 | 841.89 | 35.79 | 842.21 | **-15.70** | FLAG |
| newspaper-2col-fullwidth-headline p1 | 29252 | 16674 | +162 | 819.80 | 841.89 | 22.09 | 821.11 | **-13.90** |  |
| price-list-2col-dense-right-aligned p1 | 17148 | 15231 | +1605 | 796.80 | 841.89 | 45.09 | 812.23 | **+35.25** | FLAG |
| price-list-right-aligned-amounts p1 | 17133 | 16187 | +649 | 804.70 | 841.89 | 37.19 | 803.77 | **-4.65** |  |
| script-devanagari-heavy-08 p1 | 15508 | - | +1328 | 642.40 | 841.89 | 199.49 | 641.60 | **-133.00** | FLAG |
`FLAG` = \|disagreement\| > 14 pt (one line box). Δ is the first sheet's ink only on the three split
pages (041122 p7, Fillable p7, newspaper p1); the real shortfall on those is quantified in §3, M5/M6.

## 3. The mechanism, named from the emitter that produced the page's height

Every number below is from a log line, a `document.xml` count, or a PyMuPDF measurement in this run.
Line numbers are `DocxWriter.java` at `81739de0`.

### M1 — the carrier paragraph is charged ONE TWIP; the box it carries is charged nothing (under-charge)

Emitter: the page body writes each page-positioned shape as a bare run appended to the last paragraph,
"and one twip each and are not part of the flow" (:522, :2100; the shape/anchor path at :3062-3080, and
`anchorBox` reached from `flowFromBox` :6373-6405). In the `exact` construct a page whose text is written
as anchored text boxes therefore declares 1 twip per carrier and nothing for the line.

| page | Δ pt | arithmetic (twips) |
|---|---|---|
| 041122 p3 = Fillable p3 | +489.35 | written 6,363 = 318.15 pt; 419 `<wp:anchor>`, 157 one-twip carriers; body text 33.5→824.8 pt, folio "3" 838.1→839.1. Uncharged body = 824.8−318.15 = 506.65 pt = **10,133 tw**; folio 14.3 pt = 286 tw. 10,133+286 = 10,419 tw = 520.95 pt ≈ Δ. |
| 041122 p9 = Fillable p9 | +215.55 | written 12,392 = 619.60 pt, extra 79 = 3.95; 680 anchors, 193 carriers; body →793.7, folio "9" 838.1→839.1. 793.7−623.55 = 170.15 pt = **3,403 tw** + folio 45.4 pt = 908 tw → 4,311 tw = 215.55 pt = Δ. |
| Prakashan p1 | +195.05 | written 8,500 = 425.00, extra 2,779 = 138.95; 56 anchors, 35 carriers; body →759.0, no footer. 759.0−563.95 = 195.05 pt = **3,901 tw** = Δ exactly. |
| Prakashan p2 | +561.65 | written 4,395 = 219.75 (+920 = 46.00); 123 anchors, 116 carriers; body →777.9, running footer 820.4→827.4. 777.9−265.75 = 512.15 pt = **10,243 tw** + footer 42.5 pt = 850 tw → 11,093 tw = 554.65 pt, 7 pt short of Δ. |
| Prakashan p3 | +501.60 | written 4,068 = 203.40 (+2,448 = 122.40); 97 anchors, 80 carriers; body →742.9. 742.9−325.80 = 417.10 pt = **8,342 tw** + footer 77.5 pt = 1,550 tw → 494.6 pt, 7 pt short of Δ. |
| Prakashan p4 | +385.95 | written 7,622 = 381.10 (+1,207 = 60.35); 37 anchors, 24 carriers; body →772.0. 772.0−441.45 = 330.55 pt = **6,611 tw** + footer 48.4 pt → 378.95 pt, 7 pt short. |
| Prakashan p6 | +633.25 | written 2,676 = 133.80 (+1,207 = 60.35); 81 anchors, 68 carriers; body →776.2. 776.2−194.15 = 582.05 pt = **11,641 tw** + footer 44.2 pt → 626.25 pt, 7 pt short. |
| Prakashan p10 | +63.25 | rewritten, landed 15,283 = 764.15; 41 anchors, 37 carriers; body →790.7, footer 820.4→827.4. 790.7−764.15 = 26.55 pt = 531 tw body + 36.7 pt = 734 tw footer = 63.25 pt = Δ. |
| Prakashan p8 | +41.25 | rewritten (EVENSHAVE paid=995), landed 14,981 = 749.05; 9 anchors, 1 carrier; footer block 779.3→790.3 sits 0.7 pt from the last body line. Δ = 790.3−749.05. |
| 401_trifold_brochure p1 | +180.00 | written 6,233 = 311.65 (+2,074 = 103.70); 26 anchors, 6 carriers; text →545.0, a drawn band reaches 595.35 (source 595.28). Uncharged text 545.0−415.35 = 129.65 pt = **2,593 tw** + band 50.35 pt = 1,007 tw = 180.00 pt = Δ. The model claims 3,597 tw of slack on a page whose ink is 0.05 pt off the paper. |
| price-list-2col p1 | +35.25 | rewritten, landed 15,231 = 761.55; 85 anchors, 0 one-twip carriers; last text 755.6, a drawn rule at 796.80 (source 812.23). Δ = 796.80−761.55, all of it the drawn rule: the text is 6.05 pt ABOVE the model's claim. |

### M2 — the same carrier charged a flat 240-twip box (over-charge)

Emitter: `spacing()` auto branch, :292-317. `boxTw = round(1.15·size·20)`, `b = before+line−box`, and
`lineOut = 240` whenever `b ≥ 0` — so each carrier is charged `before+line+(240 − round(23·size))`, while
the reader lays `1.15·size`. On a form page the carriers hold a shape, not text, so the reader draws
nothing where the model charges a line box.

| page | Δ pt | arithmetic (twips) |
|---|---|---|
| 041122 p6 = Fillable p6 | −167.20 | 76 auto carriers; Σ(`w:before`+`w:line`) over those 76 paragraphs = **18,240** — parsed out of `document.xml`, and identical to the landed figure, so the identity `landed = Σ(before+line)` is verified on this page. The page's own flow = 14,190 tw, so the auto construct inflated the declared height by 18,240−14,190 = **4,050 tw = 202.5 pt** (53 tw per carrier ⇒ a mean size of (240−53)/23 = 8.1 pt). LO's text ends at 102.5 pt and the lowest ink (a drawn field box) at 744.80; Δ = 744.80−912.00. |
| 041122 p5 = Fillable p5 | −100.20 | 91 auto carriers; Σ(before+line) = **18,510** = landed; flow 16,182 ⇒ inflation **2,328 tw = 116.4 pt** (25.6 tw per carrier ⇒ 9.3 pt); Δ = 825.30−925.50. |

### M3 — `googleLineExcessTw` claims Google height no renderer here spends (Google-only, UNVERIFIED)

Emitter: :5824, `round((1.18·size − min(0.069·size, 0.6485))·20)` per flowed line, added at :5516 and
:6447 whenever `!ctx.autoPage`. It is charged on pages whose bytes LibreOffice renders exactly.

| page | Δ pt | arithmetic (twips) |
|---|---|---|
| eq-matrix-05 p1 | −153.75 | 169 exact paragraphs; extra 4,560 = **228.00 pt**; Hm 13,007 = 650.35 pt; LO ink 496.60 vs source 496.81 — the docx is faithful to 0.21 pt. The rewrite fired and was ABANDONED (:2417) on `auto 8,324 ≤ written 8,447`. Δ = 496.60−650.35, i.e. the whole of it is the extra term minus 74.25 pt. |
| script-devanagari-heavy-08 p1 | −133.00 | 33 exact paragraphs; extra 2,717 = **135.85 pt**; Hm 15,508 = 775.40; ink 642.40, source 641.60 (0.80 pt). No `AUTOPAGE` at all: 15,508 < 16,836, so the page test never fired. Δ = extra − 2.85 pt. |
| itr-computation-with-slab-table p1 | −15.70 | landed 16,436 = 821.80; ink 806.10, source 842.21; cellGrow 6,619 (330.95 pt), pinned 1,657. Only 15.70 pt of the 330.95 materialised as over-charge — the rest was paid out of gaps. |

### M4 — table cell growth is charged into `w:before` gaps the renderer does not need

Emitter: `shaveTableGaps` / the spacer path at :8230-8295, `SPACER_SPEND_FRAC = 0.70` (:160), guarded by
`slackTw = budget − round(pageInkBottomPt·20) − spacerSplitTw − 15·pageRuledRows`.

| page | Δ pt | arithmetic (twips) |
|---|---|---|
| Prakashan p9 | −165.90 | landed 16,436 = 821.80; ink 655.90 (footer 644.9→655.9); `CELLGAP grow=6801 paid=0`, pinned 0, `SHAVE over=592 left=0`. LO lays the rows at their declared `hRule` height, so 3,318 tw of charged growth never appears. |
| 041122 p8 = Fillable p8 | −31.80 | landed 16,644 = 832.20; body →791.7, folio "8" 799.4→800.4; cellGrow 3,950, pinned 1,287; 152 one-twip carriers. Δ = 800.40−832.20 = 636 tw. |
| 363_warranty_card p1 | −37.95 | landed 16,465 = 823.25; ink 785.30 = source 785.45 (0.15 pt); cellGrow 1,035 (51.75 pt), pinned 927, 18 auto carriers (flat-240 excess 1,239 tw). Δ = 759 tw, of which 1,035 is cellGrow and 1,239 is M2 — the two overlap, so the split is UNVERIFIED; the page is over-charged by 759 tw either way. |

### M5 — on the one page that splits, the shave leaves 111 tw of margin and the page needs 3,358

| page | measurement |
|---|---|
| 041122 p7 = Fillable p7 | written 16,922 > budget 16,841 by **81 tw**; `extra = 0`, so no `AUTOPAGE` could fire (it is the only one of the 41 pages with no Google-growth term). `SHAVE over=177 left=0` → written 16,730 (**111 tw under the sheet**), flow 16,842 (**1 tw over**). LO answered two sheets. The spilled content occupies sheet 8 from y = 0.3 to 290.3 (folio "7" at 315.6), so the page's real content = 723.7 pt (sheet 7, 23.4→747.1) + 290.3 pt = **1,014.0 pt against a claim of 846.10 pt** ⇒ under-charge **167.9 pt = 3,358 tw**, and the 111-tw margin is 3,247 tw short of what the page needed. |

### M6 — a paragraph whose text wraps is charged one pitch (the newspaper)

| page | measurement |
|---|---|
| newspaper-2col-fullwidth-headline p1 | Hm 16,674 = **833.70 pt**; LO 2 sheets, ink 819.80 on each, total drawn **1,374.9 pt** (sheet 1 35.1→819.8 = 784.7; sheet 2 229.6→819.8 = 590.2) ⇒ under-charge **541.2 pt = 10,824 tw**. Sheet 2 carries 9 text blocks of 5–7 lines, each 83.4 pt tall (229.6→313.0, 321.4→404.8, …), and `document.xml` writes that body paragraph as `w:before="0" w:line="1" w:lineRule="exact"` — **1 twip declared for 83.4 pt drawn**, 9 blocks = 750.6 pt of ink. The engine's own line count is legible in `extra`: 12,863 tw / 232 tw per 10.4 pt line = 55 lines declared; LO drew 64 (11 + 53). |

### Pages that are faithful and should not be touched

LO ink vs source ink, page for page: 330_cad 582.40/582.60; 59_landscape 806.90/807.62 and 557.40/561.00;
price-list-right 804.70/803.77; 363_warranty 785.30/785.45. Two exceptions: **300_prescription_rx** is the
only page of the 15 where LO draws ink **past** the source's own bottom (838.20 vs 802.45, +35.75 pt) on a
page the model calls 172 tw short of fitting; **bus-timetable** ends **122.64 pt above** its source's ink
(686.80 vs 809.44), so its refusal is not a height overrun at all.

## 4. What none of these mechanisms is

Each of the following is refuted by measurement and is **not** what M1–M6 describe:

- **Not the auto line box at 1.45.** `AUTO_LINE_EM` is 1.15 (:260) and the box written is `round(23·size)`
  twips (:292); the 240 in M2 is `lineOut`, a different quantity.
- **Not autoflow, not pitch-in-line.** `LINE_MODE` is 0 (:252-256, no `-Dp2w.lineMode`), so `autoFlowLines()`
  is false and `w:lineRule="exact"` is used everywhere except the pages the per-page rewrite converts
  (1,103 exact / 349 auto on 041122); `p2w.pitchinline` is unset (:275).
- **Not `w:trHeight` exact.** M4 charges into `w:before`/`w:line` gaps (:8230-8290), never into a row height.
- **Not the floored box declared exact.** The floor at :310-315 fires only when `b < 0`; on the M2 carriers
  `b ≥ 0` (that is why `lineOut` stays 240), and M1/M5 pages are in the exact branch, which has no floor.
- **Not the judged-height abandon test.** It ran on one page of the 41 (eq-matrix, M3) and touches nothing
  else; on M6 it could not fire (`auto 16,674 > exact 16,389`).
- **Not reducing the spacer split.** `SPACER_SPEND_FRAC` is 0.70 (:160) in every number here; M4 measures
  what the 0.70 spend costs, not a proposal to change it.

## 5. Ranked: the page closest to fitting in each document, and the number that says so

Ranked by the **measured** headroom — the LO slack of the document's tightest page, in twips. Only
LibreOffice is measurable in this pod, so this is a ranking by the only renderer that can be measured;
Google's ink is UNVERIFIED. Negative = the page is **over** the sheet.

| rank | document | tightest page | LO slack (pt) | LO slack (tw) | model slack (tw) on that page |
|---|---|---|---|---|---|
| 1 | 401_trifold_brochure | p1 | −0.05 | **−1** | +3,597 |
| 2 | 041122-Account_Opening_Form | p3 (p9 also 2.79) | 2.79 | 56 | +9,841 |
| 2= | Account_Opening_Form_Fillable_filled | p3 | 2.79 | 56 | +9,841 |
| 4 | 300_prescription_rx | p1 | 3.69 | 74 | +172 |
| 5 | 330_cad_drawing_sheet | p1 | 12.90 | 258 | +158 |
| 6 | Prakashan_Print_Fidelity_Handbook | p2/p3/p4/p6/p10 | 14.49 | 290 | +1,553 … +12,953 |
| 7 | newspaper-2col-fullwidth-headline | p1 | 22.09 | 442 | +162 |
| 8 | 59_landscape_mixed_portrait | p1 | 34.99 | 700 | +523 |
| 9 | itr-computation-with-slab-table | p1 | 35.79 | 716 | +400 |
| 10 | price-list-right-aligned-amounts | p1 | 37.19 | 744 | +649 |
| 11 | price-list-2col-dense-right-aligned | p1 | 45.09 | 902 | +1,605 |
| 12 | 363_warranty_card | p1 | 56.59 | 1,132 | +371 |
| 13 | bus-timetable-station-left-times-right | p1 | 155.09 | 3,102 | +2,901 |
| 14 | script-devanagari-heavy-08 | p1 | 199.49 | 3,990 | +1,328 |
| 15 | eq-matrix-05 | p1 | 345.29 | 6,906 | +3,829 |

- **Only one page in the 41 is over the paper, and it is over by 1 twip**: 401_trifold_brochure p1, whose
  ink bottom is 595.35 pt on a 595.30 pt sheet (source 595.28). It is the cheapest document to clear in
  the only sense this pod can measure — and the reason it is over is M1: 6,233 tw of declared flow on a
  page whose text reaches 545.0 pt and whose drawn band reaches the paper's edge, i.e. 3,600 tw the model
  never charges, on a page the model calls 3,597 tw short of fitting.
- **The next three are 56, 74 and 258 tw from the edge** (041122 p3, 300_prescription p1, 330_cad p1), all
  refused by Google while LO puts them on the source page count, with model slack of +9,841, +172 and
  +158 tw: the model and the renderer do not disagree about the paper, only about what is on it.
- **041122 and Fillable are the same 9 pages of bytes** (identical `FLOW` lines p2–p9; only p1 differs,
  22,696 vs 22,667 tw); both split on model page 7, whose shave leaves 111 tw and which needs 3,358 (M5).
- **newspaper-2col is the most expensive page in the set** by measured shortfall (10,824 tw, M6) yet ranks
  7th of 15 by LO slack (442 tw) — the two rankings disagree because its slack is measured from the
  *second* sheet's ink, which is exactly where the model has stopped counting.

**Not in this audit:** Google's ink per page — UNVERIFIED, no Google render exists in this run. Every Δ
attributed to M3/M4, and every Google-side consequence of M1/M2/M6, is a claim about a renderer that was
not measured here; only the LO column is a measurement of a renderer.
