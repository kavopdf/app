# BUILD SPEC — the MULTI-SHEET page-count arm

**Family:** `041122-Account_Opening_Form` (9 sheets), `Account_Opening_Form_Fillable_filled` (9), `Prakashan_Print_Fidelity_Handbook` (10). Three documents, both gates refused (Google and LibreOffice).

**Tree:** `git clone --depth 1 https://github.com/kavopdf/app`, HEAD `2fc25f4` (`2fc25f4d060cc6712742b73df44a16a8a3aba818`, "report: fixer run 15 Dec — Stage A, 13 Google / 5 LibreOffice refused; the advance-box construct measured 13 → 7 and landed gated"), 15 Dec 2026.
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` = 10,460 lines at this HEAD.

**Read-only run.** No engine build, no Drive call, no edit outside `/scratch/work`. Every number below is quoted from a file in this clone and the file is named. Where a file does not state a thing, this document says **not stated**.

---

## 0. The one thing that has to be said before the construct

The three documents are refused because **the writer emits more sheets of flow than the source page drew**, not because the model charges the page too little. Two arithmetic facts settle the direction of any arm on this family, and they are the reason the audit's construct A cannot be built as a charge:

1. **The audit's own gap column is the surplus sheets.** For `041122` the audit records `gap = +76699 tw`. Google's own per-sheet extent on that render is `214886 / 14 = 15 349 tw`; five surplus sheets × 15 349 = **76 745 tw**, which is 46 tw from the recorded gap. Engine per sheet `138187 / 9 = 15 354 tw` against Google's 15 349 — **5 tw, 0.3 pt, per sheet.** There is no per-sheet undercharge on `041122`/`Fillable` at all. (`Prakashan` is the one document with both: 9 surplus × 14 605 = 131 442 tw of the 172 093 gap, plus a real per-sheet undercharge of 4 065 tw — engine 527.0 pt/sheet against Google 730.2.)
2. **A charge-side arm cannot remove a sheet here; it can only add one.** The cell-box undercharge is real and sized (11.8 pt per row, §2), which over 88 rows is 1 038 pt — **1.23 sheets of charge spread over 9 pages, 115 pt a page, against a page-1 slack of 399 tw = 19.95 pt.** Charging it puts every page over budget, so every page breaks earlier and the document gains sheets. That is not a prediction: it was measured — arm #22 in `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` (cells follow the page rewrite, `cellGrow` zeroed) reads **`041122` 14 → 19 and `Fillable` 14 → 21.**

So the arm has to be **construct-side**: change what is written so Google lays less, without changing what the model charges. That is what §1 specifies.

---

## 1. (A) The construct to build

### Name

**`MULTI-SHEET-CELL-BOX`** — the per-page rewrite's auto cell box, scoped to multi-sheet sources.

This is the one construct in the family's literature that has **already been built, measured through Drive on two of these three documents, and recovered sheets** — and whose measured cost is a side effect of the scope it was missing.

### File, function, current line numbers

All in `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

| # | what to change | function | line at this HEAD | change |
|--:|:--|:--|--:|:--|
| 1 | add the scope predicate next to the existing ones | `autoCellBoxes()` / `autoScopeOk()` | **282** (`autoCellBoxes`), **277-282** (`autoScopeOk`), field `docSourcePages` **276** | new `private static boolean autoCellOnRewrite(Ctx ctx)` returning `ctx.autoPage && docSourcePages > 1 && !"0".equals(System.getProperty("p2w.autoCellOnRewrite","1"))` |
| 2 | the source-page count it scopes on | set at **1545** — `docSourcePages = result.report == null ? -1 : result.report.pages;` | 1545 | none — reuse it |
| 3 | the single-line cell's spacing | the cell paragraph emitter inside the ordinary row path | **9658** — `.append(spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false));` | `autoCellBoxes() \|\| autoCellOnRewrite(ctx)` |
| 4 | the multi-line cell's spacing | `cellParaXml(StringBuilder, PdfToWord.Table.CellPara, int, int, int, float)` | signature **9958**, spacing **9963**; called from **9642** | thread a `boolean autoBox` through signature and call, as the 14 Dec patch does |
| 5 | the box it rewrites | `spacing()` | **285**, auto branch **309-355** | none — the auto branch is what the flag selects |

The patch to rebase rather than rewrite: **`PATCHES/14DEC-AUTO-CELL-ON-REWRITE-CLOSES-5-REFUSALS-COSTS-7-LO.patch`**. Its base is `b76b0652c` and its four hunks cite `@@ -264`, `@@ -9455`, `@@ -9471`, `@@ -9772`; at this HEAD those objects are at 282, 9642, 9658, 9958/9963 — **stale by 18 to 187 lines, mechanically rebasable, no logic change.** The patch's own scope line is `ctx.autoPage` only (`return ctx.autoPage && !"0".equals(System.getProperty("p2w.autoCellOnRewrite", "1"));`); **adding `docSourcePages > 1` is the whole of this spec.**

### Why this construct and not the audit's A

The audit's construct A is *"charge each cell's own line box inside the row"*. As a charge it is refuted for this family by §0 above. As a **construct** — lay the cell in the auto box on a page the rewrite already chose — it is live and measured, because it changes what Google lays rather than what the writer believes.

The audit's construct B (*"the page break at `DocxWriter.java:1468-1470` landing early"*) is **refuted by measurement** and, at this HEAD, the citation no longer points at a page break at all — see §1a.

### 1a. The line numbers, checked at this HEAD (step 3 of the brief)

| the audit cites | what it is | this HEAD | moved? |
|:--|:--|:--|:--|
| `654-659` | the cell's `w:before`/`w:line` skip in `spacingTw` | `spacingTw` opens at **670**; the skip is **690-699** — comment at 692-693 ("A cell's line is not the page's height…"), `if (depth == 0) sum += digits(xml, j);` at **695**, `w:trHeight` charge at **696-698** | **moved +36 to +40** |
| `9247` | the cell's box set to the hairline | `int cellBoxTw = cell.isEmpty() ? EMPTY_CELL_LINE_TW : rowLineTw;` at **9410**; the hairline choice `boxHere = rowParts > 1 ? rowLineTw : Math.round(hairlinePt(cellSz) * TWIPS_PER_PT)` at **9415-9417** | **moved +163 to +170** |
| `9495` | that box written under `lineRule="exact"` | **9658** (`spacing(cellBeforeTw, cellBoxTw, cellSz, autoCellBoxes(), false)`); the multi-line twin at **9642 → 9958/9963** | **moved +163** |
| `9386` | the rest of the row filled with `w:before` | `cellBeforeTw = rowHeightTw - cellBoxTw;` at **9596**, in the deficit block opened at **9549** | **moved +210** |
| `1468-1470` | "the page break landing early" | **`breakPage` is at 1503-1522.** Lines 1468-1470 are inside `fitPage`'s squeeze ladder (`int room = ctx.budgetTw - ctx.flowTw;` at 1462, gap-first at 1466-1470, box shortened from 1473) — **not a page break** | **moved +35, and the citation no longer lands on a break** |
| `2051` | `ctx.budgetTw = ph*20 - PAGE_ROUNDING_TW` | **2108**; line 2051 at this HEAD is the empty-page `<w:br w:type="page"/>` append | **moved +57** |
| `288-290` | `spacing()`'s `exact` branch | **305-308** | **moved +17** |
| `185-192`, `GOOGLE_LINE_EM = 1.18f` at `192` | the constant | **192** | **unmoved** |
| `9059-9060` | `w:trHeight … w:hRule="atLeast"` + `<w:cantSplit/>` | **9221-9223** | **moved +162** |
| `527` | `PAGE_ROUNDING_TW = 2` | **564** | **moved +37** |

Every citation in the audit has drifted except `GOOGLE_LINE_EM` at 192. The tree's own audit already records this class of drift (`FINDINGS/16DEC-PAGE-COUNT-ARMS-…` §provenance: `roomTw` `:8253` → tree `:8237`, `p.pinned` `:5212` → `:5196`, `pageFits` `:5637` → `:5607`, `cell.split` `:9591/9595` → `:9565/9569`).

---

## 2. (B) The evidence, with numbers

### 2a. What Google actually lays for a cell box written `exact` — measured on both renderers

`tools/p2w-bench/FINDINGS/GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-SO-THE-ROW-CHARGE-ARMS-CHARGE-NOTHING-14DEC-fixer.md` §4, instrument `probe-cellbox-exact.py`, one table, 10 pt Times New Roman, `w:trHeight=1 hRule="atLeast"`, run through both renderers:

| asked `w:line` | LibreOffice laid | Google laid |
|---:|---:|---:|
| 9 tw (0.45 pt) | 1.00 pt | **12.25 pt** |
| 12 tw (0.60) | 1.30 | **12.25** |
| 15 tw (0.75) | 1.30 | **12.25** |
| 18 tw (0.90) | 1.70 | **12.25** |
| 24 tw (1.20) | 1.90 | **12.25** |
| 30 tw (1.50) | 2.40 | **12.25** |

Google ignores `lineRule="exact"` inside a cell completely — **12.25 pt at every height, its own natural line**. The writer charges 0.45 pt. **Under-count 11.8 pt per such row.** The same finding's §3 measures the `auto` case on 5 faces × 5 sizes and finds Google and LibreOffice within the probe's own 1 pt resolution — so `GOOGLE_LINE_EM = 1.18` is right for a cell and the *constant* is not the defect; the *construct* is.

### 2b. The same quantity inside these three documents

`tools/p2w-bench/FINDINGS/HEIGHT-AUDIT-OF-THE-15-15DEC-agent.md` §6/§7/§8, `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`:

| document | rows | file's own growth on page 1 | engine `cellGrow` (page 1) |
|:--|--:|--:|--:|
| `041122` | 88 | 1 220 tw = **61.0 pt** (7 rows on page 1 → 8.7 pt/row) | 553 tw = 27.65 pt |
| `Fillable` | 93 | 2 430 tw = **121.5 pt** (12 rows) | 1 410 tw; `pinned` 799 tw |
| `Prakashan` | 80 | 394 tw = **19.7 pt** (4 rows) | not stated |

Extrapolated at 8.7 pt/row over 88 rows: **767 pt = 0.91 sheets** of *charge* on `041122` — which, per §0, is why charging it is the wrong arm and laying it differently is the right one.

### 2c. The construct already measured on two of the three

`tools/p2w-bench/FINDINGS/AUTO-CELL-BOX-ON-A-REWRITTEN-PAGE-CLOSES-5-GOOGLE-REFUSALS-COSTS-7-LO-14DEC-agent.md`, engine `ee5a5b45773ee07f`, Drive render one document at a time:

| document | HEAD | with the arm | verdict |
|:--|:--|:--|:--|
| `Account_Opening_Form_Fillable_filled` | refused 9→**12** | 9→**11** | one sheet back, still refused, 22/47 |
| `Prakashan_Print_Fidelity_Handbook` | refused 10→**13** | 10→**11** | **two sheets back**, still refused, 27/47 |
| `041122-Account_Opening_Form` | refused 9→12 | **not collected** — "its export is on disk but the run did not collect a verdict" | nothing claimed |
| 5 other documents in the 15 | | **PASS** (bus-timetable 35/42→41/42, price-list-2col 40/42, 363 39/42, 59 40/42, price-list-right 39/42) | cleared |

**That is 1 and 2 of the 3–5 surplus sheets recovered, on the two documents where it was measured.**

### 2d. Why the scope is `docSourcePages > 1`, and what it buys

The arm's cost was **7 LibreOffice documents worse** (`score-slice.py` → `rank.py` on 243): `electricity-bill` 28.83→44.26, `mobile-bill` 29.56→44.44, `mutual-fund-statement` 19.50→34.17, `price-list-right-aligned-amounts` 2.08→15.46, `invoice-line-items-qty-rate-amount` 11.52→23.44, `property-tax-receipt` 32.49→44.40, `64_newspaper_uneven_columns_ad_boxes` 5.67→17.57.

Their source page counts, from `benchmarks/GOOGLE-PAGES.json` (engine `ee5a5b45773ee07f`, measured 2026-12-14T10:12Z–10:27Z):

| document | source | Google | refused |
|:--|--:|--:|:--|
| electricity-bill | **1** | 1 | no |
| mobile-bill | **1** | 1 | no |
| invoice-line-items-qty-rate-amount | **1** | 1 | no |
| property-tax-receipt | **1** | 1 | no |
| 64_newspaper_uneven_columns_ad_boxes | **1** | 1 | no |
| price-list-right-aligned-amounts | **1** | 2 | yes |
| mutual-fund-statement | **2** | 2 | no |

**Six of the seven are one-sheet sources and are excluded by `docSourcePages > 1`.** The seventh, `mutual-fund-statement` (2 source sheets, Google 2 of 2, not refused), is inside the scope and is the one LO cost the scope does **not** remove — it is the single document §4's kill criterion watches. The scope rule itself is not new: it is the same `docSourcePages` test the 15 Dec advance-box arm uses in the opposite sense (`p2w.autoScope=single`, `DocxWriter.java:277-282`).

### 2e. What the family's own geometry says about how much is left

`tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md` §1-2, from `word/document.xml` and LibreOffice renders of this tree's own `.docx`:

* `w:br w:type="page"` in body: **8 / 8 / 9**; sections **9 / 9 / 10**; `w:pgSz` 11906×16838 tw; `w:pgMar` 0/0/0/0; **no `word/footer*.xml` in any of the three.**
* `wp:anchor` drawings **2 653 / 2 656 / 502**, `wp:inline` **0**; of those, extent > 400 pt tall: **18 / 18 / 0**.
* Paragraphs with `w:line="1" w:lineRule="exact"`: **777 / 774 / 403**; inside table cells **568 / 563 / 9**.
* LibreOffice reproduces the stated LO leg exactly: **10 / 10 / 10**.
* The per-section 0.05 pt-box counts on `041122`: sec3 **157**, sec8 **152**, sec9 **193**; on `Prakashan`: sec2 **116**, sec3 **80**, sec6 **68**.
* The δ window: a per-box charge of **0.274–0.395 pt** (call it 0.3 pt per 0.05 pt box) reproduces 12/12/13 from one construct, and the positive control is `Prakashan` — applying **only** the `exact`→`auto` rewrite in LibreOffice takes it **10 → 13**, Google's measured count to the sheet.

**The δ model cannot produce 14/14/19.** At this tree's section geometry, `041122`'s overflow thresholds (LO room ÷ box count) are sec9 **0.015**, sec3 **0.018**, sec8 **0.274**, sec1 **3.504**, sec4 **5.564**, sec7 **12.009**, sec2 **17.98**, sec5 **721**, sec6 **740**. Three sections overflow at δ ≈ 0.3 → 12 sheets. To reach 14 sheets five sections must overflow, which needs **δ ≥ 5.6 pt per 0.05 pt box** — not a plausible "one line box on a 1 pt run". So 12/12/13 and 14/14/19 are not two readings of one model; they are two different documents (§6.1).

---

## 3. (C) Every arm already refuted FOR THIS FAMILY — do not rebuild

Each row is a measurement, not an opinion. Numbers are as printed in the file named.

| arm | what it was | what it did to the three | file |
|:--|:--|:--|:--|
| **flow line box, auto / advance** (`-Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0`) | the pitch moved out of `w:before` into `w:line="240" auto` | **`041122` 12→13, `Fillable` 12→13, `Prakashan` 13→19 — all three WORSE.** Now hard-scoped out by `p2w.autoScope=single` | `tools/p2w-bench/FINDINGS/THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md` §3-4; code comment `DocxWriter.java:270-275` |
| **`autoEm` 1.18 doc-wide** | same construct, em-guessed box | `041122` 14→14 (no change); `Prakashan` **10→11 in LibreOffice** | `FINDINGS/PAGE-COUNT-THE-BAND-ROW-HYPOTHESIS-MEASURED-AND-MOSTLY-REFUTED-12DEC-relay.md` §1 |
| **cells follow the page rewrite, `cellGrow` zeroed** | cell box follows the rewrite | **`041122` 14→19, `Fillable` 14→21**; 0 cleared, 5 worse | `FINDINGS/16DEC-PAGE-COUNT-ARMS-…` arm #22, from `tools/p2w-bench/FINDINGS/THE-STAGING-FOLDER-WAS-MEASURING-THE-WRONG-BUILD-13DEC-relay.md` §1 |
| **early page break** (the audit's construct B) | "the break lands early" | **REFUTED:** 8/8/9 breaks sit **exactly** on source page boundaries; each of 9/9/10 sections matches exactly one source page at 73–100 % shingle overlap and no other; each section's last block is that source page's own last block (the printed page number `1`…`9`, or the running foot `27 November 2026 ·11:42 IST`) | `tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-…-14DEC-agent.md` §3(a) |
| **empty paragraphs / empty rows deleted** | static patch | 25/27/13 empty body paragraphs **and** 4/4/1 empty table rows deleted → **LibreOffice stays 10/10/10**, not one sheet moves | same, §3(b) |
| **anchored drawings as the carrier** (inline them) | `wp:anchor`→`wp:inline` | 2 653 inlined → **36 sheets**; the 18 full-sheet ones only → **27**; **all drawings stripped → 12→11 only** | same, §3(c); `tools/p2w-bench/FINDINGS/THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md` |
| **one shape per drawn path** | coalesce the 2 653 fragments of one path | untried, but its **ceiling is measured: −1 sheet** on `041122`. A prerequisite, not a closer | `FINDINGS/16DEC-PAGE-COUNT-ARMS-…` U3; `NEXT-ARMS-ON-THE-15-…-15DEC-fixer.md` §5 |
| **anchor-inside-a-cell → carrier** (the 16 Dec landing) | route a cell's anchored box to `ctx.shapeCarrier` | moves **nothing** on these two: "those two carry 2 653 and 2 656 anchors, almost all of them in the body carrier already" | `FINDINGS/THE-CELL-IS-THE-CHARGE-…-16DEC-relay.md` §4 |
| **anchor-as-inline arithmetic** | count anchors × one line each | the anchors reach **0.1–10 %** of one sheet on 9 of the 15; best case `price-list-right` 41 % | same, §4 |
| **`w:trHeight hRule="exact"`** | row emitters | LibreOffice **hard-clips** below the natural line (ink 18→6); `atLeast`→`exact` byte patch: position-for-position identical | arms #16, #17 in `FINDINGS/16DEC-PAGE-COUNT-ARMS-…` |
| **cell `w:line`, 9 values** | cell emitter probe | Google flat **12.4–12.5 pt** at 0–300 tw — it ignores the attribute; and Google/LO charge the **same** row height ±1 pt, so "the row-charge arms charge nothing" | `GOOGLE-AND-LO-CHARGE-THE-SAME-CELL-ROW-HEIGHT-…-14DEC-fixer.md` §2-3; arms #18, #19 |
| **`fitreserve` 700 / 1200** | flat twip reserve | **0 of 9 cleared, 2 worse** (12→14) | arms #32, #33 |
| **400-tw reserve on every rewritten page** | flat reserve | **0 of 16 cleared** | arm #33 |
| **floored box declared `exact`** | `spacing()` `:313-318` | `041122` 12→**13**, `Fillable` 12→**13** (worse); `Prakashan` 19→13 but it costs **17 Google refusals corpus-wide** (15→31) | arms #13, #14; `FINDINGS/15DEC-FLOORED-EXACT-COSTS-17-GOOGLE-REFUSALS-MEASURED-ALL-244-fixer.md` |
| **row height charging an auto line as twips** (`flowTwOf` `:4120`) | row-height unit | 15→15 overall; `Prakashan` 19→13 | arm #44 |
| **even shave, ungated / last-page / RTL** | `:2536` | scoped out by measurement, and the code says why at **2589-2591**: *"A page whose debt is larger than its gaps — the two Account_Opening_Form documents, where Google lays 12 sheets for 9 — is left exactly as it is for an arm that can pay it, because a partial shave there is displacement bought for no page."* | arms #28-31; `DocxWriter.java:2585-2592` |
| **`BREAK_WHEN_UNFITTABLE`** (U8) | flip the constant true | **0 of 244 `document.xml` changed**; `UNFIT-HIT` printed zero times on 244 documents; `broke=0` throughout | `THE-CELL-IS-THE-CHARGE-…-16DEC-relay.md` §4 |
| **`fitreserve`, foot band, footPart, reserve-on-every-page, body-gap, `autoSlack`, `clipToPaper`, `cellWrapLines`, pitch-in-line, `1 pt w:sz=2` size carry** | see arms #24-52 | none clears these three; each is refuted on its own measurement | `FINDINGS/16DEC-PAGE-COUNT-ARMS-…` §(a) rows 24-52 |

**One caution against a neighbouring arm that looks safe.** `FINDINGS/16DEC-PAGE-COUNT-ARMS-…` arm #20 records `AUTO-CELL-ON-REWRITE` clearing 5 of 15; arm #22 records the *same construct* with `cellGrow` zeroed taking `041122` to **19**. The two configurations differ by one flag and point in opposite directions on this document. §4's kill criteria exist because of that.

---

## 4. (D) The exact measurement that proves or kills it

### Does it need a Drive render?

**Both.** Conversion-only settles the scope, the LibreOffice leg and the byte diff. **The Google page count needs a Drive render** — the refusal *is* a Google refusal, and no conversion-only proxy has ever been validated for the two Account forms (the one documented proxy, LibreOffice's `exact`→`auto` emulation, is a positive control on `Prakashan` only and is **inert on `041122`**: 10→10, because LO already clamps the 0.05 pt box up to the 1 pt glyph).

### Stage 0 — conversion only, no Drive, no upload

1. Build, then convert the three plus the 244 corpus with the arm's flag on.
2. **Scope proof (byte diff).** `sha256(word/document.xml)` per document, HEAD build against the arm build. **Only documents whose source has more than one sheet may change.** A changed one-sheet document kills the arm — the whole claim of `docSourcePages > 1` is that the excluded population is byte-identical. The 15 Dec advance-box run proved its inverse this way (§4 of that finding: "the four multi-sheet/excluded documents … are IDENTICAL").
3. **LibreOffice page count.** `soffice --headless --convert-to pdf` then PyMuPDF `page_count`. Target: **≤ 10 / ≤ 10 / ≤ 10**, and `mutual-fund-statement` unchanged at 2. Any rise kills it.
4. **The seven-document cost must be gone.** `score-slice.py` over the corpus, then `rank.py`. Pass: the six one-sheet documents in §2d are absent from the worsened list (they should be byte-identical per step 2), and `mutual-fund-statement` has not moved from 19.50.
5. `regress.py --check` for the `.docx` leg.

### Stage 1 — the Drive render, 3 documents

`tools/p2w-bench/gpage-local.py`, **one document per process** — the 15 Dec finding records that the `--keys` burst path failed all 13 with `GOOGLEDRIVE_UPLOAD_FILE: … The file does not exist` and that the same keys succeed one at a time (`THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-…-15DEC-fixer.md` §1). Upload under a unique tag per arm, copy as `application/vnd.google-apps.document`, export the PDF, delete both copies.

**Run a HEAD control in the same session, on the same bytes, under a different tag.** Without it the comparison is against a number from another day on other bytes — which is exactly how the 12/12/13 versus 14/14/19 contradiction arose (§6.1).

| document | source | what proves the arm | what kills it |
|:--|--:|:--|:--|
| `041122-Account_Opening_Form` | 9 | **≤ 11** (predicted from the 14 Dec arm's −1 on `Fillable`, its twin) | reads its own HEAD control's count or worse |
| `Account_Opening_Form_Fillable_filled` | 9 | **≤ 11** (measured 12→11 on the 14 Dec arm) | > HEAD control |
| `Prakashan_Print_Fidelity_Handbook` | 10 | **≤ 11** (measured 13→11 on the 14 Dec arm) | > HEAD control |

**And the honest ceiling: this arm does not close the family.** It is a 1–2 sheet recovery. 9/9/10 is not a target this construct can reach, and a spec that scored it as a closer would be lying. The residual after it is 2 sheets per document, and the only constructs with any remaining evidence for that residual are the shape coalescing (ceiling −1, measured) and whatever the over-budget pages turn out to be (§6.5).

### Kill criteria, all three

1. Any of the three reads its own HEAD control's count or worse → **dead.**
2. Any document in `benchmarks/GOOGLE-PAGES.json` with `source = 1` gains a sheet → **dead** (the scope is not exact).
3. LibreOffice page count rises on any of the three, or on `mutual-fund-statement` → **dead** (that is the gate the 14 Dec run failed).

---

## 5. What this spec does not claim

* It does not claim `MULTI-SHEET-CELL-BOX` closes any of the three. It recovered 1 and 2 sheets on the two documents where it was measured, and **`041122` was never given a verdict** — "its export is on disk but the run did not collect a verdict for it, so nothing is claimed for it".
* It does not claim the auto box is right for a cell on these documents' faces. The 14 Dec probe is **six heights at one face and one size** (10 pt Times New Roman) and says so; Google's 12.25 pt may be the run's size, the face's natural line, or a fixed floor — "a future arm should sweep size at `w:line="9"` before it models a charge".
* It does not claim the `exact` cell box is the whole of these documents' surplus. §2e sizes the box count at 0.3 pt/box and the cells at 0.9–1.2 sheets of charge; neither is 3–5 sheets.

---

## 6. Contradictions in the sources, and what settles each

**6.1 The Google page count for the three is contested, and the brief's 12/12/13 is the older bytes.**
`benchmarks/GOOGLE-PAGES.json` (engine `ee5a5b45773ee07f`, release `p2w-head-full-14dec-relay`, measured 2026-12-14T10:12Z–10:27Z, 244 documents) records `041122` **source 9 / google 12**, `Prakashan` **10 / 13**; `benchmarks/gverify/*.json` records 12 / 12 / 13. `FINDINGS/15DEC-GOOGLES-OWN-INK-MEASURED-ALL-13-REFUSALS-15DEC-relay.md` measured **14 / 14 / 19 twice** on the tree's own bytes (`arma` and `armb`, fresh upload and export each, per-document `docx_content_sha256`), and the 15 Dec audit's own export agrees. The audit also records that for **6 of the 15 — `041122`, `Fillable`, `401`, `Prakashan`, `eq-matrix-05`, `newspaper` — `word/document.xml` differs from every published build**, so 12/12/13 and 14/14/19 describe **different documents**, not a flaky renderer. §2e's δ arithmetic corroborates this independently: 12 needs δ ≈ 0.3 pt/box, 14 needs δ ≥ 5.6. **Settled by: a HEAD control render in the arm's own session.** Until then the target for `041122` is "≤ its own control", not "11".

**6.2 The audit's `+76 699 tw` gap is the surplus sheets, not a per-row undercharge.** 5 × 15 349 tw = 76 745, i.e. 46 tw from the recorded gap; engine and Google agree to 5 tw per sheet. Treating that column as evidence of a per-element charge is what makes construct A look affordable.

**6.3 The audit's per-row figure belongs to a different document.** `15DEC-PER-ELEMENT-CHARGE-VS-GOOGLE-LAST-INK-onyx.md` §2b records `041122` and `Fillable` as **"not measured — 27 of 602 words pair on page 1 (the form's fields re-order)"**, and the `+4.6 … +10.4 pt/row` figure is `363_warranty_card`'s, **over 8 rows**. The combination "`+4.6` to `+10.4` pt per row over 80-93 rows" appears in **no finding** in either directory.

**6.4 The audit's "sheets 4, 5 and 12 carry one band each (7093 / 5063 / 12736 ink px against ~300000 on a full sheet)" has no second source.** It occurs once, at line 139 of the audit, and no measurement method for "ink px" is recorded anywhere in `FINDINGS/` or `tools/p2w-bench/FINDINGS/`. The 15 Dec ink instrument's per-page ink for the 14-sheet render reads `817.3 817.9 826.9 583.5 839.8 819.5 826.2 745.4 789.0 800.7 800.5 122.0 794.5 839.8` — sheet 4 = 583.5 pt and sheet 5 = 839.8 pt, which are not near-empty by that instrument. The one near-empty sheet it does show is **12 (122.0 pt)**, and the store's census for the 12-sheet render says sheet 12 carries `words 0, chars 0, drawings 1, images 15`.

**6.5 The 13 Dec over-budget finding and the 15 Dec height audit disagree about *what* is over budget on pages 5 and 6.** `THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md` attributes the overrun to row height ("the page is over by ~100 pt of **row height**"). The height audit's own decomposition for the same two pages is `page 5 = 0 + 18 511 + 0` and `page 6 = 0 + 18 241 + 0` against a 16 836 budget — **zero `w:trHeight`**, all of it `w:line`. Both agree on the number (`18 510` / `18 511`) because the engine's own `SHAVE left=2074` line prints it; neither reconciles 18 511 with the same document's LibreOffice page 5, whose ink ends at **120.7 pt** of 842. **This is the family's unexplained 84 and 70 pt, and it is worth one conversion before anything else is armed on it:** `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on `041122`, printing `spacingTw(pg)` per page against `pageBudgetTw`. Note that the squeeze ladder's gate at `DocxWriter.java:2607` is `if (writtenTw > pageBudgetTw)` — the *measuring pass's* height, not the emitted page's — and `bestWritten` is seeded from `writtenTw` at 2634, so a page whose arms add height after the measuring pass is never re-tested. Page 5's `written` is 16 728 (fits) and its emitted sum is 18 511.

---

## Open questions:

1. **Which Google count is the baseline** — 12/12/13 (the 14 Dec release, `GOOGLE-PAGES.json`, the store) or 14/14/19 (the tree's own bytes, measured twice on 15 Dec). This spec scores the arm against a HEAD control render taken in the same session, because the two published numbers describe different `document.xml`. If the caller's 12/12/13 is authoritative, the arm's predicted result changes from "≤11" to "10" and its ceiling claim changes with it.
2. **Whether `041122` may be given the verdict it never got.** The 14 Dec arm probed it and left the export on disk with no collected page count; the arm's effect on this document is unmeasured, and it is the document the whole family is named after.
3. **What the 18 511 and 18 241 tw on `041122` pages 5 and 6 actually are.** Two findings attribute it to two different elements (§6.5) and neither reconciles it with LibreOffice's 120.7 pt of ink on the same page. This is not stated in any file in the repository; it is one conversion away.
4. **Whether `mutual-fund-statement` (2 source sheets, not refused) may be excluded** by a second scope condition — the arm's only remaining LibreOffice cost inside `docSourcePages > 1`. Only the owner can decide whether a 2-sheet source belongs in the family's scope.
5. **Whether the family's target is "Google 9/9/10" or "no new refusals".** No single construct in 52 recorded arms has closed these three; the best measured result is 1–2 sheets. If the target is 9/9/10, this spec is the first of two or three arms and the residual 2 sheets per document has no measured construct yet.
