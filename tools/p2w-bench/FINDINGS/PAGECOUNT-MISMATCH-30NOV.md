# Why 8 of 214 corpus documents are "not scored — page count did not match"

**Engine under test:** `f4ce54f257d15f1c` (the hash recorded in every `benchmarks/gverify/*.json`).
**Repo:** `kavopdf/app` @ clone of 30 Nov 2026. **Read-only on `app/`** — nothing was edited, committed or pushed.
**Method:** corpus PDFs restored with `tools/p2w-bench/corpus-fetch.sh` (214 PDFs, 0 missing), engine built with
`tools/p2w-bench/build-engine.sh`, all 214 PDFs re-converted with `ConvertAll` (214 converted, 0 failed) so every
`.docx` claim below is read off a `.docx` **this engine just wrote**, not off a stale artifact.

---

## 1. The 8 documents

Identified from `benchmarks/gverify/*.json` — the 8 records whose `"status"` is `"page_count_refused"`
(206 records are `"ok"`). `pages` = pages in the Google Docs export, `want` = pages in the source PDF.

| document | source pages | rendered pages | delta | the construct found | the evidence line |
|:--|--:|--:|--:|:--|:--|
| `041122-Account_Opening_Form` | 9 | 11 | **+2** | Page budget spent to the sheet: pages 1, 2, 4, 5, 6 each pack the flow to **98–122 twips** (4.9–6.1 pt) of an 16838-twip sheet, holding 54–91 paragraphs declared as **1-twip line boxes**. One spilled line per such page, each costing a whole page because an explicit `w:br w:type="page"` already follows. | `word/document.xml` — `<w:spacing … w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>` on 1126 paragraphs; per-segment flow p1=16740/16838, p2=16740, p4=16740, p5=16728, p6=16716. gverify `extra_pages` = whole pages of text (p10: 579 words / 2657 chars; p11: 125 words / 259 chars). |
| `Account_Opening_Form_Fillable_filled` | 9 | 11 | **+2** | Same document, filled: identical per-page packing plus **9 extra 1-twip paragraphs** in the filled variant, so LibreOffice also tips (LO renders 11). | Same XML; p1 flow 16740 twips with 90 non-table paragraphs vs 81 in the unfilled copy. `benchmarks/gverify-lo/Account_Opening_Form_Fillable_filled.json` → `01_page_count src=9 render=11`. |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 11 | **+1** | **A page written over budget.** Page 9's flow is **18785 twips against an 16838-twip sheet — 1947 twips (97.4 pt) more content than the page holds.** The engine's own guard does not break it: `BREAK_WHEN_UNFITTABLE = false`, so the line keeps its height and the page overruns. Page 7 is packed to 305 twips with 47 hairline paragraphs. | `word/document.xml` segment 9: paragraphs 6268 twips + `w:trHeight` 12517 twips = 18785. Also `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:371` `BREAK_WHEN_UNFITTABLE = false` and `:678`. Fails in **both** renderers (LO `src=10 render=11`). |
| `350_question_paper` | 1 | 2 | **+1** | **One spilled line.** Flow = 16740 twips on an 16838-twip sheet — 98 twips of headroom for 70 paragraphs written as `w:line="11"` (0.55 pt) boxes. The exported page 2 holds exactly one 8-character word, which is the last line of the document. | `word/document.xml` last two paragraphs: `<w:spacing … w:before="9" w:after="0" w:line="11" w:lineRule="exact"/>` (text `9a. [08]` — 8 chars) and `<w:spacing … w:before="185" w:after="0" w:line="11" w:lineRule="exact"/>` (text `schemas.` + one anchor). gverify `extra_pages` = `{"words":1,"chars":8}`. |
| `05_round_company_seal_curved_text` | 1 | 2 | **+1** | **A 349 pt spacer plus 63 one-twip paragraphs.** 63 of 80 paragraphs are declared 1 twip tall (`w:line="1"`) and paragraph 17 carries a `w:before="6986"` (349 pt) gap that the engine spends as flow because `pageFits()` says the page fits. The ledger says the page uses 16182 of 16838 twips; the renderer charges each hairline paragraph a real line box and spends the 349 pt gap from wherever it really is. The tail of the flow spills and drags its anchored drawings with it — which is why page 2 has no words but 29 images. | `word/document.xml`: 63 × `<w:line="1" w:lineRule="exact"/>`, and paragraph 17 `<w:spacing … w:before="6986" w:after="0" w:line="11" w:lineRule="exact"/>` (text `Sri Vinayaka Institute of Technology  • `); flow sum 16182 twips. gverify `extra_pages` = `{"words":0,"chars":0,"drawings":1,"images":29}`. LibreOffice renders **1 page** (`gverify-lo/…: 01_page_count src=1 render=1`) → renderer-specific. |
| `60_page_border` | 1 | 2 | **+1** | Same construct as `05`: 47 of 62 paragraphs at `w:line="1"`, flow 16085 twips, 753 twips of headroom — less than the minimum line box the renderer gives 47 hairline paragraphs — and paragraph 15 spends a `w:before="5907"` (**295 pt**) gap as flow. Page border and seal drawings ride the spilled anchor paragraphs onto page 2. | `word/document.xml`: 47 × `<w:line="1" w:lineRule="exact"/>`, paragraph 15 `w:before="5907"` (text `This page carries a decorative border dr…`); flow 16085. gverify `extra_pages` = `{"words":0,"chars":0,"drawings":1,"images":16}`. LO renders 1 page. |
| `itr-computation-with-slab-table` | 1 | 2 | **+1** | **A row that cannot split, on a page with 249 twips left.** Flow = 3081 twips of paragraphs + 13508 twips of `w:trHeight` = 16589 of 16838, with **41 rows carrying `w:cantSplit`** and 26 cell paragraphs at `w:line="1"`. The row that does not fit moves whole to page 2 instead of breaking, taking its anchored drawings. | `word/document.xml`: 41 × `<w:cantSplit/>`, 26 × `<w:line="1" w:lineRule="exact"/>`; trHeights 170/190/220/238/350/370 twips summing 13508. gverify `extra_pages` = `{"words":6,"chars":39,"drawings":6,"images":2}`. LO renders 1 page. |
| `401_trifold_brochure` | 1 | 2 | **+1** | **Not established to my satisfaction — see §5.** What is measured: the flow fits its 11906-twip landscape sheet with 5853 twips to spare (81 twips of paragraphs + 5972 of `w:trHeight`), LibreOffice renders 1 page, and Google's page 2 carries **21 of the document's 26 anchored drawings with zero words** — so Google moved the anchor paragraphs, not the content. The one construct unique to this document among the 8 is an **exact-height table row** holding a nested table. | `word/document.xml`: outer table row 0 `<w:trHeight w:val="4932" w:hRule="exact"/>` with a nested `<w:tblW w:w="4433"/>` table of 5 × 260-twip `atLeast` rows inside it, plus 6 × `<w:cantSplit/>`. gverify `extra_pages` = `{"words":0,"chars":0,"drawings":1,"images":21}`. |

---

## 2. Two root causes, not one

The LibreOffice proxy separates them cleanly (`benchmarks/gverify-lo/*.json`, check `01_page_count`):

| group | documents | LibreOffice | Google | reading |
|:--|:--|:--|:--|:--|
| **A — renderer-specific** | `05`, `350`, `60`, `itr`, `401` | 1 page ✓ | 2 pages ✗ | the `.docx` is *just* legal in Word/LO and *just* illegal in Google |
| **B — the docx itself overflows** | `041122`, `Account_Opening_Form_Fillable_filled` (LO 10, 11), `Prakashan` (LO 11) | ✗ | ✗ | the page is written longer than the sheet |

**Cause 1 — the page budget has no reserve.** `DocxWriter.java:1178` sets
`ctx.budgetTw = round(ph * 20) - PAGE_ROUNDING_TW` with `PAGE_ROUNDING_TW = 2` (`:383`). Two twips.
Every page in the corpus is therefore laid out to within 0.1 pt of the paper edge, and any renderer that
charges one line box or one table row a hair more than the engine's ledger overflows. The engine's ledger is
*deliberately* thin: `hairlinePt()` (`:4119`) writes the line box as `min(1.38 * size, 0.6485) pt`, floored to
1 twip by `int lineTw = (int) Math.max(1L, Math.round(linePt * TWIPS_PER_PT))` (`:3679`, `:3697`, `:4594`).
Those boxes are legal OOXML and Google accepts them, but the *paragraph* still occupies a line: on `05`, 63
paragraphs declared 1 twip each carry the page 63 × (real line box − 1 twip) taller than the engine believed.

**Cause 2 — an over-budget page is written, not broken.** `BREAK_WHEN_UNFITTABLE = false` (`:371`), and
`fitPage()`'s third step (`:672`–`:679`) says so in its own comment: *"the page is full and cannot be squeezed
any further … the line keeps its own height and the page overruns exactly as it did before this guard existed."*
`Prakashan` page 9 is the measured consequence: 18785 twips of flow on an 16838-twip sheet. This is the one
document of the 8 that fails in both renderers for a reason entirely inside the `.docx`.

---

## 3. Engine code that emits the construct (≥2 of the 8)

1. **`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:2454`** — `sectPrXml()`, the only section
   properties the engine writes:
   ```java
   + "<w:pgMar w:top=\"0\" w:right=\"0\" w:bottom=\"0\" w:left=\"0\""
   + " w:header=\"0\" w:footer=\"0\" w:gutter=\"0\"/>"
   + colsXml + "<w:docGrid w:linePitch=\"360\"/>";
   ```
   Zero margins are what make the budget the whole sheet, and `w:docGrid w:linePitch="360"` (18 pt) is written
   into all 214 documents while every paragraph also carries `<w:snapToGrid w:val="0"/>` — two instructions about
   line height in the same file, one of which each renderer may prefer.
   Present in all 8: `pgMar top=0 bottom=0` verified in every one of the 8 `word/document.xml`.

2. **`DocxWriter.java:1178`** (with `:383`) — the budget that has no reserve:
   ```java
   ctx.budgetTw = (int) Math.max(1L, Math.round(ph * TWIPS_PER_PT) - PAGE_ROUNDING_TW);
   …
   private static final int PAGE_ROUNDING_TW = 2;
   ```
   This is the line that produces `fits by 98 twips` on `350`, `041122` p1/p2/p4 and
   `Account_Opening_Form_Fillable_filled` p1/p2/p4.

3. **`DocxWriter.java:3679`** — the 1-twip line box that Causes 1 to bite (`:3697` and `:4594` are the same
   expression in the row-of-fields and single-box writers):
   ```java
   int lineTw = (int) Math.max(1L, Math.round(linePt * TWIPS_PER_PT));
   ```
   with `hairlinePt()` at `:4119` returning `Math.min(HAIRLINE_EM * max(1, size), 0.6485f)`.
   Emitted as `<w:spacing … w:line="1" w:lineRule="exact"/>` by `spacing()` (`:4676`).

4. **`DocxWriter.java:371` / `:678`** — `BREAK_WHEN_UNFITTABLE = false`, the reason `Prakashan` page 9 is
   written 1947 twips too tall instead of being broken.

---

## 4. Ranked: which single engine change fixes the most of the 8

**#1 — Give the page budget a renderer reserve instead of 2 twips** (`PAGE_ROUNDING_TW` at `:383`, used at `:1178`).
Make the budget `page height − max(2, one hairline line box + the table border pair)`, ~240 twips (12 pt), so no
page is laid out to within 100 twips of the paper edge.

* Fits **6 of the 8** by construction, because each of those six fails on a page packed to ≤ 753 twips:
  `350` (98), `041122` (98 on four pages), `Account_Opening_Form_Fillable_filled` (98 on four pages),
  `Prakashan` p7 (305) — and, indirectly, `05` (656) and `60` (753), whose hairline paragraphs need more than
  that. It does not touch `401` (5853 twips of slack) or the `itr` row-split (249 twips, and a `cantSplit` row
  moves whole regardless of where the break falls).
* **What it risks breaking:** every document whose last page is already packed inside the new reserve. Measured
  on the 214 `.docx` this engine wrote, **16 documents have a page segment with less than 400 twips of slack**:
  `01_stamp_rotated_15deg_upright` (384), `02_stamp_rotated_15deg_upleft` (354), `03_stamp_vertical_90deg` (303),
  `04_stamp_180deg_upside_down` (292), `09_stamp_font_not_embedded` (294), `11_stamp_with_signature_image` (129),
  `13_stamp_non_english` (161), `43_red_stamp_over_black_text` (82), `341_shipping_manifest` (399),
  `newsletter-3col-header-footer` (98), `table-inside-two-column-page` (−5095), plus the four mismatched ones
  already named. A 240-twip reserve newly breaks the ones under 240: `11`, `13`, `43`, `newsletter-3col-header-footer`
  — all currently scored `ok`. That is the trade: 6 documents fixed, ~4 currently-clean documents put at risk,
  and the engine's whole vertical geometry shifts by up to 12 pt on the pages that are tight.

**#2 — Declare the line box the renderer will actually charge** (floor `w:line` at ~20 twips in `:3679`/`:4594`,
and charge the same floor in `fitPage`). Fixes the same 6 for the same reason and is the more honest fix — the
declaration would then equal what Google charges — but it moves **128 of 214** documents, every one that carries
at least one `w:line="1"` paragraph (largest carriers: `041122` 1126, `Account_Opening_Form_Fillable_filled` 1126,
`Prakashan` 406, `416_many_tiny_pages` 299, `bank-statement-5-pages` 124, `05` 63, `60` 47). The blast radius is
corpus-wide, not page-wide.

**#3 — `BREAK_WHEN_UNFITTABLE = true`** (`:371`). Fixes `Prakashan` only (1 of 8), and the source comment at
`:675` warns it trades a reader-visible page for a bookkeeping one; `table-inside-two-column-page` is already
over budget (−5095 twips) and would be re-broken. Lowest value, highest risk of regressing the 47 checks.

---

## 5. Suspects explicitly ruled out, and what I could not verify

Ruled out for all 8, by reading the `.docx` this engine wrote (`word/document.xml`):

| suspect | verdict |
|:--|:--|
| `w:pageBreakBefore` on a heading | **0 occurrences in all 8.** Every break is `<w:br w:type="page"/>` — 0 in `05`/`350`/`401`/`60`/`itr`, 8 in `041122` and `Account_Opening_Form_Fillable_filled`, 9 in `Prakashan`, i.e. exactly `want − 1` in every case. |
| a section break with a different page size or margin | **1 `<w:sectPr>` in all 8** (body-final only); no mid-document section. All 8 have `w:pgMar top=0 right=0 bottom=0 left=0`. |
| `keepNext` chain | **0 occurrences in all 8.** |
| widow/orphan control | **0 `w:widowControl` in all 8**; no `w:widowControl w:val="0"` either. |
| trailing empty paragraph after the last table | **Not the construct here.** In all 8 the last body block is a paragraph, and **in all 8 that paragraph carries an anchored drawing**; the trailing paragraph is not what overflows — the *last line of the flow* is. In `401` and `itr` the trailing paragraph is `w:line="80"` (4 pt) / `w:line="1"`, i.e. too small to be a spacer. |
| a spacer paragraph taller than the remaining space | **Confirmed in 2 of the 8 — and it is the sharper statement of their construct.** `05_round_company_seal_curved_text` paragraph 17 of 80 carries `<w:spacing … w:before="6986" w:after="0" w:line="11" w:lineRule="exact"/>` — a **349 pt** spacer mid-page; `60_page_border` paragraph 15 of 62 carries `w:before="5907"` — a **295 pt** spacer. Both are legal because `pageFits()` (`DocxWriter.java:3909`) returns true for the page and the gap ceiling is then `GAP_CAP_SPEND_TW = 20000` (`:289`) rather than `GAP_CAP_TW = 2400` (`:267`), so the engine spends a 349 pt gap as flow instead of anchoring the box at its own y. Any renderer that lays the lines above it a few twips taller spends that gap past the paper edge. Ruled out for the other six (max `w:before`: `401` 1790, `itr` 1057, `041122`/`Fillable` 2238, `350` 695, `Prakashan` 4279 twips). |
| a table that cannot split across pages | **Confirmed as a co-factor in 3, not the cause in 5.** `w:cantSplit` is present on every row of `itr` (41), `Prakashan` (80), `041122` (88), `Account_Opening_Form_Fillable_filled` (88) and `401` (6), and it is exactly why `itr`'s overshoot costs a *whole page* rather than one line. `05`, `350`, `60` contain no tables at all. |

**Not verified — stated as such:**

* **`401_trifold_brochure`'s precise mechanism.** I measured (a) flow 6053 twips against a 11906-twip sheet,
  (b) LibreOffice renders 1 page, (c) Google's page 2 holds 21 of 26 anchored drawings and no words. I could not
  produce an overflow from the `.docx` alone, so the construct I name — the `w:trHeight … hRule="exact"` row
  (4932 twips) around a nested table, which Google may grow to its content where Word clips — is a **hypothesis
  consistent with the evidence, not a demonstrated cause.** Confirming it needs a Google render of a build with
  that one row changed to `hRule="atLeast"`.
* **The exact per-paragraph line box Google charges.** I inferred "more than the declared box" from the spilled
  line counts (1 word on `350`, 0 words + 29 drawings on `05`); I did not measure Google's line metrics. The
  engine's own comment at `:4120` says Google's floor is `0.069 em` of the run — if that is right, the floor alone
  does not explain a 1-twip paragraph spilling, so the mechanism may be Google's minimum paragraph height rather
  than its line-spacing floor. **Not verified.**
* **Whether `w:docGrid w:linePitch="360"` is involved.** It is written into all 214 documents, and all 214 also
  set `<w:snapToGrid w:val="0"/>` per paragraph, so the grid should not bind — but I did not test a build without
  it. **Not verified.**
* **`itr-computation-with-slab-table`'s 6-word page 2.** I attribute it to one `cantSplit` row plus its anchored
  drawings; I did not identify which row.

---

## 6. Reproduce

```bash
git clone https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh          # 214 PDFs, 0 missing
bash tools/p2w-bench/build-engine.sh          # ~35 s compile after the JDK/AAR fetch
cd tools/engine-verify
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /scratch/work/p2w/corpus /scratch/work/all
python3 tools/p2w-bench/report.py             # "Not scored - page count did not match: 8 of the 214"
```
The per-document records are `benchmarks/gverify/<name>.json` (`"status":"page_count_refused"`, `pages`, `want`,
`extra_pages`) and the LibreOffice control is `benchmarks/gverify-lo/<name>.json` (`checks.01_page_count`).
