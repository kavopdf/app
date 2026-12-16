# THE MULTI-PAGE GOOGLE OVERFLOW IS THE HAIRLINE LINE BOX (`w:line="1" w:lineRule="exact"`), CHARGED PER PARAGRAPH — ONE CONSTRUCT, ONE UNIFORM CHARGE, REPRODUCES 12/12/12 LOCALLY

**16 Dec 2026, read-only investigation.** Clone `github.com/kavopdf/app` at `01fd1bebb90ec4936b734cefd1c504048af4900c`; engine in the tree `7cef7b3b4a2da27c`. No engine file edited, no commit, no push, no Drive call, nothing deleted. The engine was built locally (`tools/p2w-bench/build-engine.sh`, JDK fetched, 7 s) and the three documents converted; every number below is either measured in this pod or quoted from the file named beside it. Where nothing states a value this says **not measured**.

Read first, as instructed: `tools/p2w-bench/OWNERSHIP.md` (found at the repo root's `tools/p2w-bench/OWNERSHIP.md`; the 16 Dec findings file is at `FINDINGS/THE-JUDGED-OVERRUN-SHAVE-…-16DEC-fixer.md`, **not** under `tools/p2w-bench/FINDINGS/`).

---

## 0. The brief's premise is off by one document — three multi-page refusals, not four

`benchmarks/gverify/*.json` on engine `7cef7b3b4a2da27c` holds exactly **9** `page_count_refused` rows:

| document | want | pages | deficit |
|:--|--:|--:|--:|
| `041122-Account_Opening_Form` | 9 | 12 | **+3** |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **+3** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **+2** |
| `300_prescription_rx` | 1 | 2 | +1 (single-sheet, out of scope) |
| `330_cad_drawing_sheet` | 1 | 2 | +1 (single-sheet, out of scope) |
| `eq-matrix-05` | 1 | 2 | +1 (single-sheet, out of scope) |
| `itr-computation-with-slab-table` | 1 | 2 | +1 (single-sheet, out of scope) |
| `price-list-right-aligned-amounts` | 1 | 2 | +1 (single-sheet, out of scope) |
| `script-devanagari-heavy-08` | 1 | 2 | +1 (single-sheet, out of scope) |

Three multi-page cases, and the third is **+2**, not +3. There is no fourth multi-page refusal in the store. If a fourth document is expected, it is not in `benchmarks/gverify/` and I did not find it (see §7).

---

## 1. Page census, all four readings

Source page counts measured here with PyMuPDF on `/scratch/work/p2w/corpus/<name>.pdf` (fetched by `bash tools/p2w-bench/corpus-fetch.sh`, which reported "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing"). LibreOffice counts measured here by rendering the **emitted** docx from this engine with `soffice --headless --convert-to pdf`. Engine-model counts are the `FLOW page=n` lines of `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` and the closing `FLOWDOC … fitted=0 broke=0`.

| document | source PDF | engine model (`FLOW`/`FLOWDOC`) | LibreOffice, HEAD docx (measured) | Google (committed store, `at` 15 Dec) | Google deficit |
|:--|--:|--:|--:|--:|--:|
| `041122-Account_Opening_Form` | **9** | 9 | **9** | **12** | +3 |
| `Account_Opening_Form_Fillable_filled` | **9** | 9 | **9** | **12** | +3 |
| `Prakashan_Print_Fidelity_Handbook` | **10** | 10 | **10** | **12** | +2 |

So the disagreement is Google-only: every other instrument in this pod says the document is exactly as long as its source. That is the whole shape of this class, and it is why the LibreOffice refusal count is 0.

Two corroborations of the store's `extra_pages` census, both measured here rather than assumed:

* **`041122` and `Fillable` are one template, two exports.** Word counts per docx section: `[432, 480, 676, 485, 1775, 1598, 925, 408, 195]` and `[438, 480, 676, 485, 1775, 1598, 925, 408, 195]` — identical except the filled page 1. Same section count, same per-section totals. Any arm measured on one transfers to the other by construction.
* **Every page in the LibreOffice render is packed to the paper edge** (last ink, points from the top of an 841.9 pt sheet), `041122`: `[816.3, 817.6, 839.1, 818.5, 825.3, 744.8, 836.1, 800.4, 839.1]`; `Prakashan`: `[759.0, 827.4, 827.4, 827.4, 827.4, 827.4, 811.6, 761.0, 655.9, 827.4]`. The engine's own `FLOW` lines agree: pages 1–8 of `041122` are written at 16 646–16 922 tw against a **16 836 tw budget** (99.4 %–100.5 %). A page written at 100 % of budget has no slack for any positive per-paragraph charge; it spills.

---

## 2. The construct, and the four candidates in the brief, refuted one by one

Counted from the emitted `word/document.xml` of this build (not from the source PDF):

| candidate | `041122` | `Fillable` | `Prakashan` | verdict |
|:--|--:|--:|--:|:--|
| explicit page break `w:br w:type="page"` | **8** | **8** | **9** | **NOT the overflow.** Exactly `pages − 1`. Sections map 1:1 to source pages: docx words/section `[432,480,676,485,1775,1598,925,408,195]` against source words/page `[602,545,818,570,1809,1635,540,579,350]` — monotone, one section per source page, none displaced. |
| repeated header/footer | **0** | **0** | **0** | **NOT present.** Zero `w:headerReference` / `w:footerReference`; the package has no `word/header*.xml` or `word/footer*.xml` at all (parts: `document.xml`, `settings.xml`, `styles.xml`, `theme/`, `media/`). |
| "keep with next" | **0** `w:keepNext` | **0** | **0** | **NOT present.** |
| wide table | 26 tables, `w:tblLayout w:type="fixed"`, max `w:tblW` **11 455** tw | 28 tables, max 11 455 | 14 tables, max 10 977 | **NOT wide.** Page is `w:pgSz w:w="11906" w:h="16838"` with all margins 0, so no table exceeds the sheet (11 906 tw). |
| table that breaks across pages | 88 rows, **all** `w:trHeight w:hRule="atLeast"` (0 `exact`) | 93 rows, all `atLeast` | 79 `atLeast` + **1** `exact` | **NOT an exact-height construct.** A probe that rewrote every `hRule="exact"` → `"atLeast"` on the emitted bytes touched **0** rows in `041122` and **1** in `Prakashan`, and left the LibreOffice page count at **9** and **10** — no movement. |
| **`w:line="1" w:lineRule="exact"` (0.05 pt) under `sz=2` (1 pt) runs** | **777** | **772** | **403** | **THIS ONE.** See §3. |

The fifth construct in the brief — "a repeated header/footer" — is not merely absent, it cannot be the cause: the surplus sheets carry flow text (store census: sheet 10 = 143 words, sheet 11 = 125 words) and the last sheet carries **0 words**, only furniture (1 drawing, 15 images). A repeated header/footer would put words on every sheet.

---

## 3. The construct: a 0.05 pt line box, and the pitch above it

Every visible body line in these three files is written as a paragraph whose only height is its `w:before` gap plus a **hairline line box of one twip**:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="686" w:after="0"
             w:line="1" w:lineRule="exact"/>
  <w:ind w:left="..." w:right="0" w:firstLine="0"/></w:pPr>
  <w:r><w:rPr>…<w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr><w:t>…</w:t></w:r></w:p>
```

`w:sz="2"` is 1 pt (half-points), and `hairlinePt(1.0)` returns `0.069 pt`, i.e. `w:line="1"`. Word and LibreOffice honour `lineRule="exact"` and lay the paragraph at `before + 0.05 pt`. **Google Docs does not implement `lineRule="exact"`** and lays a line box of its own on top of `w:before`.

Census in the emitted file, split by location:

| | `041122` | `Fillable` | `Prakashan` |
|:--|--:|--:|--:|
| hairline paragraphs, total | 777 | 772 | 403 |
| — **body level** (the ones that carry the page) | **209** | **212** | **394** |
| — inside `w:tc` cells | 568 | 560 | 9 |
| of the body-level ones, carrying a `<w:t>` line | 594 total incl. cells | 567 | 349 |
| paragraphs written `w:line="240" w:lineRule="auto"` instead | 306 | 299 | 68 |

Per-page split for `041122` (body-level hairline / auto-240):

```
page1  2/55   page2  1/46   page3 133/0   page4  4/49   page5  1/77
page6  1/76   page7  2/0    page8  1/3    page9 64/0
```

The pages that still carry the construct are **3 and 9** — and those are exactly the two pages the engine's own guard leaves alone, because its model says they have room (`FLOW page=3 … overTw=-10528`, `FLOW page=9 … overTw=-4408`). Pages 1, 2, 4, 5, 6 were already rewritten to `w:line="240" auto` by `ctx.autoPage` and keep ≤4 hairline boxes. That is the mechanism: **the construct survives precisely where the model believes the page fits.**

---

## 4. The measurement that identifies it: one uniform charge on that one construct reproduces Google's 12/12/12

The engine builds and converts locally, so the construct can be dosed without touching a source file. The probe rewrites **only** the string `w:line="1" w:lineRule="exact"` → `w:line="<box>" w:lineRule="exact"` inside a copy of the emitted `word/document.xml` and re-renders with LibreOffice. Nothing else in the document changes — the pitch in `w:before`, the drawings, the tables and the page breaks are byte-identical. A renderer that honours `exact` then lays exactly the per-box charge Google is charged for.

| box per hairline paragraph | `041122` | `Fillable` | `Prakashan` |
|:--|--:|--:|--:|
| **1 tw = 0.05 pt (HEAD)** | 9 | 9 | 10 |
| 40 tw = 2.0 pt | 10 | 10 | 11 |
| 60 tw = 3.0 pt | 10 | 10 | 12 |
| **80 tw = 4.0 pt** | **12** | **12** | **12** |
| **100 tw = 5.0 pt** | **12** | **12** | **12** |
| 120 tw = 6.0 pt | 12 | 12 | 14 |
| 140 tw = 7.0 pt | 13 | 13 | 14 |

**At 4.0–5.5 pt per hairline paragraph, all three documents land on exactly 12 sheets — Google's measured count for all three — from one construct and one charge.** No other candidate in §2 moves the count at all.

And the charge is carried by the **body-level** paragraphs, not the in-cell ones — the same probe applied to one class at a time, at 100 tw:

| which hairline boxes were raised to 5 pt | `041122` | `Prakashan` |
|:--|--:|--:|
| body-level only (209 / 394 boxes) | **12** | **12** |
| in-cell only (568 / 9 boxes) | 9 | 10 |

The in-cell boxes are absorbed because their rows are `w:trHeight … hRule="atLeast"`: the row is already at its declared minimum and 0.05 pt of cell content never pushes past it. This is also why the "table breaks across pages" reading of the symptom is wrong — the table is the *container*, the charge is the paragraph line box, and the container only grows when the body-level flow above it does.

**The engine's own line-rule arm is a weaker version of the same lever, measured here for the first time in this pod:** `-Dp2w.lineRule=auto` (the whole document rewritten to `w:line="240" lineRule="auto"`) gives LibreOffice **10 / 10 / 11** — one sheet in the same direction, not two or three, because a 240-tw auto box at 1 pt type is ~1.15 pt, not 4–5.5 pt.

---

## 5. The engine location

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, this tree (10 935 lines).

**The emission site — `flowRow()`, line 5894 (definition `5652`), and `flowFromBox()`, line 6853 (definition `6549`):**

```
5734:        int lineTw = (int) Math.max(1L, Math.round(linePt * TWIPS_PER_PT));   // linePt = hairlinePt(b.size), 5674
5886:        sb.append("<w:p><w:pPr>")
5894:                .append(spacing(beforeTw, lineTw, size, autoFlowLines() || ctx.autoPage, ctx.newPage))
6609:        float linePt = hairlinePt(b.size);
6750:        int lineTw = (int) Math.max(1L, Math.round(linePt * TWIPS_PER_PT));
6853:                .append(spacing(beforeTw, lineTw, b.size, autoFlowLines() || ctx.autoPage, ctx.newPage))
```

**The writer of the declaration — `spacing()`, lines 285–310:** for the non-auto mode it emits `w:before="<beforeTw>" … w:line="<lineTw>" w:lineRule="exact"`, and its own comment at 289–292 states the property Google charges: *"The engine writes the pitch as `before` plus a hairline `line`, and LibreOffice honours lineRule=\"exact\" so the pitch is before+line - correct. Google Docs does not implement exact: it lays its own full line height and charges before on top"*.

**The value that makes the box one twip — `hairlinePt()`, 6200–6211, with `HAIRLINE_EM = 0.069f` at 226:** `Math.min(HAIRLINE_EM * max(1, size), 0.6485)` → 0.069 pt at 1 pt type → `w:line="1"`. The constant's own doc block (185–226) is the file's statement of the same fact: *"Google Docs does not implement `lineRule="exact"`, so a flow line written as `w:before=pitch + w:line=hairline` is laid by Google at `pitch + its own line height` and the page runs long."*

**The same declaration on the carrier paragraphs**, which is what the body-level count in §3 partly is — a constant, not a per-site literal:
`SHAPE_PARA_PPR`, **5024–5029**; `breakPage()` **1661–1666**; `anchoredPicture()` **4699–4706**; the in-cell carrier at **4291–4295**; `anchorShape()` **8108 / 8123**; `flushShapes()` **5051–5055**. All of them emit `w:before="0" … w:line="1" w:lineRule="exact"` with `<w:rPr><w:sz w:val="2"/></w:rPr>`, and `shapeRun()`'s doc block at **5060–5072** states the measured cost of one: *"Google Docs charges that overhead once per shape: it rasterises the shape, keeps the paragraph, and bills the paragraph the line box of its own `sz=2` run - about 0.83 pt - because `w:line=\"1\" exact` is not honoured. A page that draws 108 rules pays ~90 pt of flow for them and lands on a second sheet."*

**The model that lets the page keep the construct — `GOOGLE_LINE_EM = 1.18f` at 192, `googleLineExcessTw()` 6195–6198, accumulated at 5885, gate at 5894 (`ctx.autoPage`).** `googleLineExcessTw` is `max(4 pt, 1.18 × size) − hairlinePt(size)`, i.e. **3.93 pt per line at 1 pt type** — the right order, but it is only accumulated in `flowRow` and only while `!ctx.autoPage`, and on `041122` page 3 the model prints `extra=632` tw against **157** hairline boxes on that page (4 tw per box, 79 tw short of its own per-line figure). That under-charge is why `autoPage` stays false on page 3 and the page keeps the construct. Stated as a measurement: model 632 tw versus a measured-equivalent charge of ~12 300–17 300 tw for those 157 boxes.

**Answer to the brief's question 3 in one line:** `DocxWriter.java:5894` (and its twin `:6853`), writing through `spacing()` at `:285-310` with `lineTw` from `hairlinePt()` at `:6200`, charges the pitch as `w:before` and the line as a **1-twip `lineRule="exact"` box**; LibreOffice charges `before + 0.05 pt`, Google charges `before + a real line box per paragraph` — measured here as equivalent to **4.0–5.5 pt per body-level paragraph**, i.e. ~80–110× the declared box.

---

## 6. The falsifiable prediction

If the construct in §3 is the cause, and Google's per-paragraph charge on it is 4–5.5 pt, then on Google Docs:

1. **Raising the body-level hairline box alone must move nothing.** The 80-tw and 100-tw builds must still render **12 / 12 / 12** in Google, because they only re-declare the height Google is already laying. If Google returns 9 / 9 / 10 on the 100-tw build, the construct is refuted and the overflow is somewhere I did not find.
2. **The 40-tw build must also render 12 / 12 / 12** (2 pt is under Google's charge, so the declared value is irrelevant to Google while it costs LibreOffice one sheet: LO 10/10/11). A Google count of 10/10/11 there would mean Google is reading `w:line` as a multiple of the em after all, and the `HAIRLINE_EM` floor logic at `:226` is what is wrong.
3. **The 140-tw build must go to 13 / 13 / 14** if and only if the charge is additive on top of `w:before`; if it stays at 12, Google is clamping, not adding.
4. **The construct-level fix, predicted per document:** any change that removes the line box from the **body-level** paragraphs of the pages the guard currently skips (`041122` p3 with 133 and p9 with 64; `Prakashan` p2 with 116, p3 with 80, p6 with 68, p1 with 35, p10 with 36) takes `041122` **12 → 9 or 10**, `Fillable` **12 → 9 or 10** (same template, same bytes), and `Prakashan` **12 → 10**. A change that touches only in-cell boxes, only table rows, only `w:cantSplit`, or only the page breaks must leave all three at **12** — measured locally as exactly zero movement in LibreOffice.
5. **The engine's existing arm is predicted to fail on Google, not to succeed:** `-Dp2w.lineRule=auto` replaces a 0.05 pt box with a ~1.15 pt box. LibreOffice moves 9→10 (measured). Google is documented to move the *wrong* way on exactly these three (`DocxWriter.java:269-274`: the 15 Dec sweep took `041122` 12 → 13, `Fillable` 12 → 13, `Prakashan` 13 → 19). So the prediction is that arm clears **0 of these 3** and the fix must *remove* the box, not enlarge it — the direction the 16 Dec judged-overrun shave already takes on single-sheet pages.

---

## 7. What I could NOT determine, and how it would be settled

* **Google's own render. Not measured, by constraint.** The brief forbids uploading to Drive, there is no `gpage.py` export on this pod, and `benchmarks/gverify/` keeps only the summary JSON (`pages`, `want`, `extra_pages`) — not the `.refused.pdf` it names. So every Google figure in §1 is quoted from the store (`at` 2026-12-15T16:01 and 16:14), not re-measured. Everything in §4 is LibreOffice standing in for Google, and it reproduces Google's *count*, not its layout: at 100 tw the `041122` render's per-page last ink is `[816,818,827,839,819,825,745,836,566,808,836,839]`, which does **not** match the store's census shape (Google's sheet 12 holds 0 words and 1 drawing). The count matches; the page-for-page correspondence is unverified.
* **Which source page each surplus sheet came from. Not measured.** `gverify.py:359-389` censuses from `want+1` to the end only, so the store is structurally blind to interior sheets.
* **Google's actual per-paragraph charge.** Only the LibreOffice-equivalent window (4.0–5.5 pt) is measured. It sits an order of magnitude above the engine's documented model (1.18 em = 1.18 pt at 1 pt type, `:192`) and near its 4 pt floor (`:6196`) — I could not tell from files whether Google's floor is 4 pt or the charge is something else that happens to dose the same.
* **Whether today's HEAD is 12 or 14 sheets for `041122`.** The committed records disagree on different `document.xml` (`benchmarks/GOOGLE-PAGES.json` 12/12/13 on engine `ee5a5b45773ee07f`; `benchmarks/gverify` 12/12/12; `gpage.py` arms 14/14/19 on 15 Dec; `LAST-MESSAGE.md` 12/12/12). I used the 12-sheet reading throughout and say so. Overturned by one Google control with a recorded `docx_content_sha256`.
* **The fourth document.** The brief names three and says "four … multi-page cases among 9 Google page-count refusals"; the store holds 3 multi-page + 6 single-sheet = 9. Nothing in `benchmarks/gverify/` is a fourth. Not resolved here.
* **Not attempted:** the 15 Dec 19-sheet reading for `Prakashan`, the per-element census against Google ink, and any change to the engine (read-only by instruction).

---

## 8. How to reproduce this, exactly

```bash
git clone https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh                 # 244 PDFs
bash tools/p2w-bench/build-engine.sh                 # fetches a JDK, compiles, 7 s
cd tools/engine-verify
java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 \
     -cp out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar \
     ConvertOne /scratch/work/p2w/corpus/<name>.pdf /scratch/work/conv 2> /scratch/work/conv/<name>.log
unzip -o /scratch/work/conv/<name>.docx -d /scratch/work/conv/x_<name>
# the dose probe: rewrite only the hairline string inside word/document.xml, re-zip, then
soffice --headless --convert-to pdf --outdir /scratch/work/probe /scratch/work/probe/<variant>.docx
```

Nothing was deleted; all builds, renders and probes live under `/scratch/work/{conv,auto,lo_head,lo_auto,probe}`. The engine sources are untouched: `git status --porcelain` on the clone is empty at `01fd1bebb`. (`build-engine.sh`'s own `trace.py` hook appends to and rotates `tools/p2w-bench/RUN-LOG.md` and `TRACE.md`; both were restored to HEAD, so the tree is exactly as cloned.)
