# PAGE-COUNT ARMS ON THE 15 GOOGLE REFUSALS — TRIED vs UNTRIED

**16 Dec 2026 · read-only analysis · `git clone --depth 1 github.com/kavopdf/app` · engine in tree
`ee5a5b45773ee07f` · no engine file modified, nothing committed, this file is the only artefact.**

Provenance of the state below — read from the tools in this clone, not from prose:

```
gverify.py --report : 244 verified | 13 pass every check offered | 216 fail at least one | 15 refused (page count)
                      on the engine in the tree (ee5a5b45773ee07f): google 244 of 244, libreoffice 244 of 244
                      refused (page count), both gates: google 15 of 244, libreoffice 6 of 244
gverify.py --matrix : LibreOffice 68 of 229 pass every check | Google Docs 13 of 229
                      measured on ee5a5b45773ee07f / tree now ee5a5b45773ee07f / 229 of 229 pairs both legs
```

Corpus of findings actually present: **547 files under `FINDINGS/`, 965 under
`tools/p2w-bench/FINDINGS/`** (1,267 `.md`/`.txt`). The brief's "767 files" is stale; both
directories are live and findings are split across them, so a grep of one half misses arms.
78 files match the brief's name filter in `FINDINGS/` alone; ~140 were read or grepped in full for
this document, plus `OWNERSHIP.md`, `FIXER-BRIEF.md`, `ATTEMPTS.json` and the engine.

Line numbers below were **read out of this clone**, not copied from a finding. The tree's own audit
records the drift: past findings cite `AUTOSLACK` `:2451` (correct), but `roomTw` `:8253` (tree
`:8237`), `p.pinned = true` `:5212` (tree `:5196`), `pageFits` `:5637` (tree `:5607`),
`cell.split` `:9591/9595` (tree `:9565/9569`).

---

## (a) Every arm found in FINDINGS/, 25 Nov – now

`G` = Google page-count refusals, `LO` = LibreOffice page-count refusals; both are corpus totals
**at the time of that arm**, and the baseline moves (57 → 23 → 20 → 16 → 15), so a row is only
comparable to its own column. "docs" = documents the arm was measured on. "pixel" = the LibreOffice
`share@5` leg. Where a number is not in the finding it says *not stated*.

| # | arm | engine change (site) | docs | G before→after | LO before→after | pixel-leg cost | status | proving finding |
|--:|:--|:--|--:|:--|:--|:--|:--|:--|
| 1 | `lineRule=auto`, flow+cells, document-wide | `LINE_MODE` `:252-268` | 23 refusals rendered + 185 bodies | 20 → 10 cleared, 3 worse | 300 gains a refusal (1→2) | 4 of 6 sampled worse: 300 4.76→6.54, eq-matrix 23.87→32.62, mobile-bill 29.56→44.44, table-with-no-header-row 0.72→1.13 (a clean doc) | reverted | `AUTO-LINE-BOX-CLEARS-10-OF-23-…-12DEC`; `CELLWRAP-INERT-…-14DEC` §2 |
| 2 | `lineRule=autoflow` (flow only) | `LINE_MODE` | 244 | no clearance recorded | — | **41 of 243 worse** on the LO table | reverted | `THE-FLOW-ONLY-AUTO-BOX-COSTS-41-DOCUMENTS-…-14DEC` |
| 3 | pitch-in-line, document-wide | `p2w.pitchinline` `:283` | 4 | 3 of 3 text-flow docs recovered | — | LO baseline moved 70.3 pt on the last line | reverted | `09DEC-PITCH-IN-LINE-SCOPED-STILL-PAYS-THE-PIXEL-LEG` |
| 4 | pitch-in-line, scoped per page | same | 244 converted / 243 scored | same 3 recovered | 147 unchanged | **101 of 243 lost on the pixel leg** | reverted | same |
| 5 | one-sheet auto box (source = 1 page), flow+cells | `ONE_SHEET_AUTO` patch | 23 refusals | 10 cleared of 23 | 300 1→2 (new refusal) | script-dev share@5 1.69→93.21 | branch, not landed | `ONE-SHEET-AUTO-CLEARS-10-…-12DEC`; `THE-ONE-SHEET-AUTO-BOX-IS-NOT-FREE-…-12DEC` |
| 6 | one-sheet, flow only | same, `autoCellBoxes()` untouched | 19 LO / 12 Google | 1 of 12 cleared (script-dev) | 19 of 19 identical | **3 of 19 worse** (script-dev 0.90→87.53) | reverted | `13DEC-THE-AUTO-LINE-BOX-CLEARS-GOOGLE-AND-THE-PIXEL-MEASURE-FORBIDS-IT` |
| 7 | `autoEm` 1.45, corpus-wide | `AUTO_LINE_EM` `:260` | 185 | 2 fixed / **11 broken** | — | not stated | reverted | `AUTO-BOX-RAISE-TRADES-2-FOR-11-12DEC` |
| 8 | `autoEm` 1.28 / 1.30 | same | 185 | identical to 1.18 on the 3 regressions | — | — | reverted | same; `FIXER-BRIEF` 12 Dec block |
| 9 | `autoEm` 1.45 + guard pinned at its own constant | `GUARD_BOX_EM` (absent from tree) | 185 + 244 | **20 → 18** (363 2→1, 59 3→2), 0 broken | 7 → 6 (newspaper 2→1) | **197 of 243 deepened** (05 0.78→53.84, 11 2.81→75.03) | reverted | `GUARD-PINNED-1.45-CLEARS-2-GOOGLE-1-LO-13DEC`; `AUTO-BOX-1.45-FIXES-2-GOOGLE-AND-BREAKS-197-LO-13DEC` |
| 10 | `autoEm` = the measured face em (1.555 Devanagari, 1.20 Latin) | `p2w.autoEm` | 2 | 0 cleared | — | script-dev 87.53→**6.85**, eq-matrix 37.90→**39.65** — still a rise | reverted | `13DEC-…-PIXEL-MEASURE-FORBIDS-IT` addendum |
| 11 | per-face line excess in the **prediction**, per paragraph | `googleLineExcessTw(size,face)`, `dominantFace` (absent) | 13 single-page refusals | 0 cleared | — | none: `document.xml` identical on 13 of 13 | reverted | `THE-HEAD-CONTROL-…-14DEC` §6 |
| 12 | per-face em in the **auto construct** (1.15 → measured r) | `AUTO_LINE_EM` | 2 | 0 | — | see #10 | reverted | same |
| 13 | floored box declared `exact` (sampled) | `spacing()` `:313-318` | 6 of 15 + 6 LO | 1 cleared (newspaper) | **6 → 2** | not measured on the sample | reverted | `14DEC-FLOORED-BOX-DECLARED-EXACT-CLOSES-4-LO-AND-1-GOOGLE` |
| 14 | floored box declared `exact`, **all 244** | same | 244 | **15 → 31**; 17 newly refused, 1 cleared | 6 → 2 | not stated | reverted | `15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-…-ALL-244` |
| 15 | floor-**unit** arm (`exact` when the floored advance < 1 line) | same | 244 (68 bodies) | no clearance recorded | 6 → 3 (all three LO-only refusals clear) | **costs 15 documents** | reverted | `THE-FLOORED-LINE-IS-WRITTEN-IN-THE-WRONG-UNIT-…-14DEC` |
| 16 | `w:trHeight hRule="exact"` | row emitters `:9038`, `:3952` | 6-row probe, both renderers | — | — | LO **hard-clips** below the natural line (ink 18→6) | refuted (probe) | `LO-TRHEIGHT-EXACT-IS-A-HARD-CLIP-…-12DEC` |
| 17 | `atLeast` → `exact` as a byte patch | same | 1 + corpus | position-for-position identical | — | — | refuted | `18-displacement-DOMINANT-SUBCAUSE-27NOV` (R2) |
| 18 | `w:line` inside a cell, 9 values | cell emitter | 9-row probe | flat 12.4–12.5 pt at 0–300 tw | — | — | refuted (probe) | `GOOGLE-IGNORES-W-LINE-IN-A-CELL-…-12DEC` |
| 19 | cell row height, 5 faces × 5 sizes | `probe-cellbox.py` | 25 rows | Google and LO charge the **same** row height (±1 pt) | — | — | refuted (probe) | `GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC` |
| 20 | `AUTO-CELL-ON-REWRITE` (cells follow the page rewrite) | `autoCellOnRewrite` (absent) | 9 Google + 243 LO | **5 of 15 cleared**; 2 more lose a sheet | — | **7 LO docs worse** (price-list-right 2.08→15.46) | not landed; "do not re-measure" | `AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-…-14DEC-agent` |
| 21 | …narrowed by a pitch test | same | 244 | — | — | 122 → 121 bodies: no separation | refuted same slot | same, §"narrowing" |
| 22 | cells follow the page rewrite (13 Dec form, `cellGrow` zeroed) | — | 20 refusals | **0 cleared, 5 worse** (041122 14→19, Fillable 14→21, 59 3→4, newsletter 2→3, newspaper 2→3) | — | — | reverted | `THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC` §1 |
| 23 | pinned growth into the squeeze ladder's budget | `ladderBudgetTw` (3 lines) | 5 Google + 82 of 243 | **1 cleared** (price-list-right 2→1) | — | **17 rose, 12 of them not refused** (29_dot_leaders 0.00→43.80) | reverted | `THE-PINNED-GROWTH-IN-THE-LADDER-CLEARS-ONE-AND-COSTS-TWELVE-12DEC` |
| 24 | `autoSlack`, broad (every rewritten page) | `:2447-2475` | 244 (29 bodies) | 16 → 15 (newsletter only) | — | 300 0.35→4.76, 59 0.01→14.67, no page bought | refused on its own measurement | `THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC` §2 |
| 25 | `autoSlack` scoped to `googleExtraTw > budget` | `:2451` | 244 (1 body) | **16 → 15, newsletter 2→1** | 7 → 6 | share@5 90.37→6.31 (better) | **LANDED** (`c3cb849af`) | same, §3-4 |
| 26 | `autoSlack` gate fixed (slack vs boundary, not excess vs budget) | `:2451` | 244 (28 bodies) | 15 → 14 (59 only) | — | 24 clean docs' content moved up to 1,373 tw | not landed | `TWO-DEAD-GATES-IN-THE-PAGE-MODEL-…-14DEC` §1 |
| 27 | `autoSlackTw=4000` probe | `autoSlackAll`/`autoSlackTw` (absent) | 244 (50 bodies) | **2 cleared** (300 2→1, 59 3→2) | — | identical to 3 s.f. on both | probe only | `1531-IS-NOT-THE-BOUNDARY-…-14DEC` |
| 28 | even shave, ungated (`carriesRtlText` dropped) | `:2536` | 244 (26 bodies) | 16 → 15 (59) | — | 20 non-refused documents moved | reverted | `EVEN-SHAVE-SCOPED-BY-THE-DEBT-…-14DEC` |
| 29 | even shave, last-body-page scope | same | 244 (21 bodies) | — | — | removed 5 of 20, not 20 | reverted | same, §"second measurement" |
| 30 | even shave, scoped only on the excess | same | 1 (310_court_judgment) | 0 | — | **share@5 1.01→58.69** on a clean doc | refuted | `carriesRtlText` javadoc `:916-927` |
| 31 | even shave, RTL-scoped (the surviving form) | `:2536` + `carriesRtlText` `:928` | corpus | newsletter-class | — | none measured | **LANDED** | `RTL-EVEN-SHAVE-A-PAGE-PAYS-ITS-GOOGLE-EXCESS-12DEC` |
| 32 | `fitreserve` 700 / 1200 | `p2w.fitreserve` `:2651` | 244 (64 bodies) + 9 rendered | **0 of 9 cleared, 2 worse** (12→14) | 5 → 4 on the 64 | not stated | reverted | `THE-RESERVE-AND-THE-FOOT-BAND-…-13DEC` §2 |
| 33 | 400-tw reserve on **every** rewritten page | `:2663` gate | 244 (48 bodies) + 16 rendered | **0 of 16 cleared** | 4 → 3 (newsletter) | not stated | reverted | `RESERVE-ON-EVERY-REWRITTEN-PAGE-CLEARS-ZERO-…-14DEC` |
| 34 | foot band as a real `word/footer1.xml` part | `footPart()` `:2727` | 7 Google + 244 LO | **2 refusals closed on the patch** | no new | 11 "worse" were byte-identical | in tree (narrow) | `10DEC-THE-FOOTER-PART-CLOSES-THE-PAGE-COUNT-…` |
| 35 | foot band widened to a multi-line group | `footPart()` walk-back | 244 (71 bodies) + 9 | **0 of 9 cleared** | 5 → 3 | newsletter: table tail moved to sheet 2 | reverted | `THE-RESERVE-AND-THE-FOOT-BAND-…-13DEC` §3 |
| 36 | exact anchor-line term | `p2w.anchorLine` (absent) | 244 (10 bodies) | 0 cleared; 401 computes 248 tw of 5,671 slack | — | — | not landed (inert) | `ANCHOR-LINE-TERM-REFUTED-FOR-THE-15-…-14DEC` |
| 37 | body-gap arm / `shaveLastBodyGap` | `:2496-2510` | 15 | cannot fire on its own targets | — | — | refuted | `THE-NAMED-BODY-GAP-ARM-CANNOT-FIRE-…-13DEC` |
| 38 | `judgedSlackTw` + `cellUnpaidTw` (the named body-gap arm) | `:2496` | 244 | refuted **before any render** | — | — | reverted | `ATTEMPTS.json` `00_page_count` 14 Dec 07:16 |
| 39 | shave the gap that places the band, scoped to real growth | `shaveLastGap` call `:2308` | 27 bodies, 6 rendered | **4 cleared** (320, 341, 360, 390: 2→1) | — | **2 worse** (25_signature 1→2, 301_lab 1→2) | branch `fixer/page-count-band-gap-13dec` | `THE-STAGING-FOLDER-…-13DEC` §3 |
| 40 | column-band row clamped to its band | `columnPage()` `:3935-3952` | 244 | Google side **never rendered** | newspaper 2→1 | — | reverted; `google_safe` refused (Prakashan `w:before-after-pagebreak` 8→9) | `13DEC-COLUMN-BAND-CLAMP-FIXES-ONE-SPREADS-ONE-REFUSED` |
| 41 | flow-paragraph lead (`flowParagraph` charges nothing) | `:6706` (finding cites `:6571` — drift) | 20 refusals | refuted: no refused page carries one; 17 of 20 already over in the model | — | — | refuted | `FLOW-PARAGRAPH-IS-NOT-ON-ANY-REFUSED-PAGE-…-12DEC` |
| 42 | `cellWrapLines` wired into the row model | `cellWrapLines` `:5766` (no call site) | 244 | 0 of 15 reachable at gate 3.0 (0 bodies); 1 of 15 at gate 0.5 | — | — | refuted (inert) | `CELLWRAP-INERT-AND-THE-LINE-HEIGHT-IS-PER-FACE-14DEC` §1 |
| 43 | wrap charge `cellLinesIn` (row line count = max(breaks, wrapped)) | row model `:9565/:9569` | 244 (19 bodies) | **15 → 14** (59 3→2), 0 new refusals | 6 → 6 | **1 doc 2.05→22.62** (25_signature, a 135-twip gap shave) | reverted | `THE-WRAP-CHARGE-CLEARS-ONE-REFUSAL-AND-THE-GATE-REFUSES-IT-15DEC` |
| 44 | row height charging an `auto` line as twips (`autoLineUnitTw`) | `flowTwOf` `:4019` | 244 | 15 → 15 (Prakashan 19→13) | 6 → 6 | not stated | reverted | `THE-ROW-HEIGHT-CHARGED-AN-AUTO-LINE-AS-TWIPS-15DEC` |
| 45 | `clipToPaper` armed (the dead-gate audit's #1) | `PdfToWord.java:3558` | 1 (itr) | 0 — the glyphs are already dropped by `onPage` `:3495` | — | — | refuted by measurement | `THE-WRAP-CHARGE-…-15DEC` §1 |
| 46 | per-family `atLeast` lead, 5 constants | row emitter | 4 family representatives | no clearance | — | no constant passes the ink gate (gst-invoice) | reverted | `ATTEMPTS.json` 14 Dec 18:08; `THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-…-14DEC` |
| 47 | 1 pt `w:sz=2` size-carry correction | `:7814` region | 2 | 0 (LO goes 10 → 12 / 19) | worse | — | refuted | `THE-1PT-BODY-IS-A-SIZE-CARRY-…-13DEC` |
| 48 | empty paragraphs / empty rows deleted | static patch | 3 forms | 0 (LO stays at 10) | — | — | refuted | `THE-THREE-BIG-FORMS-…-14DEC` §3(b) |
| 49 | hard-page-break landing wrong (multi-sheet forms) | static | 2 | refuted: 8 breaks sit on source boundaries, 9 sections map 1:1 | — | — | refuted | same, §3(a) |
| 50 | anchored drawings as the carrier (inline them) | static | 2 | 2,653 inlined → 36 sheets; 18 full-sheet → 27; all stripped → 12→11 | — | — | refuted | same, §3(c); `THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC` |
| 51 | 401: 9 anchor constructs (trailing para, header, cell, 1×1 extent, `relativeFrom`, count bisection, carrier merge) | static + build | 1 | all 2 pages; 0 anchors → 1 page | — | — | refuted | `401-SHAPES-CAUSE-THE-BLANK-SHEET-…-14DEC` §9-10 |
| 52 | foot band as section footer on the 15 | `footPart` traced | 15 | 13 of 15 never reach the guard; newspaper fires and is refused anyway | — | — | refuted | `ANCHOR-LINE-TERM-REFUTED-…-14DEC` §1 |

**Counts: 52 distinct arms recorded. 50 of them were carried to a built engine, a converted corpus
or a renderer probe and have a number; the two that were not are #49 (a static geometry check of the
emitted `.docx`) and the `eq-matrix-05` shortfall in §(b), which its own finding marks as located by
nothing. Status: 2 landed (#25 `autoSlack` scoped, #31 even-shave RTL); 1 is in the tree from an
earlier landing (#34 `footPart`, narrow form); 1 sits on a branch (#39); the other 48 are reverted or
refuted.** `G` went 57 → 23 → 20 → 16 → **15** over the period, so the class has closed 42 documents
and is now stuck on a hard tail. **Untried: 8, listed in §(b′).**

---

## (b) Step 5 — each of the 15 Google refusals: what was tried, measured or only reasoned

Source/G numbers are the store's (`benchmarks/gverify/*.json`). The 14 Dec re-render column is
`THE-HEAD-CONTROL-…-14DEC` §0.1, which is **contradicted by the same-day floored-exact runs**
(12/12/13 vs 14/14/19 on byte-identical `document.xml`); both numbers are given and neither is
adopted here — UNVERIFIED which is right.

| document | src → G (store / re-render) | LO | arms tried on it | measured or reasoned | result |
|:--|:--|:--|:--|:--|:--|
| `041122-Account_Opening_Form` | 9 → 12 / **14** | 10 | hard breaks; empty paras/rows; anchors as carrier; footer; 1 pt carry; auto doc-wide; autoEm 1.18/1.28/1.30/1.45; even shave ×2; last-page scope; anchorLine; reserve; floored-exact; AUTO-CELL-ON-REWRITE | **all measured** (static patches, engine builds, 3 Drive renders) | nothing closes it; best is AUTO-CELL 9→11 and drawings-stripped 12→11 |
| `Account_Opening_Form_Fillable_filled` | 9 → 12 / **14** | 10 | the same twelve | measured | AUTO-CELL 9→11; floored-exact makes it **worse** (12→13) |
| `Prakashan_Print_Fidelity_Handbook` | 10 → 13 / **19** | 10 | auto doc-wide/autoflow; empty paras/rows; anchors (502); band row; footer (none in package); autoSlack; floored-exact; AUTO-CELL; pinShortParas; row-height unit | measured | floored-exact 19→13 (still refused, costs 17 G elsewhere); row-unit 19→13; AUTO-CELL 10→11 |
| `300_prescription_rx` | 1 → 2 | 1 | one-sheet auto and its v3–v6 tight-pitch-guard variants; even shave; floored-exact; autoSlack 1531; autoSlack gate fix; autoSlack 4000; pinned growth; row-height levers | measured | **only `autoSlackTw=4000` clears (2→1)**, 50 of 244 bodies, probe only |
| `330_cad_drawing_sheet` | 1 → 2 | 1 | `lineRule` family incl. `autoEm=1.28`; trHeight exact; footPart; autoSlack 1531/4000; pinned growth; one-sheet auto; AUTO-CELL; per-face em | measured | nothing closes it; footPart declines (`bottomTw 5238 < 10715`) |
| `363_warranty_card` | 1 → 2 | 1 | trHeight exact; atLeast→exact byte patch; autoSlack 1531/4000 (never fires — no gap holds 3.4–3.8k tw); pinned growth; band-row model; per-family lead; autoEm sweep; guard-pinned 1.45; AUTO-CELL | measured | **autoEm ≥1.45 clears 2→1**; guard-pinned form refuted on the 42-check leg; AUTO-CELL 39/42 PASS |
| `401_trifold_brochure` | 1 → 2 | 1 | 9 anchor constructs (see #51); anchorLine; footPart; body-gap; flow lineRule; reserve | measured | **0 of 9**; 0 anchors → 1 page, every k≥1 → 2 |
| `59_landscape_mixed_portrait` | 2 → 3 | 2 | line-box family; autoEm 1.45 / guard-pinned; even shave (ungated, last-page, RTL); autoSlack 1531/4000; pinned growth; AUTO-CELL; wrap charge | measured | **four arms clear it** (autoEm 1.45, guard-pinned, even shave ungated, autoSlack gate fix, autoSlackTw 4000, wrap charge, AUTO-CELL 40/42) — the most-cleared document in the set |
| `bus-timetable-station-left-times-right` | 1 → 2 | 1 | pinned growth; autoflow; autoSlack 1531; trHeight exact / cell `w:line`; row-charge arms; AUTO-CELL; per-face em | measured | **AUTO-CELL clears it 41/42** (costs 7 LO docs); `lineRule=auto` cleared it 2→1 |
| `eq-matrix-05` | 1 → 2 | 1 | table rows as the shortfall; `cellGrow` vs shortfall; body-gap (largest `w:before` 1469 < 1606 needed); flow lineRule; autoSlack | measured / static | rewrite **ABANDONED**; trigger reads 8307 against a 11904 budget; shortfall location UNVERIFIED |
| `itr-computation-with-slab-table` | 1 → 2 | 1 | pinned growth (returns 5 of 8 spilled lines); autoflow; AUTO-CELL 40/47; autoSlack; `clipToPaper` | measured | nothing clears it; off-page glyphs already dropped by `onPage` |
| `newspaper-2col-fullwidth-headline` | 1 → 2 | **2** | flow line box ×2; band-row model; footPart (fires, refused anyway); autoSlack 1531; pinned growth (0); column width; floored-exact; column-band clamp; row-unit | measured | floored-exact **2→1** (costs 17 G); clamp fixes LO 2→1 but `google_safe` refuses; Google side of the clamp **never rendered** |
| `price-list-2col-dense-right-aligned` | 1 → 2 | 1 | 10 spacing declarations in Google; blanket −10 tw/row; trHeight exact; pinned growth; autoSlack 1531 (last gap had nothing left); flow lineRule; AUTO-CELL | measured | AUTO-CELL 40/42 PASS (costs 7 LO docs) |
| `price-list-right-aligned-amounts` | 1 → 2 | 1 | autoSlack 1531; even shave; trHeight/cell `w:line`; flow lineRule; atLeast→exact; pinned growth; AUTO-CELL | measured | **pinned growth clears 2→1** (17 rose, 12 not refused); AUTO-CELL 39/42 but 2.08→15.46 on LO |
| `script-devanagari-heavy-08` | 1 → 2 | 1 | one-sheet auto; cell-grow gate widening; per-family lead; cellWrapLines; auto/autoflow (no rewrite emitted); per-face em | measured | every arm either clears nothing or destroys it (share@5 1.69→93.21) |

**Nothing in this list is "reasoned about only" except the two named as such:** `eq-matrix-05`'s
shortfall location and `401`'s two remaining constructs. Everything else on these 15 has been put
through a build and at least one renderer.

---

## (c) The pixel leg is the wall

Six arms improved the page count with **zero page-count regressions** and were refused on the
LibreOffice `share@5` leg alone. This is the pattern, not an anecdote:

| arm | Google page count | LO page count | what actually refused it |
|:--|:--|:--|:--|
| one-sheet auto, flow only (#6) | 1 of 12 cleared | **identical on 19 of 19** | 3 of 19 share@5 worse — script-dev 0.90 → **87.53** |
| pitch-in-line, per-page (#4) | 3 of 3 recovered | — | **101 of 243** lost on the pixel leg |
| `autoEm` 1.45 + pinned guard (#9) | 20 → 18, **0 broken** | 7 → 6, **0 broken** | **197 of 243 deepened** on the LO table |
| pinned growth in the ladder (#23) | 1 cleared | — | 17 rose, **12 of them not refused at all** |
| `autoSlack` gate fix (#26) | 15 → 14 | — | 24 clean documents' ink moved up to 1,373 tw |
| wrap charge `cellLinesIn` (#43) | **15 → 14, 0 new refusals** | 6 → 6 | **one** document, 2.05 → **22.62** |
| even shave, excess-scoped (#30) | — | — | share@5 1.01 → **58.69** on a clean document |
| floor-unit arm (#15) | — | 6 → 3, all three LO-only refusals | **costs 15 documents** on the pixel leg |

Three things follow, and they are the reason the next run should not treat "it clears pages" as
progress:

1. **Page count is the refusal; it is not the regression test.** `AUTO-BOX-1.45-…-13DEC` wrote "no
   document worse on either renderer" having measured 185 documents on page count alone; three runs
   carried that sentence forward. The ink had moved 45 % per line. `FIXER-BRIEF.md:232` now says so.
2. **The gate that refuses these arms is not a Stage A gate.** Stage A reads refusals; `regress.py
   --check` reads the LO `share@5` table and `google_safe.py`. An arm can therefore clear the only
   number Stage A measures and still be unlandable, which is why every run since 10 Dec has ended
   "measured, not landed". The two gates have to be looked at together, or the stage will keep
   producing clearances that cannot be committed.
3. **The pixel leg is where the remaining refusals actually are.** The arms that survive it are the
   ones that move a *block* and not a *line*: `autoSlack` scoped to the catastrophic-error pages
   (landed, newsletter share@5 90.37 → 6.31 — better), the RTL even shave (landed), and the
   last-gap shaves that take space from below the last content line (300 and 59 identical to three
   significant figures at 1531 and at 4000). Every arm that re-lays line boxes or shaves a gap
   *above* ink pays the pixel leg, because Google and LibreOffice disagree about where the glyph
   sits inside a tall `exact` box.

---

## (b′) Arms that are genuinely untried — 8, ranked

Each line number was read in this clone. "Why not tried" cites the file that names it and stops.

**U1 — LANDED 15 DEC, DO NOT REBUILD. Stop charging a placed picture's band twice
(newspaper-2col-fullwidth-headline).**
> CORRECTED 16 DEC by the relay run: this entry was still listed as untried. It is in the tree -
> `PICBAND_MIN_FRAC = 0.75f` at `DocxWriter.java:4665`, read at `:6701` - and `FIXER-BRIEF.md`'s
> 15 Dec block records it as landed in `f09111520` with Google 2 -> 1 and LibreOffice 2 -> 1 on
> `newspaper-2col-fullwidth-headline`, 1 body changed of 244, `regress.py --check` PASS. The site
> line numbers below are the 16 Dec pre-landing ones and are stale.
Site: `DocxWriter.java:3935` (`cellTw[c] = flowTwOf(cellXml[c]) + ctx.wrapDebtTotalTw`),
`flowTwOf` `:4019`, the table-edge gap branch `:6255-6272`, `ctx.afterTablePt` set at `:3895`.
Mechanism: the band row's height is the sum of every `w:before` in the cell; the cell's first
paragraph gets its `w:before` from the gap between the row top and the first line's box, and on this
page that gap spans the photo's whole band, which is **also** drawn absolutely as an anchored
picture. The band is charged once as a shape (zero flow) and again as paragraph spacing, so the row
declares 11,667 tw (583.35 pt) for a band the page drew at 353.60 pt. Excluding a `w:before` that
reproduces an anchored drawing's own band from the cell's flow sum makes the row fall out correctly
with no cascade. Why untried: the 13 Dec clamp edited the *declaration* instead and was refused;
`NEWSPAPER-BAND-CHARGE-SPEC-15DEC-agent` is a build-ready spec that nothing has built. Note: that
spec **corrects** the 13 Dec finding's arithmetic (191.05 pt "matched to within 0.05 pt" is not what
the source's band is), so the 13 Dec mechanism paragraph is the earlier, weaker statement.
Documents: `newspaper-2col-fullwidth-headline` (the only one refused on **both** gates), and any
column-page document with an anchored picture in a cell. Cheapest refutation: build it, convert that
one document, `-Dp2w.debugRow` and compare the row's declared `w:trHeight` against 353.60 pt; one
Drive round trip decides it — and its Google side has never been rendered by any arm.

**U2 — 401: draw the full-sheet background as cell shading, not an anchored rectangle.**
Site: the anchor emission at `:3062` (`wp:positionH/V relativeFrom="page"`), `anchorCount` `:1571`
incremented `:7814`. Mechanism: Google has no page-relative positioning base, so a
`relativeFrom="page"` anchored object becomes **inline content** and costs at least one body line;
401 is landscape with all four margins at 0 and less than one line of slack. A single-cell table with
`w:shd`, or a paragraph with a full-page border, is honoured by Word, LibreOffice and Google at zero
flow height. Why untried: all nine *anchor* constructs were measured and refuted
(`401-SHAPES-CAUSE-…-14DEC` §9), and that finding names this construct and says it "is not something
this run had the slot to measure honestly". It has not been built since. Documents: `401_trifold_brochure`;
the finding claims the shape-heavy population — 14 of the 15 — would benefit. Cheapest refutation:
replace the single full-sheet rectangle in 401 with a shaded single-cell table by hand, one Drive
round trip; if 401 still reads 2 pages the construct is not the charge.

**U3 — One shape per drawn path instead of one per fragment.**
Site: `Ctx.anchorCount` `:1571`, incremented `:7814`; the carrier path at `:3062`.
Mechanism: `041122` carries **2,653** anchored shapes for **one** source image (check `08_image_count`:
render 2653, source 1). Each is a `w:drawing` in the body, and Google charges a body line for a
page-relative anchor. Coalescing the fragments of one path into one shape cuts the count, not the
ink. Why untried: the finding names it as "the next run's first job on this class" and nothing has
built it; `corpus-convert.py:712`'s `_merge_carriers` merges carrier *paragraphs*, which is a
different object. Documents: `041122`, `Account_Opening_Form_Fillable_filled`. Honest ceiling,
already measured: stripping **all** drawings takes 041122 only 12 → 11, so this is a prerequisite,
not a closer. Cheapest refutation: count the shapes per drawn path in the `.docx` and multiply by
Google's measured per-anchor line cost; if 2,653 → ~20 shapes cannot remove 3 sheets arithmetically,
stop.

**U4 — REFUTED BY MEASUREMENT 16 DEC, DO NOT REBUILD. Make the spacer split's cumulative ledger
real.**
> `FINDINGS/16DEC-THE-SPACER-SPLIT-IS-LOAD-BEARING-AND-THE-LEDGER-IS-INERT-relay.md`: built on
> engine `1b3e487536ad2f49`, **19 of 244** bodies changed, **0 of 15 refusals cleared**, share@5
> identical on all 19. The ledger is inert; the split itself is load-bearing.
Site: `ctx.spacerSplitTw` declared `:1680`, reset `:3049`, **read only at `:8237`** — and `:8237`
computes `roomTw`, which is never read; `slackTw` `:8234` and `rowExcessTw` `:8233` are dead with it.
Mechanism: the field's own javadoc (`:1676-1679`) promises "a page with two tables spends its slack
once, not twice". There is no such guard: the split spends 70 % of *every* gap of ≥ 2 twips, and
Google honours `w:before` 1:1, so each spent gap grows the page in Google only. A ledger that spends
`min(70 % of this gap, remaining slack)` can only make a Google page shorter. Why untried: the audit
that found the six-identifier dead chain ranked it #3 and nothing has built it; no finding in either
directory has ever isolated the spacer split's contribution to a page count. Documents: the
table-dense refusals with several gapped tables — `300`, `363`, `itr`, `bus-timetable`,
`price-list-2col`, `price-list-right`. Cheapest refutation: `-Dp2w.debugFlow=1` on those six, sum
`ctx.spacerSplitTw` against the page's slack; if the total spend is under one line, the ledger cannot
move a page and the arm is dead on arrival — one conversion, no render.

**U5 — Charge the face's own line height per RUN, not per paragraph.**
Site: `googleLineExcessTw(float size)` `:5824`, call sites `:5516`, `:6447`, `:9459`, `:9570`;
`autoBoxDeficitOfParagraph` `:775`. Mechanism: the prediction charges `GOOGLE_LINE_EM = 1.18` em
(`:192`) for every line, while `LEADDBG` measures Noto Serif Devanagari at **1.555** em — 0.375 em a
line is never charged. The per-*paragraph* form was built and refuted because `dominantFace` hands a
mixed paragraph the Latin run (`script-devanagari-heavy-08` gained 903 twips, not the ~3,000 the
arithmetic needs). The per-run form, inside `flowFromBox`'s run loop, has never been built — the 14
Dec finding names it and stops. Documents: `script-devanagari-heavy-08` (needs > 425 twips to cross
the trigger; it has 425 twips of slack). Cheapest refutation: no render at all — convert that one
document, read `-Dp2w.debugFlow=1`; if the judged height does not cross the budget the trigger never
fires and the arm is dead.

**U6 — Scope the auto path's page-first correction.**
Site: `DocxWriter.java:302` (`if (pageFirst) b += Math.round((1f - LINE_BASE) * (boxTw - lineTw));`),
`LINE_BASE` `:364`, `pageFirst` passed as `ctx.newPage` at `:5523` and `:6449`.
Mechanism: the correction gives back `(1 − 0.8) × (box − line)` to the first paragraph of every page,
because auto's box is 1.15 em against the hairline's 0.069 em. It is worth **+12.37** share5 points on
`316_contract_with_schedules` and **−35** on the Indic pair. A scope (not a lead constant) is what the
14 Dec finding names as "the one unmeasured combination"; nothing has built it. Documents: pages whose
first paragraph carries a non-Latin face, plus `316`. Cheapest refutation: convert 316 and
`script-devanagari-heavy-08` with the correction gated on the first paragraph's face and score both
on the LO leg — two documents, no Drive round trip.

**U7 — Locate `eq-matrix-05`'s ~650 pt before arming anything else on it (diagnostic prerequisite).**
Site: the flow paragraph emitter's `googleExtraTw` at `:6447`; `autoBoxDeficitOfParagraph` `:748-780`
returns 0 unless a paragraph carries two different sizes. Mechanism: the model reads 8,447 tw where
Google lays 12,392 tw short of it; the 11 rows are excluded by measurement (1,305 tw of the model),
leaving the 25 prose/equation paragraphs, whose declared boxes total 5,655 tw and which have never
been measured against a Google render. Why untried: `EQ-MATRIX-SHORTFALL-IS-NOT-IN-ITS-ROWS-14DEC`
explicitly does not locate it, and no later run has. Every shave arm on this document is measuring the
wrong quantity until it is found. Cheapest refutation: read the Google-rendered PDF's 25 paragraph
baselines (the export `gpage.py` already leaves on disk) against the `.docx`'s declared boxes —
no build, no upload.

**U8 — REFUTED ON THE BYTE DIFF 16 DEC, DO NOT REBUILD. The `BREAK_WHEN_UNFITTABLE` dead chain:
`fitPage`'s unfittable repair never runs.**
> `FINDINGS/THE-CELL-IS-THE-CHARGE-AN-ANCHOR-IN-A-TABLE-CELL-COSTS-GOOGLE-A-SHEET-16DEC-relay.md`
> §4: flipped true, 244 documents converted, **0 of 244 `document.xml` changed**, `UNFIT-HIT`
> printed zero times. The chain is not merely off, it is unreachable on this corpus.
Site: `BREAK_WHEN_UNFITTABLE = false` `:515`; `if (BREAK_WHEN_UNFITTABLE && ctx.flowTw > 0) return
null;` `:1448`; the three `fit == null` repair blocks at `:5368-5383` and `:6352-6367`; `breakPage`
`:1466`, whose only two call sites are inside them, so `ctx.brokePage` can never be incremented.
Mechanism: a line that cannot fit is left at its own height and the page overruns; the repair that
would break it is behind a constant that is off, and three repair blocks plus a counter are
unreachable with it. Why untried: recorded as confirmed-dead and "unmeasured arms for a later run"
(`TWO-DEAD-GATES` §3.1); nobody has flipped it. Documents: the pages whose model is **over** budget
after the squeeze — `itr` (`auto 17081` of 16836), the two Account forms (+42), `newsletter` before
it landed. Cheapest refutation: set the constant true, convert 244, diff `word/document.xml`; if the
body count is small and the Google refusals do not move, revert — no render needed for the first cut.

---

## Contradictions between findings, and which is later

1. **"The `autoSlack` arm has never run at HEAD"** (`NEXT-ARMS-…-15DEC`, 15 Dec) vs
   **"`autoSlack` scoped to `googleExtraTw > budget` LANDED and cleared newsletter-3col"**
   (`THE-REWRITE-STOPS-AT-ZERO-SLACK-…-14DEC`, 14 Dec, engine `5ac247dca2dbd267`, `ATTEMPTS.json`
   `kept`, moved 1). **The 14 Dec landing is later than nothing and the 15 Dec sentence is wrong
   about the arm having run**: `benchmarks/gverify/newsletter-3col-header-footer.json` reads
   `status: ok` on `ee5a5b45773ee07f` today, so the gate did fire and did clear. What is right in the
   15 Dec sentence is the narrower claim: the gate is too narrow to reach the six pages with a small
   excess.
2. **"`cellWrapLines` is the next arm"** (`TWO-DEAD-GATES-…-14DEC` §6) vs **"`cellWrapLines` is
   inert"** (`CELLWRAP-INERT-…-14DEC`, same day, later slot; then `NEXT-ARMS-…-15DEC` lists it as
   proven inert). The later measurement wins: at HEAD's own 3.0 gate it changes **0 of 244**.
3. **"`clipToPaper` is the audit's #1 arm"** (`DEAD-GATES-AUDIT-…-14DEC-explore`) vs **"arming it is
   refuted — `onPage` already drops the glyphs"** (`THE-WRAP-CHARGE-…-15DEC` §1). Later wins: do not
   arm it.
4. **"A per-face prediction has never been rendered"** (`NEXT-ARMS-…-15DEC` #4) vs **the per-face
   prediction was built and measured on the 13 single-page refusals** (`THE-HEAD-CONTROL-…-14DEC`
   §6: bytes identical on 13 of 13, clears 0). The 14 Dec measurement is the earlier, harder fact;
   the 15 Dec sentence is defensible only in the narrow sense that no *Google render* was needed
   because the bytes did not change. Treat the per-*paragraph* form as refuted.
5. **The three multi-sheet forms' Google page counts** — 12/12/13 vs 14/14/19 on byte-identical
   `document.xml`, two 14 Dec runs. **UNVERIFIED**; neither this document nor the refusal map
   chooses.
6. **`fitreserve` = 300** is recommended by `DEAD-GATES-AUDIT` (rank 2) but `fitreserve` 700 and 1200
   were both measured: **0 of 9 cleared, 2 worse**. The 13 Dec measurement is a real render and the
   audit is arithmetic; the reserve lever is refuted for this class and 300 is inside a range that
   was measured to fail.

---

## Not verified here

* Which of 12/12/13 and 14/14/19 is the true Google page count for the three multi-sheet forms.
* Where `eq-matrix-05`'s ~650 pt sits.
* Whether the column-band clamp's Google half is real — it was never rendered (#40).
* Whether `ROW-HEIGHT-SPEC-…-13DEC-agent`'s claim that the `w:trHeight` is written before the cells
  that decide it is right. The band path computes `rowTw` from `cellXml` **before** emitting
  (`:3933-3952`); the ordinary path emits `w:trHeight` at `:9038-9039` from a height computed
  earlier. I did not trace the ordinary path's `rowHeightTw` back to its inputs.
* Google's `exact` → percentage floor: whether it is absolute or proportional to font size
  (`GOOGLE-TURNS-EXACT-INTO-A-MULTIPLE-…-14DEC` says "that test has not been run").
