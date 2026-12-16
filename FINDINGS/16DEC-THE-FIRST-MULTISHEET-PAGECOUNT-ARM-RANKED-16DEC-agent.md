# The multi-sheet Google page-count arm — mechanism and three ranked candidates

Read-only. Clone at `kavopdf/app`, tree `DocxWriter.java` = 10,975 lines, `PdfToWord.java` = 10,576.
No engine file touched, nothing built, nothing pushed. Every line number below was read out of this
clone; every number is quoted from the file named beside it, or is **not stated**.

## 0. Two premise corrections, before the mechanism

1. **LibreOffice does not render 041122 at 9.** The last measured LO leg on these three is
   **10 / 10 / 10** (`tools/p2w-bench/FINDINGS/MULTI-SHEET-PAGECOUNT-ARM-SPEC-15DEC-agent.md` §2e,
   engine `ee5a5b45773ee07f`). So the divergence to explain is Google **+3** against LO **+1**, not
   +3 against 0. The LO count on engine `19282927258e6ed6` is **not stated** anywhere in the tree.
2. **The Google count itself is contested in the tree**: 12/12/12 (`benchmarks/gverify/*.json`,
   `LAST-MESSAGE.md`), 12/12/13 (`benchmarks/GOOGLE-PAGES.json`, 14 Dec) and **14/14/19**
   (`gpage.py` suffixes `arma`/`armb`, 15 Dec) are three readings on different engines;
   `FINDINGS/16DEC-PAGE-COUNT-ARMS-…` §"Contradictions" calls it **UNVERIFIED**. The 12-sheet
   reading is used below and said so.

## 1. The mechanism

The page boundary is **not** the defect. `PdfToWord.convert` (`PdfToWord.java:862-871`) adds exactly
one `Page` per source page, and `DocxWriter.documentXml`'s loop (`DocxWriter.java:2202`) emits one
break per page — a `w:br w:type="page"` carrier at **2244-2251** (or a `nextPage` `sectPr` at
**2226-2232** when the page box changes). 8 / 8 / 9 `w:br` sit exactly on the 9 / 9 / 10 source
boundaries at 73-100 % shingle overlap (`FINDINGS/16DEC-MULTISHEET-AUDIT-agent.md` §1, arm #49).
Class **(b) "a hard break landing in the wrong place" is refuted.**

What is left is **height**: a section's flow is taller in Google than on the sheet, so its tail
spills. On the 12-sheet reading the surplus sheets carry 143 and 125 words against source pages of
818 and 570 (a spill, not a displaced break), and the last one carries 0 words and only furniture,
produced by the spill (`16DEC-MULTISHEET-AUDIT` §1).

**Why Google charges more, at one specific construct.** Every cell whose content is one line is
declared a **hairline box under `lineRule="exact"`**, and every empty cell a **1-twip** box:

* `DocxWriter.java:9754` `cellBoxTw = cell.isEmpty() ? EMPTY_CELL_LINE_TW : rowLineTw;`
  (`EMPTY_CELL_LINE_TW = 20`, line 583) — and `9997-9999` forces `cellBoxTw = 1; cellBeforeTw = 0;`
  for an empty cell, unconditionally.
* emitted through `spacing(...)` at **10100**, whose `exact` branch is **305-307**:
  `<w:spacing w:before="…" w:line="…" w:lineRule="exact"/>`.

Google Docs does not implement `exact`. Measured on a controlled probe, one table, 10 pt Times,
`w:trHeight=1 hRule="atLeast"`: asked `w:line` 9 tw (0.45 pt) → **LibreOffice lays 1.00 pt, Google
lays 12.25 pt**, the same 12.25 at 0.60, 0.75, 0.90, 1.20 and 1.50 pt asked
(`FINDINGS/GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC-fixer.md` §4). That is an
**11.8 pt per-row under-charge**, and it is the only renderer divergence in this file measured to
the twip.

**Why the engine's own repair does not reach it.** The Google excess term is charged **per flow
line only** — `DocxWriter.java:5927` and `:6891`, `if (!ctx.autoPage) ctx.googleExtraTw +=
googleLineExcessTw(size)` — and it is charged **nowhere in the table path**. A cell's Google height
is booked separately as `cellGrowTw` / `cellGrowPinnedTw`, and the only arm that pays it
(`2418-2441`) requires the page's **flow** to already fit
(`writtenTw + googleExtraTwSeen <= pageBudgetTw`) and the pinned growth to clear
`FOOTER_SHAVE_MIN_TW`. The per-page rewrite that would re-lay the page in the construct Google
honours is gated on **`googleExtraTwSeen > 0`** (`2472-2473`). A page whose height is almost
entirely `w:trHeight` therefore carries almost no Google excess to trigger anything: **041122 page 7
is 0 `w:before` + 82 tw of `w:line` + 16,649 tw of `w:trHeight`** (`HEIGHT-AUDIT-OF-THE-15-15DEC-agent.md` §6).

**Why it shows as 9 → 12 and not as 1 → 2.** The writer's own per-page sums on 041122 are
16 437 / 16 437 / 6 364 / 16 437 / 18 511 / 18 241 / 16 731 / 16 645 / 12 392 against a 16 836
budget — **three pages at 399 tw (20 pt) of slack, one at 110, one at 196, two already negative**
(`HEIGHT-AUDIT` §6). Nine full sheets leave no room for an 11.8 pt per-row charge to be absorbed:
three sections cross. LibreOffice charges the hairline it was given, so only the two pages already
over the sheet can move — which is its one surplus sheet.

## 2. Three ranked arms

### Arm 1 (strongest) — declare Google's own box on an **empty** cell, on a rewritten page

**Construct.** `DocxWriter.java:9983-9996` already declares Google's box on a single-line cell on a
page the rewrite chose: `googleBoxTw = round(GOOGLE_LINE_EM * cellSz * 20)`, `before` gives up
`LINE_BASE` of the difference, bounded by `googleBoxTw <= rowLineTw`. Its condition begins
`if (ctx.autoPage && rowParts <= 1 && cellSz > 0f && cellBoxTw > 0 && vspan <= 1 && !cell.isEmpty())`.
**The `!cell.isEmpty()` term excludes exactly the boxes that are declared 1 twip at 9997.** Drop it
(and let `cellSz` come from the empty cell's own `w:sz`), gated on `docSourcePages > 1`.

**Why general.** It is one construct — "a cell box written under `exact` is a lie to Google" —
applied to the one cell shape the existing arm skips. 568 of 041122's 777 hairline boxes are inside
cells (`THE-THREE-BIG-FORMS-…-14DEC-agent.md` §1). It names no document.

**Why it cannot move a one-sheet document.** `docSourcePages` (field 276) is set once, before a byte
is written, at `1743` from `result.report.pages`; a one-sheet source makes the predicate false
before the page loop starts. The same scope already exists in the opposite sense at `277-282`
(`autoScopeOk()`, `p2w.autoScope=single`) and is the scope the repo's own audit recommends
(`16DEC-MULTISHEET-AUDIT` §Recommendation).

**Evidence it works.** The landed form of this arm (single-line cells only, unscoped) was measured
on Drive on two of these documents: **Fillable 12 → 11, Prakashan 13 → 11**
(`AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-CLOSES-5-GOOGLE-REFUSALS-COSTS-7-LO-14DEC-agent.md`). Its LO
cost was 7 documents, and **6 of the 7 have source = 1** and are removed by the scope; the seventh,
`mutual-fund-statement` (2 source / 2 Google / not refused), is the kill criterion.

**Cheapest refutation.** `build-engine.sh` (8 s) → `corpus-slice.py --only
041122-Account_Opening_Form,Account_Opening_Form_Fillable_filled,Prakashan_Print_Fidelity_Handbook`
(seconds) → `gpage.py --tag <release> --suffix arm1 --stems <the three>`. Three Drive round trips;
the repo states no per-render duration, but a 15 Dec relay slot rendered 13 documents plus a second
3-document pass in one slot, so **10-20 minutes** for the Google leg and seconds for the LO leg
(`gpage-local.py`). Refuted if all three still read 12, or if the LO count rises on any of them.

### Arm 2 — one anchored shape per drawn path (041122 / Fillable only, in practice)

**Construct.** `Ctx.anchorCount` (1571, incremented 7814) writes one `w:drawing` per fragment; 041122
carries **2,653 anchors for one source image** (`08_image_count`: render 2653, source 1). Coalesce
the fragments of one path into one shape (`FINDINGS/16DEC-PAGE-COUNT-ARMS-…` U3).

**Why general.** Any vector-art source is fragmented the same way; it is a property of the shape
model, not of a document.

**Why it cannot move a one-sheet document.** Same `docSourcePages > 1` gate; on a one-sheet source
nothing is coalesced.

**Honest ceiling, already measured.** Stripping **every** drawing takes 041122 only **12 → 11**;
inlining all 2,653 gives **36 sheets** (`16DEC-MULTISHEET-AUDIT` §4). So this is a prerequisite that
can recover at most one sheet, and it cannot close the arm alone. Ranked second because its ceiling
is measured, not because it is sufficient.

**Cheapest refutation.** No render at all: count distinct drawn paths against 2,653 anchors in
`word/document.xml` and multiply by Google's measured per-anchor cost; if the reduction cannot
remove two sheets arithmetically, stop. **~5 minutes.**

### Arm 3 — `footPart` per page (a section footer on each multi-page sheet)

**Construct.** `footPart` (3136) moves the last text-bearing paragraph of the foot band into
`word/footer1.xml` and gives the section a `w:footer` distance, because "a space-before larger than
the room left on the sheet is laid by LibreOffice (it overflows the sheet) and answered by Google
with a page break" (doc comment 3116-3134, measured on `01_stamp_rotated_15deg_upright`: 5174 tw gap
→ Google 2 pages; as a footer → 1 page, LO share@5 4.05 → 4.05). It is switched off for multi-page
documents twice: `3088` (`if (result.pages.size() != 1) return xml;`) and `3137`
(`if (xml.contains("<w:br w:type=\"page\"/>")) return xml;`). Generalizing it means one footer part
per page, which means one section per page.

**Why it cannot move a one-sheet document.** Gate on `result.pages.size() > 1`; a one-sheet document
already gets the existing transform and would take the same branch it takes today.

**Why it is ranked last — two measurements already argue against it.**
(a) The gap floor at `3154` (`before < 0.04 * pageHeightTw` = 673 tw) is never cleared: the largest
`w:before` in the whole of 041122 is **124 tw** (`HEIGHT-AUDIT` §6). `footPart` would decline on
every page even if it were called.
(b) On the one document where the transform was forced by surgery, moving the line into a real
footer **did not give the page back**: it placed the footer correctly and pushed the body's own last
line to page 2 (`FINDINGS/IS-THE-SPILLED-LINE-A-FLOW-FOOTER-15DEC-agent.md` §5). These pages' last
baseline is 16 731.6 of 16 837.8 — 6.2 pt from the paper's edge — which is exactly that hazard.
And no `word/footer*.xml` exists in any of the three today.

**Cheapest refutation.** Zero minutes, one grep: `w:before` maxima per document against the 673 tw
floor. Already done — the arm is dead on the bytes as written.

## 3. What is not stated

* Which three sheets of 041122's render are the surplus ones, and which three sections cross. The
  δ-model (3 of 9 sections, thresholds 0.015 / 0.018 / 0.274) reproduces 12 from one construct but
  its positive control is an LO render, and this run's 1 pt paragraph-mark arm (identical counts on
  all nine) bears on the empty-paragraph half of that model, not on the cell half.
* The LO page count of the three on engine `19282927258e6ed6`.
* Whether the 12/12/12 and 14/14/19 readings are one document or two.
* Whether Arm 1 and Arm 2 compose additively (12 → 10 → 9 is arithmetic, not a measurement).
* The per-anchor cost Google charges (only the 12 → 11 strip ceiling is measured).
